import { apiClient } from "./client";
import type { Note } from "@/types/note";

export async function fetchNotesByTopic(topicId: string): Promise<Note[]> {
  const response = await apiClient.get<Note[]>("/api/v1/notes", {
    params: { topic_id: topicId },
  });
  return response.data;
}
