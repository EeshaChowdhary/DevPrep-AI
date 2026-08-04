import { createContext, useContext, useState, type ReactNode } from "react";
import { askMentor } from "@/api/ai";
import type { ChatMessage } from "@/types/ai";

interface AIMentorContextValue {
  isOpen: boolean;
  messages: ChatMessage[];
  isSending: boolean;
  openMentor: (initialPrompt?: string) => void;
  closeMentor: () => void;
  sendMessage: (prompt: string) => Promise<void>;
}

const AIMentorContext = createContext<AIMentorContextValue | undefined>(undefined);

export function AIMentorProvider({ children }: { children: ReactNode }) {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [conversationId, setConversationId] = useState<string | undefined>(undefined);
  const [isSending, setIsSending] = useState(false);

  async function sendMessage(prompt: string) {
    setMessages((prev) => [...prev, { role: "user", content: prompt }]);
    setIsSending(true);
    try {
      const result = await askMentor({ prompt, conversation_id: conversationId });
      setConversationId(result.conversation_id);
      setMessages((prev) => [...prev, { role: "assistant", content: result.response }]);
    } catch {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "Sorry, the AI Mentor is unavailable right now." },
      ]);
    } finally {
      setIsSending(false);
    }
  }

  function openMentor(initialPrompt?: string) {
    setIsOpen(true);
    if (initialPrompt) {
      sendMessage(initialPrompt);
    }
  }

  function closeMentor() {
    setIsOpen(false);
  }

  return (
    <AIMentorContext.Provider
      value={{ isOpen, messages, isSending, openMentor, closeMentor, sendMessage }}
    >
      {children}
    </AIMentorContext.Provider>
  );
}

export function useAIMentor() {
  const context = useContext(AIMentorContext);
  if (context === undefined) {
    throw new Error("useAIMentor must be used within an AIMentorProvider");
  }
  return context;
}
