import { apiClient } from "./client";
import type { Flashcard, FlashcardStatus } from "@/types/flashcard";

export async function fetchFlashcardsByTopic(topicId: string): Promise<Flashcard[]> {
  const response = await apiClient.get<Flashcard[]>("/api/v1/flashcards", {
    params: { topic_id: topicId },
  });
  return response.data;
}

export async function markFlashcardStatus(
  flashcardId: string,
  status: FlashcardStatus
): Promise<void> {
  await apiClient.post("/api/v1/flashcards/" + flashcardId + "/status", { status });
}
