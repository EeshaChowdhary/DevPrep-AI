import { apiClient } from "./client";
import type { Topic } from "@/types/topic";

export async function fetchTopics(): Promise<Topic[]> {
  const response = await apiClient.get<Topic[]>("/api/v1/topics");
  return response.data;
}

export async function fetchTopicById(id: string): Promise<Topic> {
  const response = await apiClient.get<Topic>("/api/v1/topics/" + id);
  return response.data;
}
