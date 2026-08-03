export type TopicDifficulty = "BEGINNER" | "INTERMEDIATE" | "ADVANCED";

export interface Topic {
  id: string;
  category_id: string;
  prerequisite_topic_id: string | null;
  title: string;
  slug: string;
  difficulty: TopicDifficulty;
  estimated_minutes: number;
  icon: string | null;
  color: string | null;
  display_order: number;
  is_published: boolean;
}
