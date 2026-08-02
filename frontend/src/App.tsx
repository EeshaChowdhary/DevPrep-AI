import { Routes, Route } from "react-router-dom";
import { useAuth } from "@/context/AuthContext";
import { LoginPage } from "@/features/auth/LoginPage";

function App() {
  const { user, isLoading, logout } = useAuth();

  if (isLoading) {
    return (
      <div className="min-h-screen bg-background flex items-center justify-center">
        <p className="text-foreground">Loading...</p>
      </div>
    );
  }

  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route
        path="/"
        element={
          <div className="min-h-screen bg-background flex flex-col items-center justify-center gap-4">
            <h1 className="text-2xl font-bold text-primary">Home</h1>
            {user ? (
              <div className="text-foreground text-center">
                <p>Logged in as: {user.username}</p>
                <p>Email: {user.email}</p>
                <button onClick={logout} className="mt-2 text-secondary underline">
                  Logout
                </button>
              </div>
            ) : (
              <p className="text-muted-foreground">Not logged in</p>
            )}
          </div>
        }
      />
    </Routes>
  );
}

export default App;
