import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { X, Sparkles, Send } from "lucide-react";
import { useAIMentor } from "@/context/AIMentorContext";

export function AIMentorPanel() {
  const { isOpen, messages, isSending, closeMentor, sendMessage } = useAIMentor();
  const [input, setInput] = useState("");

  function handleSend() {
    if (!input.trim()) return;
    sendMessage(input.trim());
    setInput("");
  }

  return (
    <AnimatePresence>
      {isOpen && (
        <>
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={closeMentor}
            className="fixed inset-0 bg-black/50 z-40"
          />
          <motion.div
            initial={{ x: "100%" }}
            animate={{ x: 0 }}
            exit={{ x: "100%" }}
            transition={{ type: "tween", duration: 0.25 }}
            className="fixed top-0 right-0 h-full w-full max-w-md bg-background border-l border-border z-50 flex flex-col"
          >
            <div className="flex items-center justify-between px-5 py-4 border-b border-border">
              <div className="flex items-center gap-2">
                <Sparkles className="text-primary" size={18} />
                <span className="font-semibold text-foreground">AI Mentor</span>
              </div>
              <button
                onClick={closeMentor}
                className="text-muted-foreground hover:text-foreground transition-colors"
                aria-label="Close AI Mentor"
              >
                <X size={20} />
              </button>
            </div>

            <div className="flex-1 overflow-y-auto px-5 py-4 flex flex-col gap-4">
              {messages.length === 0 && (
                <p className="text-muted-foreground text-sm">
                  Ask me anything about what you're studying.
                </p>
              )}
              {messages.map((m, i) => (
                <div
                  key={i}
                  className={
                    "rounded-lg px-4 py-3 text-sm whitespace-pre-wrap max-w-[90%] " +
                    (m.role === "user"
                      ? "bg-primary/10 text-foreground self-end"
                      : "bg-card border border-border text-foreground self-start")
                  }
                >
                  {m.content}
                </div>
              ))}
              {isSending && (
                <div className="bg-card border border-border rounded-lg px-4 py-3 text-sm text-muted-foreground self-start">
                  Thinking...
                </div>
              )}
            </div>

            <div className="p-4 border-t border-border flex gap-2">
              <input
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && handleSend()}
                placeholder="Ask a follow-up..."
                className="flex-1 bg-muted text-foreground rounded-md px-3 py-2 text-sm outline-none border border-border focus:border-primary transition-colors"
              />
              <button
                onClick={handleSend}
                disabled={isSending || !input.trim()}
                className="bg-primary text-primary-foreground rounded-md px-3 py-2 disabled:opacity-40 transition-colors"
                aria-label="Send"
              >
                <Send size={16} />
              </button>
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
