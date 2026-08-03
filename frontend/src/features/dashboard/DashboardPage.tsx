import { motion } from "framer-motion";
import { Link } from "react-router-dom";
import { Zap, TrendingUp, Flame, ArrowRight } from "lucide-react";
import { AppHeader } from "@/components/layout/AppHeader";
import { useAuth } from "@/context/AuthContext";

export function DashboardPage() {
  const { user } = useAuth();

  const stats = [
    { label: "XP", value: user?.xp ?? 0, icon: Zap, color: "text-primary" },
    { label: "Level", value: user?.level ?? 1, icon: TrendingUp, color: "text-secondary" },
    { label: "Day streak", value: user?.current_streak ?? 0, icon: Flame, color: "text-warning" },
  ];

  return (
    <div className="min-h-screen bg-background">
      <AppHeader />

      <div className="relative overflow-hidden">
        <div className="absolute -top-24 left-1/2 -translate-x-1/2 w-[600px] h-[600px] bg-primary/20 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute top-40 right-0 w-[400px] h-[400px] bg-secondary/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative max-w-6xl mx-auto px-6 pt-16 pb-10">
          <motion.div
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4 }}
          >
            <p className="text-sm text-secondary font-mono mb-2">$ whoami</p>
            <h1 className="text-4xl font-bold text-foreground mb-2">
              Welcome back, {user?.username}
            </h1>
            <p className="text-muted-foreground max-w-md">
              Pick up where you left off, or jump into a fresh topic in the Learning Hub.
            </p>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4, delay: 0.1 }}
            className="grid grid-cols-1 sm:grid-cols-3 gap-4 mt-10"
          >
            {stats.map((stat) => (
              <div
                key={stat.label}
                className="bg-card border border-border rounded-lg p-5 flex items-center gap-4"
              >
                <div className={"w-10 h-10 rounded-md bg-muted flex items-center justify-center " + stat.color}>
                  <stat.icon size={20} />
                </div>
                <div>
                  <p className="text-2xl font-bold text-foreground">{stat.value}</p>
                  <p className="text-sm text-muted-foreground">{stat.label}</p>
                </div>
              </div>
            ))}
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4, delay: 0.2 }}
          >
            <Link
              to="/topics"
              className="inline-flex items-center gap-2 mt-10 bg-primary text-primary-foreground rounded-md px-5 py-2.5 font-medium hover:bg-primary/80 transition-colors"
            >
              Continue to Learning Hub
              <ArrowRight size={16} />
            </Link>
          </motion.div>
        </div>
      </div>
    </div>
  );
}
