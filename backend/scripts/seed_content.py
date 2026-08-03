import sys, os
sys.path.append(os.getcwd())

from app.db import base
from app.db.session import SessionLocal
from app.models.topic import Topic, TopicCategory
from app.models.note import Note
from app.models.flashcard import Flashcard
from app.models.quiz import Quiz, QuizQuestion
from app.models.enums import TopicDifficulty, CardDifficulty

db = SessionLocal()


def get_category(slug):
    return db.query(TopicCategory).filter_by(slug=slug).first()


def get_or_create_topic(category_slug, title, difficulty, minutes, icon, color, order):
    category = get_category(category_slug)
    if category is None:
        print("Missing category:", category_slug)
        return None
    slug = title.lower().replace(" ", "-")
    existing = db.query(Topic).filter_by(slug=slug).first()
    if existing:
        return existing
    topic = Topic(
        category_id=category.id, title=title, slug=slug, difficulty=difficulty,
        estimated_minutes=minutes, icon=icon, color=color, display_order=order, is_published=True,
    )
    db.add(topic)
    db.commit()
    db.refresh(topic)
    return topic


def add_note(topic, title, summary, content, reading_time):
    if db.query(Note).filter_by(topic_id=topic.id, title=title).first():
        return
    db.add(Note(topic_id=topic.id, title=title, summary=summary, content=content, reading_time=reading_time))


def add_flashcard(topic, question, answer, difficulty, hint, order):
    if db.query(Flashcard).filter_by(topic_id=topic.id, question=question).first():
        return
    db.add(Flashcard(topic_id=topic.id, question=question, answer=answer, difficulty=difficulty, hint=hint, display_order=order))


def add_quiz(topic, title, difficulty, questions):
    if db.query(Quiz).filter_by(topic_id=topic.id, title=title).first():
        return
    quiz = Quiz(topic_id=topic.id, title=title, difficulty=difficulty)
    db.add(quiz)
    db.commit()
    db.refresh(quiz)
    for q in questions:
        db.add(QuizQuestion(
            quiz_id=quiz.id, question_text=q["q"], options=q["options"],
            correct_answer=q["correct"], explanation=q["explanation"], points=10,
        ))
    db.commit()


python_topic = db.query(Topic).filter_by(slug="python-basics").first()
if python_topic:
    add_note(python_topic, "Loops", "For and while loops in Python", "Python supports for and while loops for repeating actions over a sequence or condition.", 6)
    add_note(python_topic, "Functions", "Defining reusable code blocks", "Functions are defined using def and let you package logic for reuse.", 7)
    add_flashcard(python_topic, "What is a for loop used for?", "Iterating over a sequence", CardDifficulty.EASY, "Think repetition", 2)
    add_flashcard(python_topic, "What does len() return?", "The number of items in an object", CardDifficulty.EASY, None, 3)
    add_flashcard(python_topic, "What is a list comprehension?", "A concise way to create lists", CardDifficulty.MEDIUM, "Square brackets with a for inside", 4)
    add_quiz(python_topic, "Python Basics Quiz - Medium", CardDifficulty.MEDIUM, [
        {"q": "What does len() return?", "options": {"A": "Type", "B": "Length", "C": "Value", "D": "Index"}, "correct": "B", "explanation": "len() returns the number of items."},
        {"q": "Which keyword creates a loop?", "options": {"A": "for", "B": "def", "C": "class", "D": "import"}, "correct": "A", "explanation": "for starts a loop."},
        {"q": "What is 3 // 2 in Python?", "options": {"A": "1.5", "B": "1", "C": "2", "D": "0"}, "correct": "B", "explanation": "// is integer floor division."},
    ])
    db.commit()

