import sys
import os

sys.path.append(os.getcwd())

from app.db import base  # noqa: F401  (registers all models before any query runs)
from app.db.session import SessionLocal
from app.models.topic import TopicCategory

db = SessionLocal()

categories = ["Python", "SQL", "FastAPI", "Git & GitHub", "Docker", "AWS", "REST APIs", "Authentication"]

for name in categories:
    slug = name.lower().replace(" & ", "-").replace(" ", "-")
    exists = db.query(TopicCategory).filter_by(slug=slug).first()
    if not exists:
        db.add(TopicCategory(name=name, slug=slug))

db.commit()

all_categories = db.query(TopicCategory).all()
print("Seeded categories:")
for c in all_categories:
    print(f"  {c.name} -> {c.id}")

db.close()
