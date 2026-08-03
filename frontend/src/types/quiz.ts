export type QuizDifficulty = "EASY" | "MEDIUM" | "HARD";

export interface Quiz {
  id: string;
  topic_id: string;
  title: string;
  difficulty: QuizDifficulty;
}

export interface QuizQuestionSafe {
  id: string;
  question_text: string;
  options: Record<string, string>;
  difficulty: QuizDifficulty;
  points: number;
}

export interface QuestionResult {
  question_id: string;
  question_text: string;
  your_answer: string | null;
  correct_answer: string;
  is_correct: boolean;
  explanation: string | null;
  points: number;
}

export interface QuizSubmitResponse {
  attempt_id: string;
  score: number;
  total_questions: number;
  percentage: number;
  results: QuestionResult[];
}
