const NOTES_READ_KEY = "devprep_notes_read";
const TOPICS_VISITED_KEY = "devprep_topics_visited";

function getSet(key: string): Set<string> {
  const raw = localStorage.getItem(key);
  return new Set(raw ? JSON.parse(raw) : []);
}

function saveSet(key: string, set: Set<string>) {
  localStorage.setItem(key, JSON.stringify(Array.from(set)));
}

export function markNoteRead(noteId: string) {
  const set = getSet(NOTES_READ_KEY);
  set.add(noteId);
  saveSet(NOTES_READ_KEY, set);
}

export function getNotesReadCount(): number {
  return getSet(NOTES_READ_KEY).size;
}

export function markTopicVisited(topicId: string) {
  const set = getSet(TOPICS_VISITED_KEY);
  set.add(topicId);
  saveSet(TOPICS_VISITED_KEY, set);
}

export function getTopicsVisitedCount(): number {
  return getSet(TOPICS_VISITED_KEY).size;
}
