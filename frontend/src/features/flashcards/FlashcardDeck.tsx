import { useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { motion, AnimatePresence } from "framer-motion";
import { Shuffle, ChevronLeft, ChevronRight, Check, RotateCcw } from "lucide-react";
import { fetchFlashcardsByTopic, markFlashcardStatus } from "@/api/flashcards";
import type { Flashcard } from "@/types/flashcard";

const statusStyle: Record<string, string> = {
  UNSEEN: "bg-muted text-muted-foreground",
  KNOWN: "bg-success/10 text-success",
  REVIEW_AGAIN: "bg-warning/10 text-warning",
};

export function FlashcardDeck({ topicId }: { topicId: string }) {
  const queryClient = useQueryClient();
  const [cards, setCards] = useState<Flashcard[] | null>(null);
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [marking, setMarking] = useState(false);

  const { data, isLoading, isError } = useQuery({
    queryKey: ["flashcards", topicId],
    queryFn: () => fetchFlashcardsByTopic(topicId),
  });

  const deck = cards ?? data ?? [];
  const current = deck[index];

  function goTo(newIndex: number) {
    setFlipped(false);
    setIndex(newIndex);
  }

  function handleShuffle() {
    if (!data) return;
    const shuffled = [...data].sort(() => Math.random() - 0.5);
    setCards(shuffled);
    goTo(0);
  }

  async function handleMark(status: "KNOWN" | "REVIEW_AGAIN") {
    if (!current) return;
    setMarking(true);
    try {
      await markFlashcardStatus(current.id, status);
      await queryClient.invalidateQueries({ queryKey: ["flashcards", topicId] });
      if (index < deck.length - 1) {
        goTo(index + 1);
      } else {
        setFlipped(false);
      }
    } finally {
      setMarking(false);
    }
  }

  if (isLoading) return <p className="text-foreground">Loading flashcards...</p>;
  if (isError) return <p className="text-destructive">Failed to load flashcards.</p>;
  if (deck.length === 0) return <p className="text-muted-foreground">No flashcards for this topic yet.</p>;

  return (
    <div className="flex flex-col items-center gap-6">
      <div className="flex items-center justify-between w-full max-w-md">
        <span className="text-sm text-muted-foreground">
          {index + 1} / {deck.length}
        </span>
        <button
          onClick={handleShuffle}
          className="flex items-center gap-1.5 text-sm text-muted-foreground hover:text-foreground transition-colors"
        >
          <Shuffle size={14} />
          Shuffle
        </button>
      </div>

      <div className="w-full max-w-md h-64" style={{ perspective: "1200px" }}>
        <motion.div
          className="relative w-full h-full cursor-pointer"
          style={{ transformStyle: "preserve-3d" }}
          animate={{ rotateY: flipped ? 180 : 0 }}
          transition={{ duration: 0.5 }}
          onClick={() => setFlipped(!flipped)}
        >
          <div
            className="absolute inset-0 bg-card border border-border rounded-lg p-6 flex flex-col items-center justify-center text-center gap-3"
            style={{ backfaceVisibility: "hidden" }}
          >
            <span className={"text-xs font-medium px-2 py-0.5 rounded-full " + statusStyle[current.status]}>
              {current.status}
            </span>
            <p className="text-lg font-medium text-foreground">{current.question}</p>
            <p className="text-xs text-muted-foreground mt-2">Click to flip</p>
          </div>

          <div
            className="absolute inset-0 bg-card border border-primary rounded-lg p-6 flex flex-col items-center justify-center text-center gap-3"
            style={{ backfaceVisibility: "hidden", transform: "rotateY(180deg)" }}
          >
            <p className="text-lg font-medium text-foreground">{current.answer}</p>
            {current.hint && (
              <p className="text-sm text-muted-foreground">Hint: {current.hint}</p>
            )}
          </div>
        </motion.div>
      </div>

      <div className="flex items-center gap-3">
        <button
          onClick={() => goTo(Math.max(0, index - 1))}
          disabled={index === 0}
          className="p-2 rounded-md text-muted-foreground hover:text-foreground disabled:opacity-30 transition-colors"
        >
          <ChevronLeft size={20} />
        </button>

        <button
          onClick={() => handleMark("REVIEW_AGAIN")}
          disabled={marking}
          className="flex items-center gap-1.5 bg-warning/10 text-warning rounded-md px-4 py-2 text-sm font-medium hover:bg-warning/20 transition-colors disabled:opacity-50"
        >
          <RotateCcw size={14} />
          Review again
        </button>

        <button
          onClick={() => handleMark("KNOWN")}
          disabled={marking}
          className="flex items-center gap-1.5 bg-success/10 text-success rounded-md px-4 py-2 text-sm font-medium hover:bg-success/20 transition-colors disabled:opacity-50"
        >
          <Check size={14} />
          Know it
        </button>

        <button
          onClick={() => goTo(Math.min(deck.length - 1, index + 1))}
          disabled={index === deck.length - 1}
          className="p-2 rounded-md text-muted-foreground hover:text-foreground disabled:opacity-30 transition-colors"
        >
          <ChevronRight size={20} />
        </button>
      </div>
    </div>
  );
}
