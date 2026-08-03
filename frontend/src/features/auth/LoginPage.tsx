import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useNavigate, Link } from "react-router-dom";
import { Mail, Lock } from "lucide-react";
import { Button } from "@/components/ui/button";
import { AuthLayout } from "@/components/auth/AuthLayout";
import { useAuth } from "@/context/AuthContext";
import { loginUser } from "@/api/auth";

const loginSchema = z.object({
  email: z.string().email("Enter a valid email"),
  password: z.string().min(1, "Password is required"),
});

type LoginFormValues = z.infer<typeof loginSchema>;

export function LoginPage() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [serverError, setServerError] = useState<string | null>(null);

  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<LoginFormValues>({
    resolver: zodResolver(loginSchema),
  });

  async function onSubmit(values: LoginFormValues) {
    setServerError(null);
    try {
      const tokens = await loginUser(values);
      await login(tokens.access_token);
      navigate("/");
    } catch {
      setServerError("Incorrect email or password");
    }
  }

  return (
    <AuthLayout>
      <form onSubmit={handleSubmit(onSubmit)} className="flex flex-col gap-5">
        <div>
          <h1 className="text-2xl font-bold text-foreground">Welcome back</h1>
          <p className="text-sm text-muted-foreground mt-1">
            Log in to pick up where you left off.
          </p>
        </div>

        <div className="flex flex-col gap-1.5">
          <label className="text-sm text-foreground">Email</label>
          <div className="relative">
            <Mail className="absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" size={16} />
            <input
              type="email"
              autoComplete="email"
              {...register("email")}
              className="w-full bg-muted text-foreground rounded-md pl-9 pr-3 py-2 outline-none border border-border focus:border-primary transition-colors"
            />
          </div>
          {errors.email && (
            <span className="text-destructive text-xs">{errors.email.message}</span>
          )}
        </div>

        <div className="flex flex-col gap-1.5">
          <label className="text-sm text-foreground">Password</label>
          <div className="relative">
            <Lock className="absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" size={16} />
            <input
              type="password"
              autoComplete="current-password"
              {...register("password")}
              className="w-full bg-muted text-foreground rounded-md pl-9 pr-3 py-2 outline-none border border-border focus:border-primary transition-colors"
            />
          </div>
          {errors.password && (
            <span className="text-destructive text-xs">{errors.password.message}</span>
          )}
        </div>

        {serverError && <p className="text-destructive text-sm">{serverError}</p>}

        <Button type="submit" disabled={isSubmitting} className="mt-1">
          {isSubmitting ? "Logging in..." : "Log in"}
        </Button>

        <p className="text-sm text-muted-foreground text-center">
          New here?{" "}
          <Link to="/register" className="text-secondary underline">
            Create an account
          </Link>
        </p>
      </form>
    </AuthLayout>
  );
}
