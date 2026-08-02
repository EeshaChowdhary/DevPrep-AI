import { Routes, Route } from "react-router-dom";
import { useAuth } from "@/context/AuthContext";
import { LoginPage } from "@/features/auth/LoginPage";
import { RegisterPage } from "@/features/auth/RegisterPage";
import { ProtectedRoute } from "@/routes/ProtectedRoute";

function HomePage() {
  const { user, logout } = useAuth();
  return (
    <div className="min-h-screen bg-background flex flex-col items-center justify-center gap-4">
      <h1 className="text-2xl font-bold text-primary">Home</h1>
      <div className="text-foreground text-center">
        <p>Logged in as: {user?.username}</p>
        <p>Email: {user?.email}</p>
        <button onClick={logout} className="mt-2 text-secondary underline">
          Logout
        </button>
      </div>
    </div>
  );
}

function App() {
  const { isLoading } = useAuth();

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
      <Route path="/register" element={<RegisterPage />} />
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <HomePage />
          </ProtectedRoute>
        }
      />
    </Routes>
  );
}

export default App;
