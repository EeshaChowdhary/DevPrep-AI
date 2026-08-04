import { Sparkles } from "lucide-react";
import { useAIMentor } from "@/context/AIMentorContext";

export function AskMentorButton({ label, prompt }: { label: string; prompt: string }) {
  const { openMentor } = useAIMentor();
  return (
    <button
      onClick={() => openMentor(prompt)}
      className="flex items-center gap-1.5 text-xs font-medium text-primary hover:text-primary/80 transition-colors"
    >
      <Sparkles size={12} />
      {label}
    </button>
  );
}
