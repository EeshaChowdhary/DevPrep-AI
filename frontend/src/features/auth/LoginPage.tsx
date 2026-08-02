import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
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
    <div className="min-h-screen bg-background flex items-center justify-center">
      <form
        onSubmit={handleSubmit(onSubmit)}
        className="bg-card p-8 rounded-lg w-full max-w-sm flex flex-col gap-4"
      >
        <h1 className="text-2xl font-bold text-primary mb-2">Log in</h1>

        <div className="flex flex-col gap-1">
          <label className="text-sm text-foreground">Email</label>
          <input
            type="email"
            {...register("email")}
            className="bg-muted text-foreground rounded-md px-3 py-2 outline-none border border-border focus:border-primary"
          />
          {errors.email && (
            <span className="text-destructive text-xs">{errors.email.message}</span>
          )}
        </div>

        <div className="flex flex-col gap-1">
          <label className="text-sm text-foreground">Password</label>
          <input
            type="password"
            {...register("password")}
            className="bg-muted text-foreground rounded-md px-3 py-2 outline-none border border-border focus:border-primary"
          />
          {errors.password && (
            <span className="text-destructive text-xs">{errors.password.message}</span>
          )}
        </div>

        {serverError && (
          <p className="text-destructive text-sm">{serverError}</p>
        )}

        <Button type="submit" disabled={isSubmitting} className="mt-2">
          {isSubmitting ? "Logging in..." : "Log in"}
        </Button>
      </form>
    </div>
  );
}
