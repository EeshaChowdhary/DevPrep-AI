import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useNavigate, Link } from "react-router-dom";
import { Mail, Lock, User } from "lucide-react";
import { Button } from "@/components/ui/button";
import { AuthLayout } from "@/components/auth/AuthLayout";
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
    <AuthLayout>
      <form onSubmit={handleSubmit(onSubmit)} className="flex flex-col gap-5">
        <div>
          <h1 className="text-2xl font-bold text-foreground">Create your account</h1>
          <p className="text-sm text-muted-foreground mt-1">
            Start building your interview prep streak.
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
          <label className="text-sm text-foreground">Username</label>
          <div className="relative">
            <User className="absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" size={16} />
            <input
              type="text"
              autoComplete="username"
              {...register("username")}
              className="w-full bg-muted text-foreground rounded-md pl-9 pr-3 py-2 outline-none border border-border focus:border-primary transition-colors"
            />
          </div>
          {errors.username && (
            <span className="text-destructive text-xs">{errors.username.message}</span>
          )}
        </div>

        <div className="flex flex-col gap-1.5">
          <label className="text-sm text-foreground">Password</label>
          <div className="relative">
            <Lock className="absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" size={16} />
            <input
              type="password"
              autoComplete="new-password"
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
          {isSubmitting ? "Creating account..." : "Create account"}
        </Button>

        <p className="text-sm text-muted-foreground text-center">
          Already have an account?{" "}
          <Link to="/login" className="text-secondary underline">
            Log in
          </Link>
        </p>
      </form>
    </AuthLayout>
  );
}