topics_data = [
    dict(category="sql", title="SQL Fundamentals", difficulty=TopicDifficulty.BEGINNER, minutes=25, icon="database", color="#38BDF8", order=1,
        notes=[
            ("SELECT Statements", "Querying data from tables", "The SELECT statement retrieves rows from one or more tables.", 6),
            ("JOINs", "Combining rows from multiple tables", "INNER JOIN returns rows that have matching values in both tables.", 8),
            ("WHERE Clause", "Filtering query results", "WHERE filters rows based on a condition before they are returned.", 5),
        ],
        flashcards=[
            ("What does SELECT * do?", "Selects all columns from a table", CardDifficulty.EASY, None),
            ("What is a PRIMARY KEY?", "A column that uniquely identifies each row", CardDifficulty.EASY, None),
            ("What does INNER JOIN return?", "Only matching rows from both tables", CardDifficulty.MEDIUM, "Think intersection"),
            ("What is a foreign key?", "A column referencing a primary key in another table", CardDifficulty.MEDIUM, None),
        ],
        quizzes=[("SQL Fundamentals Quiz - Easy", CardDifficulty.EASY, [
            {"q": "Which keyword retrieves data?", "options": {"A": "GET", "B": "SELECT", "C": "FETCH", "D": "PULL"}, "correct": "B", "explanation": "SELECT retrieves data from a table."},
            {"q": "Which clause filters rows?", "options": {"A": "WHERE", "B": "ORDER BY", "C": "GROUP BY", "D": "HAVING"}, "correct": "A", "explanation": "WHERE filters rows before grouping."},
            {"q": "What does DISTINCT do?", "options": {"A": "Sorts rows", "B": "Removes duplicates", "C": "Joins tables", "D": "Deletes rows"}, "correct": "B", "explanation": "DISTINCT removes duplicate rows."},
        ])]),
    dict(category="fastapi", title="FastAPI Fundamentals", difficulty=TopicDifficulty.INTERMEDIATE, minutes=30, icon="zap", color="#10B981", order=1,
        notes=[
            ("Path Operations", "Defining API routes", "FastAPI uses decorators like @app.get() to define routes.", 6),
            ("Pydantic Models", "Validating request and response data", "Pydantic models define the shape and validation rules of your data.", 7),
            ("Dependency Injection", "Sharing logic across routes", "Depends() lets you inject reusable logic such as database sessions into routes.", 8),
        ],
        flashcards=[
            ("What does @app.get() do?", "Registers a GET route handler", CardDifficulty.EASY, None),
            ("What is Pydantic used for?", "Data validation and serialization", CardDifficulty.EASY, None),
            ("What does Depends() do?", "Injects reusable dependencies into a route", CardDifficulty.MEDIUM, "Think shared logic"),
            ("Why use async def in FastAPI?", "To handle requests without blocking the server", CardDifficulty.HARD, None),
        ],
        quizzes=[("FastAPI Fundamentals Quiz - Easy", CardDifficulty.EASY, [
            {"q": "Which library does FastAPI use for data validation?", "options": {"A": "Marshmallow", "B": "Pydantic", "C": "Cerberus", "D": "Django Forms"}, "correct": "B", "explanation": "FastAPI uses Pydantic for validation."},
            {"q": "Which decorator defines a POST route?", "options": {"A": "@app.post()", "B": "@app.send()", "C": "@app.create()", "D": "@app.new()"}, "correct": "A", "explanation": "@app.post() defines a POST endpoint."},
            {"q": "What server commonly runs a FastAPI app?", "options": {"A": "Gunicorn only", "B": "Uvicorn", "C": "Apache", "D": "Nginx"}, "correct": "B", "explanation": "Uvicorn is the ASGI server commonly used."},
        ])]),
    dict(category="git-github", title="Git and GitHub Essentials", difficulty=TopicDifficulty.BEGINNER, minutes=20, icon="git-branch", color="#F97316", order=1,
        notes=[
            ("Git Basics", "Tracking changes in your code", "Git is a distributed version control system for tracking changes over time.", 5),
            ("Branching", "Working on features in isolation", "Branches let you work on features without affecting the main codebase.", 6),
            ("Pull Requests", "Proposing changes on GitHub", "A pull request proposes merging changes from one branch into another.", 5),
        ],
        flashcards=[
            ("What does git commit do?", "Saves a snapshot of staged changes", CardDifficulty.EASY, None),
            ("What does git branch do?", "Lists or creates branches", CardDifficulty.EASY, None),
            ("What is a merge conflict?", "When Git cannot automatically reconcile changes", CardDifficulty.MEDIUM, None),
            ("What does git rebase do?", "Reapplies commits on top of another base commit", CardDifficulty.HARD, None),
        ],
        quizzes=[("Git and GitHub Quiz - Easy", CardDifficulty.EASY, [
            {"q": "Which command stages changes?", "options": {"A": "git add", "B": "git push", "C": "git commit", "D": "git clone"}, "correct": "A", "explanation": "git add stages changes for commit."},
            {"q": "Which command uploads commits to GitHub?", "options": {"A": "git pull", "B": "git push", "C": "git fetch", "D": "git merge"}, "correct": "B", "explanation": "git push uploads local commits."},
            {"q": "What is a fork?", "options": {"A": "A copy of a repo under your account", "B": "A branch", "C": "A commit", "D": "A tag"}, "correct": "A", "explanation": "Forking copies a repo to your own account."},
        ])]),
    dict(category="docker", title="Docker Basics", difficulty=TopicDifficulty.INTERMEDIATE, minutes=25, icon="box", color="#0EA5E9", order=1,
        notes=[
            ("Containers vs VMs", "Why containers are lightweight", "Containers share the host OS kernel, unlike full virtual machines.", 6),
            ("Dockerfile", "Defining how to build an image", "A Dockerfile lists the steps needed to build a Docker image.", 7),
            ("Docker Compose", "Running multiple containers together", "docker-compose.yml defines and runs multi-container applications.", 6),
        ],
        flashcards=[
            ("What is a Docker image?", "A blueprint used to create containers", CardDifficulty.EASY, None),
            ("What is a container?", "A running instance of an image", CardDifficulty.EASY, None),
            ("What does docker-compose up do?", "Starts all services defined in docker-compose.yml", CardDifficulty.MEDIUM, None),
            ("What is a volume in Docker?", "Persistent storage outside the container lifecycle", CardDifficulty.HARD, None),
        ],
        quizzes=[("Docker Basics Quiz - Easy", CardDifficulty.EASY, [
            {"q": "What file defines how to build an image?", "options": {"A": "docker.yml", "B": "Dockerfile", "C": "image.json", "D": "build.sh"}, "correct": "B", "explanation": "Dockerfile defines image build steps."},
            {"q": "Which command lists running containers?", "options": {"A": "docker ps", "B": "docker list", "C": "docker show", "D": "docker status"}, "correct": "A", "explanation": "docker ps lists running containers."},
            {"q": "What does docker-compose manage?", "options": {"A": "Single container only", "B": "Multi-container apps", "C": "Git branches", "D": "Databases only"}, "correct": "B", "explanation": "Compose manages multi-container applications."},
        ])]),
    dict(category="aws", title="AWS Fundamentals", difficulty=TopicDifficulty.ADVANCED, minutes=35, icon="cloud", color="#F59E0B", order=1,
        notes=[
            ("EC2 Basics", "Virtual servers in the cloud", "EC2 provides resizable virtual compute capacity in the cloud.", 7),
            ("S3 Storage", "Object storage for the cloud", "S3 stores objects in buckets with very high durability.", 6),
            ("IAM", "Managing access and permissions", "IAM controls who can access what resources in AWS.", 6),
        ],
        flashcards=[
            ("What is EC2?", "A virtual server in AWS", CardDifficulty.EASY, None),
            ("What is S3 used for?", "Storing objects like files and backups", CardDifficulty.EASY, None),
            ("What does IAM manage?", "User permissions and access control", CardDifficulty.MEDIUM, None),
            ("What is a Security Group?", "A virtual firewall for EC2 instances", CardDifficulty.HARD, None),
        ],
        quizzes=[("AWS Fundamentals Quiz - Easy", CardDifficulty.EASY, [
            {"q": "What does EC2 provide?", "options": {"A": "Object storage", "B": "Virtual servers", "C": "DNS", "D": "Email"}, "correct": "B", "explanation": "EC2 provides virtual compute instances."},
            {"q": "What is S3 designed for?", "options": {"A": "Compute", "B": "Object storage", "C": "Networking", "D": "Monitoring"}, "correct": "B", "explanation": "S3 is AWS's object storage service."},
            {"q": "What does IAM stand for?", "options": {"A": "Internet Access Management", "B": "Identity and Access Management", "C": "Instance Allocation Manager", "D": "Internal API Manager"}, "correct": "B", "explanation": "IAM manages identities and permissions."},
        ])]),
    dict(category="rest-apis", title="REST API Design", difficulty=TopicDifficulty.INTERMEDIATE, minutes=25, icon="server", color="#8B5CF6", order=1,
        notes=[
            ("HTTP Methods", "GET, POST, PUT, DELETE", "REST APIs use HTTP methods to represent actions on resources.", 6),
            ("Status Codes", "Communicating results to clients", "2xx means success, 4xx means a client error occurred.", 5),
            ("Resource Naming", "Designing clean URLs", "Use plural nouns for resources, for example /users.", 5),
        ],
        flashcards=[
            ("What does GET do?", "Retrieves a resource", CardDifficulty.EASY, None),
            ("What does POST do?", "Creates a new resource", CardDifficulty.EASY, None),
            ("What does a 404 mean?", "Resource not found", CardDifficulty.MEDIUM, None),
            ("What makes an API RESTful?", "It follows REST constraints like statelessness and resource-based URLs", CardDifficulty.HARD, None),
        ],
        quizzes=[("REST API Design Quiz - Easy", CardDifficulty.EASY, [
            {"q": "Which method updates a resource fully?", "options": {"A": "GET", "B": "PUT", "C": "DELETE", "D": "HEAD"}, "correct": "B", "explanation": "PUT replaces a resource entirely."},
            {"q": "What does a 201 status mean?", "options": {"A": "Created", "B": "Not Found", "C": "Unauthorized", "D": "Server Error"}, "correct": "A", "explanation": "201 means a resource was created."},
            {"q": "What does REST stand for?", "options": {"A": "Representational State Transfer", "B": "Remote State Transfer", "C": "Recursive State Transfer", "D": "Real-time State Transfer"}, "correct": "A", "explanation": "REST stands for Representational State Transfer."},
        ])]),
    dict(category="authentication", title="Authentication and JWT", difficulty=TopicDifficulty.INTERMEDIATE, minutes=25, icon="lock", color="#EF4444", order=1,
        notes=[
            ("Password Hashing", "Never store plaintext passwords", "Hashing is one-way; bcrypt is a commonly used hashing algorithm.", 6),
            ("JWT Structure", "Header, payload, signature", "A JWT is three base64-encoded parts separated by dots.", 6),
            ("Protected Routes", "Requiring a valid token", "Middleware checks the Authorization header before allowing access.", 5),
        ],
        flashcards=[
            ("Why hash passwords?", "So plaintext passwords are never stored", CardDifficulty.EASY, None),
            ("What are the 3 parts of a JWT?", "Header, payload, signature", CardDifficulty.EASY, None),
            ("What does the JWT signature verify?", "That the token has not been tampered with", CardDifficulty.MEDIUM, None),
            ("Why use short-lived access tokens?", "To limit the damage if a token is leaked", CardDifficulty.HARD, None),
        ],
        quizzes=[("Authentication and JWT Quiz - Easy", CardDifficulty.EASY, [
            {"q": "What algorithm is commonly used for password hashing?", "options": {"A": "MD5", "B": "bcrypt", "C": "Base64", "D": "AES"}, "correct": "B", "explanation": "bcrypt is a standard password hashing algorithm."},
            {"q": "What does JWT stand for?", "options": {"A": "Java Web Token", "B": "JSON Web Token", "C": "Joint Web Transfer", "D": "JavaScript Web Token"}, "correct": "B", "explanation": "JWT stands for JSON Web Token."},
            {"q": "Where is a JWT usually sent in a request?", "options": {"A": "URL query string only", "B": "Authorization header", "C": "Cookies only", "D": "Request body only"}, "correct": "B", "explanation": "JWTs are typically sent via the Authorization header."},
        ])]),
]

for t in topics_data:
    topic = get_or_create_topic(t["category"], t["title"], t["difficulty"], t["minutes"], t["icon"], t["color"], t["order"])
    if topic is None:
        continue
    for title, summary, content, reading_time in t["notes"]:
        add_note(topic, title, summary, content, reading_time)
    db.commit()
    for i, (question, answer, difficulty, hint) in enumerate(t["flashcards"]):
        add_flashcard(topic, question, answer, difficulty, hint, i + 1)
    db.commit()
    for quiz_title, quiz_difficulty, questions in t["quizzes"]:
        add_quiz(topic, quiz_title, quiz_difficulty, questions)

db.commit()
print("Seeding complete.")
print("Total topics:", db.query(Topic).count())
print("Total notes:", db.query(Note).count())
print("Total flashcards:", db.query(Flashcard).count())
print("Total quizzes:", db.query(Quiz).count())
print("Total quiz questions:", db.query(QuizQuestion).count())
db.close()
