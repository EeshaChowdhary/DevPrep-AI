export interface AIMentorRequest {
  prompt: string;
  conversation_id?: string;
}

export interface AIMentorResponse {
  conversation_id: string;
  response: string;
}

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
}
