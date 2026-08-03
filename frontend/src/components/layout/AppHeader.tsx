import { Link } from "react-router-dom";
import { Terminal, LogOut } from "lucide-react";
import { useAuth } from "@/context/AuthContext";
export function AppHeader() {
  const { user, logout } = useAuth();
  return (
    <header className="sticky top-0 z-10 bg-background/80 backdrop-blur border-b border-border">
      <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
        <Link to="/" className="flex items-center gap-2">
          <Terminal className="text-primary" size={22} />
          <span className="font-bold text-foreground">DevPrep AI</span>
        </Link>
        <nav className="flex items-center gap-6">
          <Link to="/topics" className="text-sm text-muted-foreground hover:text-foreground transition-colors">
            Learning Hub
          </Link>
          <Link to="/achievements" className="text-sm text-muted-foreground hover:text-foreground transition-colors">
            Achievements
          </Link>
          <div className="flex items-center gap-3">
            <span className="text-sm text-foreground">{user?.username}</span>
            <button
              onClick={logout}
              className="text-muted-foreground hover:text-destructive transition-colors"
              aria-label="Log out"
            >
              <LogOut size={18} />
            </button>
          </div>
        </nav>
      </div>
    </header>
  );
}
