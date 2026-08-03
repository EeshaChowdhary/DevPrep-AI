import { apiClient } from "./client";
import type { Quiz, QuizQuestionSafe, QuizSubmitResponse } from "@/types/quiz";

export async function fetchQuizzesByTopic(topicId: string): Promise<Quiz[]> {
  const response = await apiClient.get<Quiz[]>("/api/v1/quizzes", {
    params: { topic_id: topicId },
  });
  return response.data;
}

export async function fetchQuizQuestions(quizId: string): Promise<QuizQuestionSafe[]> {
  const response = await apiClient.get<QuizQuestionSafe[]>(
    "/api/v1/quizzes/" + quizId + "/questions"
  );
  return response.data;
}

export async function submitQuizAnswers(
  quizId: string,
  answers: Record<string, string>
): Promise<QuizSubmitResponse> {
  const response = await apiClient.post<QuizSubmitResponse>(
    "/api/v1/quizzes/" + quizId + "/submit",
    { answers }
  );
  return response.data;
}

export interface QuizAttempt {
  id: string;
  quiz_id: string;
  score: number;
  percentage: number;
  started_at: string;
  completed_at: string | null;
  time_taken: number | null;
}

export async function fetchQuizAttempts(quizId: string): Promise<QuizAttempt[]> {
  const response = await apiClient.get<QuizAttempt[]>(
    "/api/v1/quizzes/" + quizId + "/attempts"
  );
  return response.data;
}
