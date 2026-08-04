import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import { Trophy, BookOpen, Brain, Target, Flame, Lock } from "lucide-react";
import { AppHeader } from "@/components/layout/AppHeader";
import { fetchTopics } from "@/api/topics";
import { fetchFlashcardsByTopic } from "@/api/flashcards";
import { fetchQuizzesByTopic, fetchQuizAttempts } from "@/api/quizzes";
import { getNotesReadCount, getTopicsVisitedCount } from "@/utils/localProgress";

export function AchievementsPage() {
  const { data: topics } = useQuery({ queryKey: ["topics"], queryFn: fetchTopics });

  const { data: allFlashcards } = useQuery({
    queryKey: ["all-flashcards", topics?.map((t) => t.id)],
    queryFn: async () => {
      if (!topics) return [];
      const lists = await Promise.all(topics.map((t) => fetchFlashcardsByTopic(t.id)));
      return lists.flat();
    },
    enabled: !!topics,
  });

  const { data: allAttempts } = useQuery({
    queryKey: ["all-attempts", topics?.map((t) => t.id)],
    queryFn: async () => {
      if (!topics) return [];
      const quizLists = await Promise.all(topics.map((t) => fetchQuizzesByTopic(t.id)));
      const quizzes = quizLists.flat();
      const attemptLists = await Promise.all(quizzes.map((q) => fetchQuizAttempts(q.id)));
      return attemptLists.flat();
    },
    enabled: !!topics,
  });

  const knownFlashcards = allFlashcards?.filter((f) => f.status === "KNOWN").length ?? 0;
  const perfectQuiz = allAttempts?.some((a) => a.percentage === 100) ?? false;
  const quizzesCompleted = allAttempts?.length ?? 0;
  const notesRead = getNotesReadCount();
  const topicsVisited = getTopicsVisitedCount();
  const totalTopics = topics?.length ?? 0;
  const allTopicsExplored = totalTopics > 0 && topicsVisited >= totalTopics;

  const achievements = [
    {
      icon: BookOpen,
      title: "Read 10 Notes",
      description: "Open and read 10 different notes",
      progress: notesRead,
      target: 10,
      unlocked: notesRead >= 10,
      source: "tracked in this browser",
    },
    {
      icon: Brain,
      title: "Reviewed 20 Flashcards",
      description: "Mark 20 flashcards as Known",
      progress: knownFlashcards,
      target: 20,
      unlocked: knownFlashcards >= 20,
      source: "from your account",
    },
    {
      icon: Target,
      title: "Scored 100% on a Quiz",
      description: "Get every question right in one attempt",
      progress: perfectQuiz ? 1 : 0,
      target: 1,
      unlocked: perfectQuiz,
      source: "from your account",
    },
    {
      icon: Flame,
      title: "Completed 5 Quizzes",
      description: "Submit 5 quiz attempts, any score",
      progress: quizzesCompleted,
      target: 5,
      unlocked: quizzesCompleted >= 5,
      source: "from your account",
    },
    {
      icon: Flame,
      title: "Completed All Topics",
      description: "Visit every topic in the Learning Hub",
      progress: topicsVisited,
      target: totalTopics || 1,
      unlocked: allTopicsExplored,
      source: "tracked in this browser",
    },
  ];

  const unlockedCount = achievements.filter((a) => a.unlocked).length;

  return (
    <div className="min-h-screen bg-background">
      <AppHeader />

      <div className="relative overflow-hidden">
        <div className="absolute -top-24 left-1/4 w-[500px] h-[500px] bg-primary/15 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute top-10 right-0 w-[400px] h-[400px] bg-secondary/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative max-w-4xl mx-auto px-6 py-10">
          <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.4 }}>
            <h1 className="text-3xl font-bold text-foreground mb-1">Achievements</h1>
            <p className="text-muted-foreground mb-8">
              {unlockedCount} of {achievements.length} unlocked
            </p>
          </motion.div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            {achievements.map((a, i) => (
              <motion.div
                key={a.title}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: i * 0.05 }}
                className={
                  "bg-card border rounded-lg p-5 " +
                  (a.unlocked ? "border-success/40" : "border-border")
                }
              >
                <div className="flex items-start gap-3">
                  <div
                    className={
                      "w-10 h-10 rounded-md flex items-center justify-center shrink-0 " +
                      (a.unlocked ? "bg-success/10 text-success" : "bg-muted text-muted-foreground")
                    }
                  >
                    {a.unlocked ? <Trophy size={18} /> : <Lock size={16} />}
                  </div>
                  <div className="flex-1">
                    <h3 className="font-semibold text-foreground">{a.title}</h3>
                    <p className="text-sm text-muted-foreground mt-0.5">{a.description}</p>

                    <div className="mt-3 h-1.5 bg-muted rounded-full overflow-hidden">
                      <div
                        className={"h-full rounded-full " + (a.unlocked ? "bg-success" : "bg-primary")}
                        style={{ width: Math.min(100, (a.progress / a.target) * 100) + "%" }}
                      />
                    </div>
                    <div className="flex items-center justify-between mt-1.5">
                      <span className="text-xs text-muted-foreground">
                        {Math.min(a.progress, a.target)} / {a.target}
                      </span>
                      <span className="text-xs text-muted-foreground italic">{a.source}</span>
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
