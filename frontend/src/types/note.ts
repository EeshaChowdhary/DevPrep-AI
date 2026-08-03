export interface Note {
  id: string;
  topic_id: string;
  title: string;
  summary: string | null;
  content: string;
  reading_time: number;
  created_at: string;
  updated_at: string;
}
