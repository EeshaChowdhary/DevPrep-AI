import { motion } from "framer-motion";
import { Terminal } from "lucide-react";
import type { ReactNode } from "react";

const roadmap = ["Python", "SQL", "FastAPI", "Docker", "AWS"];

export function AuthLayout({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-screen bg-background flex">
      <div className="hidden lg:flex w-1/2 items-center justify-center p-12 border-r border-border">
        <div className="w-full max-w-md">
          <div className="flex items-center gap-2 mb-6">
            <Terminal className="text-primary" size={28} />
            <span className="text-xl font-bold text-foreground">DevPrep AI</span>
          </div>
          <p className="text-muted-foreground mb-8">
            Learn. Practice. Prepare. Grow.
          </p>

          <div className="rounded-lg border border-border bg-card overflow-hidden">
            <div className="flex items-center gap-1.5 px-4 py-2.5 border-b border-border bg-muted/40">
              <span className="w-2.5 h-2.5 rounded-full bg-destructive/70" />
              <span className="w-2.5 h-2.5 rounded-full bg-warning/70" />
              <span className="w-2.5 h-2.5 rounded-full bg-success/70" />
              <span className="ml-2 text-xs text-muted-foreground font-mono">roadmap.sh</span>
            </div>
            <div className="p-5 font-mono text-sm space-y-1.5">
              <p className="text-muted-foreground">$ devprep --init</p>
              <p className="text-secondary">Loading learning path...</p>
              {roadmap.map((step, i) => (
                <motion.p
                  key={step}
                  initial={{ opacity: 0, x: -8 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.4 + i * 0.3, duration: 0.3 }}
                  className="text-foreground"
                >
                  <span className="text-success">[x]</span> {step}
                </motion.p>
              ))}
              <motion.p
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.4 + roadmap.length * 0.3 + 0.2 }}
                className="text-muted-foreground"
              >
                <span className="animate-pulse">_</span>
              </motion.p>
            </div>
          </div>
        </div>
      </div>

      <div className="w-full lg:w-1/2 flex items-center justify-center p-8">
        <div className="w-full max-w-sm">{children}</div>
      </div>
    </div>
  );
}
