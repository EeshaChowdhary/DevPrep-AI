import { apiClient } from "./client";
import type { AIMentorRequest, AIMentorResponse } from "@/types/ai";

export async function askMentor(payload: AIMentorRequest): Promise<AIMentorResponse> {
  const response = await apiClient.post<AIMentorResponse>("/api/v1/ai/mentor", payload);
  return response.data;
}
