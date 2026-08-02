export interface User {
  id: string;
  email: string;
  username: string;
  xp: number;
  level: number;
  current_streak: number;
  is_verified: boolean;
  avatar_url: string | null;
  created_at: string;
}

export interface AuthTokens {
  access_token: string;
  token_type: string;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export interface RegisterPayload {
  email: string;
  username: string;
  password: string;
}
