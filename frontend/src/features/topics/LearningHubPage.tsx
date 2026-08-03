import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { motion } from "framer-motion";
import { BookOpen, Clock } from "lucide-react";
import { AppHeader } from "@/components/layout/AppHeader";
import { fetchTopics } from "@/api/topics";

const difficultyStyle: Record<string, string> = {
  BEGINNER: "bg-success/10 text-success",
  INTERMEDIATE: "bg-warning/10 text-warning",
  ADVANCED: "bg-destructive/10 text-destructive",
};

export function LearningHubPage() {
  const { data: topics, isLoading, isError, error } = useQuery({
    queryKey: ["topics"],
    queryFn: fetchTopics,
  });

  return (
    <div className="min-h-screen bg-background">
      <AppHeader />

      <div className="relative overflow-hidden">
        <div className="absolute -top-24 left-1/4 w-[500px] h-[500px] bg-primary/15 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute top-10 right-0 w-[400px] h-[400px] bg-secondary/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative max-w-6xl mx-auto px-6 py-10">
          <motion.div
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4 }}
          >
            <h1 className="text-3xl font-bold text-foreground mb-1">Learning Hub</h1>
            <p className="text-muted-foreground mb-8">
              Everything you need to prep, organized by topic.
            </p>
          </motion.div>

          {isLoading && <p className="text-foreground">Loading topics...</p>}

          {isError && (
            <p className="text-destructive">
              Failed to load topics: {(error as Error).message}
            </p>
          )}

          {topics && topics.length === 0 && (
            <p className="text-muted-foreground">No topics yet.</p>
          )}

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {topics?.map((topic, i) => (
              <motion.div
                key={topic.id}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: i * 0.05 }}
              >
                <Link
                  to={"/topics/" + topic.id}
                  className="group block bg-card rounded-lg p-5 border border-border hover:border-primary transition-colors h-full"
                >
                  <div className="w-10 h-10 rounded-md bg-primary/10 text-primary flex items-center justify-center mb-4 group-hover:bg-primary/20 transition-colors">
                    <BookOpen size={18} />
                  </div>
                  <h2 className="text-lg font-semibold text-foreground">{topic.title}</h2>
                  <span
                    className={
                      "inline-block text-xs font-medium px-2 py-0.5 rounded-full mt-2 " +
                      (difficultyStyle[topic.difficulty] || "bg-muted text-muted-foreground")
                    }
                  >
                    {topic.difficulty}
                  </span>
                  <div className="flex items-center gap-1.5 text-sm text-muted-foreground mt-3">
                    <Clock size={14} />
                    {topic.estimated_minutes} min
                  </div>
                </Link>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
