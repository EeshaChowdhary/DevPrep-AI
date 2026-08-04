import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import { FileText, Clock } from "lucide-react";
import { AppHeader } from "@/components/layout/AppHeader";
import { fetchTopicById } from "@/api/topics";
import { fetchNotesByTopic } from "@/api/notes";
import { FlashcardDeck } from "@/features/flashcards/FlashcardDeck";
import { QuizRunner } from "@/features/quizzes/QuizRunner";
import { markTopicVisited, markNoteRead } from "@/utils/localProgress";
import { AskMentorButton } from "@/components/ai/AskMentorButton";

const difficultyStyle: Record<string, string> = {
  BEGINNER: "bg-success/10 text-success",
  INTERMEDIATE: "bg-warning/10 text-warning",
  ADVANCED: "bg-destructive/10 text-destructive",
};

type Tab = "notes" | "flashcards" | "quiz";

export function TopicDetailPage() {
  const { topicId } = useParams<{ topicId: string }>();
  const [activeTab, setActiveTab] = useState<Tab>("notes");

  const { data: topic, isLoading: topicLoading } = useQuery({
    queryKey: ["topic", topicId],
    queryFn: () => fetchTopicById(topicId!),
    enabled: !!topicId,
  });

  const { data: notes, isLoading: notesLoading } = useQuery({
    queryKey: ["notes", topicId],
    queryFn: () => fetchNotesByTopic(topicId!),
    enabled: !!topicId && activeTab === "notes",
  });

  useEffect(() => {
    if (topicId) markTopicVisited(topicId);
  }, [topicId]);

  useEffect(() => {
    if (notes) {
      notes.forEach((note) => markNoteRead(note.id));
    }
  }, [notes]);

  if (topicLoading) {
    return (
      <div className="min-h-screen bg-background">
        <AppHeader />
        <p className="text-foreground p-8">Loading topic...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-background">
      <AppHeader />

      <div className="relative overflow-hidden">
        <div className="absolute -top-24 left-1/4 w-[500px] h-[500px] bg-primary/15 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute top-10 right-0 w-[400px] h-[400px] bg-secondary/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative max-w-4xl mx-auto px-6 py-10">
          <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.4 }}>
            <div className="flex items-center justify-between mb-2">
              <h1 className="text-3xl font-bold text-foreground">{topic?.title}</h1>
              {topic && (
                <AskMentorButton
                  label="Explain this topic"
                  prompt={"Explain " + topic.title + " to a complete beginner with a simple example."}
                />
              )}
            </div>
            <div className="flex items-center gap-3 mb-8">
              <span
                className={
                  "inline-block text-xs font-medium px-2 py-0.5 rounded-full " +
                  (difficultyStyle[topic?.difficulty || ""] || "bg-muted text-muted-foreground")
                }
              >
                {topic?.difficulty}
              </span>
              <div className="flex items-center gap-1.5 text-sm text-muted-foreground">
                <Clock size={14} />
                {topic?.estimated_minutes} min
              </div>
            </div>
          </motion.div>

          <div className="flex gap-1 border-b border-border mb-6">
            {(["notes", "flashcards", "quiz"] as Tab[]).map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={
                  "px-4 py-2 text-sm font-medium capitalize border-b-2 transition-colors " +
                  (activeTab === tab
                    ? "border-primary text-primary"
                    : "border-transparent text-muted-foreground hover:text-foreground")
                }
              >
                {tab}
              </button>
            ))}
          </div>

          {activeTab === "notes" && (
            <div className="flex flex-col gap-3">
              {notesLoading && <p className="text-foreground">Loading notes...</p>}
              {notes && notes.length === 0 && (
                <p className="text-muted-foreground">No notes for this topic yet.</p>
              )}
              {notes?.map((note) => (
                <div key={note.id} className="bg-card border border-border rounded-lg p-5">
                  <div className="flex items-start gap-3">
                    <div className="w-8 h-8 rounded-md bg-primary/10 text-primary flex items-center justify-center shrink-0">
                      <FileText size={16} />
                    </div>
                    <div className="flex-1">
                      <div className="flex items-center justify-between">
                        <h3 className="font-semibold text-foreground">{note.title}</h3>
                        <AskMentorButton
                          label="Simplify"
                          prompt={"Simplify and summarize this note in 3-4 short sentences: " + note.content}
                        />
                      </div>
                      {note.summary && (
                        <p className="text-sm text-muted-foreground mt-1">{note.summary}</p>
                      )}
                      <p className="text-sm text-foreground mt-3 whitespace-pre-wrap">
                        {note.content}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}

          {activeTab === "flashcards" && topicId && (
            <FlashcardDeck topicId={topicId} />
          )}

          {activeTab === "quiz" && topicId && (
            <QuizRunner topicId={topicId} />
          )}
        </div>
      </div>
    </div>
  );
}
