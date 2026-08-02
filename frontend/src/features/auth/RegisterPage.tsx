import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useNavigate, Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { useAuth } from "@/context/AuthContext";
import { registerUser, loginUser } from "@/api/auth";

const registerSchema = z.object({
  email: z.string().email("Enter a valid email"),
  username: z.string().min(3, "Username must be at least 3 characters"),
  password: z.string().min(8, "Password must be at least 8 characters"),
});

type RegisterFormValues = z.infer<typeof registerSchema>;

export function RegisterPage() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [serverError, setServerError] = useState<string | null>(null);

  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<RegisterFormValues>({
    resolver: zodResolver(registerSchema),
  });

  async function onSubmit(values: RegisterFormValues) {
    setServerError(null);
    try {
      await registerUser(values);
      const tokens = await loginUser({ email: values.email, password: values.password });
      await login(tokens.access_token);
      navigate("/");
    } catch (err: any) {
      const detail = err?.response?.data?.detail;
      setServerError(typeof detail === "string" ? detail : "Registration failed");
    }
  }

  return (
    <div className="min-h-screen bg-background flex items-center justify-center">
      <form
        onSubmit={handleSubmit(onSubmit)}
        className="bg-card p-8 rounded-lg w-full max-w-sm flex flex-col gap-4"
      >
        <h1 className="text-2xl font-bold text-primary mb-2">Create account</h1>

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
          <label className="text-sm text-foreground">Username</label>
          <input
            type="text"
            {...register("username")}
            className="bg-muted text-foreground rounded-md px-3 py-2 outline-none border border-border focus:border-primary"
          />
          {errors.username && (
            <span className="text-destructive text-xs">{errors.username.message}</span>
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
          {isSubmitting ? "Creating account..." : "Create account"}
        </Button>

        <p className="text-sm text-muted-foreground text-center">
          Already have an account?{" "}
          <Link to="/login" className="text-secondary underline">
            Log in
          </Link>
        </p>
      </form>
    </div>
  );
}
