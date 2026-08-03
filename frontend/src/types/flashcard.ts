export type CardDifficulty = "EASY" | "MEDIUM" | "HARD";
export type FlashcardStatus = "UNSEEN" | "KNOWN" | "REVIEW_AGAIN";

export interface Flashcard {
  id: string;
  topic_id: string;
  question: string;
  answer: string;
  difficulty: CardDifficulty;
  hint: string | null;
  display_order: number;
  status: FlashcardStatus;
}
