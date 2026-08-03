import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { CheckCircle2, XCircle, ClipboardList } from "lucide-react";
import { fetchQuizzesByTopic, fetchQuizQuestions, submitQuizAnswers } from "@/api/quizzes";
import type { Quiz, QuizSubmitResponse } from "@/types/quiz";

const difficultyStyle: Record<string, string> = {
  EASY: "bg-success/10 text-success",
  MEDIUM: "bg-warning/10 text-warning",
  HARD: "bg-destructive/10 text-destructive",
};

type Mode = "list" | "taking" | "results";

export function QuizRunner({ topicId }: { topicId: string }) {
  const [mode, setMode] = useState<Mode>("list");
  const [activeQuiz, setActiveQuiz] = useState<Quiz | null>(null);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [result, setResult] = useState<QuizSubmitResponse | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const { data: quizzes, isLoading: quizzesLoading } = useQuery({
    queryKey: ["quizzes", topicId],
    queryFn: () => fetchQuizzesByTopic(topicId),
    enabled: mode === "list",
  });

  const { data: questions, isLoading: questionsLoading } = useQuery({
    queryKey: ["quiz-questions", activeQuiz?.id],
    queryFn: () => fetchQuizQuestions(activeQuiz!.id),
    enabled: mode === "taking" && !!activeQuiz,
  });

  function startQuiz(quiz: Quiz) {
    setActiveQuiz(quiz);
    setAnswers({});
    setResult(null);
    setMode("taking");
  }

  function selectAnswer(questionId: string, option: string) {
    setAnswers((prev) => ({ ...prev, [questionId]: option }));
  }

  async function handleSubmit() {
    if (!activeQuiz) return;
    setSubmitting(true);
    try {
      const graded = await submitQuizAnswers(activeQuiz.id, answers);
      setResult(graded);
      setMode("results");
    } finally {
      setSubmitting(false);
    }
  }

  function backToList() {
    setMode("list");
    setActiveQuiz(null);
    setResult(null);
  }

  if (mode === "list") {
    if (quizzesLoading) return <p className="text-foreground">Loading quizzes...</p>;
    if (!quizzes || quizzes.length === 0) {
      return <p className="text-muted-foreground">No quizzes for this topic yet.</p>;
    }
    return (
      <div className="flex flex-col gap-3">
        {quizzes.map((quiz) => (
          <div
            key={quiz.id}
            className="bg-card border border-border rounded-lg p-5 flex items-center justify-between"
          >
            <div className="flex items-center gap-3">
              <div className="w-9 h-9 rounded-md bg-primary/10 text-primary flex items-center justify-center">
                <ClipboardList size={16} />
              </div>
              <div>
                <h3 className="font-semibold text-foreground">{quiz.title}</h3>
                <span className={"inline-block text-xs font-medium px-2 py-0.5 rounded-full mt-1 " + difficultyStyle[quiz.difficulty]}>
                  {quiz.difficulty}
                </span>
              </div>
            </div>
            <button
              onClick={() => startQuiz(quiz)}
              className="bg-primary text-primary-foreground rounded-md px-4 py-2 text-sm font-medium hover:bg-primary/80 transition-colors"
            >
              Start Quiz
            </button>
          </div>
        ))}
      </div>
    );
  }

  if (mode === "taking") {
    if (questionsLoading) return <p className="text-foreground">Loading questions...</p>;
    if (!questions || questions.length === 0) {
      return <p className="text-muted-foreground">This quiz has no questions yet.</p>;
    }
    const allAnswered = questions.every((q) => answers[q.id]);

    return (
      <div className="flex flex-col gap-5 max-w-2xl">
        <h2 className="text-lg font-semibold text-foreground">{activeQuiz?.title}</h2>
        {questions.map((q, i) => (
          <div key={q.id} className="bg-card border border-border rounded-lg p-5">
            <p className="text-foreground font-medium mb-3">
              {i + 1}. {q.question_text}
            </p>
            <div className="flex flex-col gap-2">
              {Object.entries(q.options).map(([key, label]) => (
                <label
                  key={key}
                  className={
                    "flex items-center gap-2 rounded-md border px-3 py-2 cursor-pointer transition-colors " +
                    (answers[q.id] === key
                      ? "border-primary bg-primary/10"
                      : "border-border hover:border-muted-foreground")
                  }
                >
                  <input
                    type="radio"
                    name={q.id}
                    checked={answers[q.id] === key}
                    onChange={() => selectAnswer(q.id, key)}
                    className="accent-primary"
                  />
                  <span className="text-sm text-foreground">
                    <span className="font-medium">{key}.</span> {label}
                  </span>
                </label>
              ))}
            </div>
          </div>
        ))}

        <button
          onClick={handleSubmit}
          disabled={!allAnswered || submitting}
          className="bg-primary text-primary-foreground rounded-md px-5 py-2.5 font-medium hover:bg-primary/80 transition-colors disabled:opacity-40 self-start"
        >
          {submitting ? "Submitting..." : "Submit Quiz"}
        </button>
      </div>
    );
  }

  if (mode === "results" && result) {
    return (
      <div className="flex flex-col gap-5 max-w-2xl">
        <div className="bg-card border border-border rounded-lg p-6 text-center">
          <p className="text-3xl font-bold text-primary">{result.percentage}%</p>
          <p className="text-muted-foreground mt-1">
            {result.score} points - {result.results.filter((r) => r.is_correct).length} / {result.total_questions} correct
          </p>
        </div>

        {result.results.map((r) => (
          <div key={r.question_id} className="bg-card border border-border rounded-lg p-5">
            <div className="flex items-start gap-2">
              {r.is_correct ? (
                <CheckCircle2 className="text-success shrink-0 mt-0.5" size={18} />
              ) : (
                <XCircle className="text-destructive shrink-0 mt-0.5" size={18} />
              )}
              <div>
                <p className="text-foreground font-medium">{r.question_text}</p>
                <p className="text-sm text-muted-foreground mt-1">
                  Your answer: {r.your_answer ?? "(none)"} - Correct: {r.correct_answer}
                </p>
                {r.explanation && (
                  <p className="text-sm text-muted-foreground mt-1">{r.explanation}</p>
                )}
              </div>
            </div>
          </div>
        ))}

        <button
          onClick={backToList}
          className="text-secondary underline text-sm self-start"
        >
          Back to quizzes
        </button>
      </div>
    );
  }

  return null;
}
