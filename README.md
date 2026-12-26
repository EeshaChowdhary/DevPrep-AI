# 🚀 DevPrep AI

An AI-powered interview preparation and learning platform designed to help students strengthen their technical skills through interactive learning tools and AI assistance.

## 📌 About

DevPrep AI is a full-stack learning platform that helps students prepare for technical interviews and improve their programming knowledge.

It brings together study notes, flashcards, quizzes, AI-powered assistance, and personalized learning features in one application.

The project also includes an automated QA testing suite built with Python, Pytest, and Playwright to validate important application workflows.

## ✨ Features

- 🔐 **User Authentication** – User registration and login with JWT authentication.
- 🏠 **Personalized Dashboard** – Access learning activities and track progress.
- 📝 **Notes Management** – Create and manage study notes.
- 🃏 **Flashcards for Revision** – Revise important technical concepts.
- 🤖 **AI Learning Assistant** – AI-powered assistance for learning.
- 🧠 **Quiz Practice** – Practice and evaluate technical knowledge.
- 🏆 **Achievement Tracking** – Track learning milestones and achievements.

## 🛠️ Tech Stack

### Backend
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT Authentication

### Frontend
- React
- TypeScript
- Tailwind CSS
- Vite

### AI & Infrastructure
- Groq API
- Docker
- Docker Compose
- Nginx

### Testing & QA Automation
- Python
- Pytest
- Playwright
- Requests
- Pytest HTML Reports

## 🏗️ Application Architecture

- **Frontend:** React application built with TypeScript and Tailwind CSS.
- **Backend:** FastAPI REST APIs handle application logic and requests.
- **Database:** PostgreSQL with SQLAlchemy for database operations.
- **Authentication:** JWT-based authentication for protected routes.
- **AI Integration:** Groq API integration for AI-powered learning assistance.
- **Deployment:** Docker Compose for running application services.

## ⚙️ Getting Started

### Prerequisites

- Git
- Docker Desktop
- Groq API key (required for AI features)

### 1. Clone the repository

```bash
git clone https://github.com/EeshaChowdhary/DevPrep-AI.git
cd DevPrep-AI
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
JWT_SECRET_KEY=your-long-random-secret
GROQ_API_KEY=your-groq-api-key
```

Keep your `.env` file private. Never commit API keys or secrets to GitHub.

### 3. Start the application

```bash
docker compose up --build -d
```

### 4. Run database migrations

```bash
docker compose exec backend alembic upgrade head
```

### 5. Load sample data

```bash
docker compose exec backend python scripts/seed_categories.py
docker compose exec backend python scripts/seed_content.py
```

### 6. Access the application

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

## 🧪 QA Automation & Testing

Automated UI testing is implemented separately in the `devprep-tests/` directory using Python, Pytest, and Playwright.

### Test Coverage

| Test Case | Description |
|---|---|
| Registration Success | Validates successful user registration. |
| Login Success | Validates login with correct credentials. |
| Wrong Password | Verifies the appropriate error message for invalid credentials. |
| Route Protection | Checks that unauthenticated users cannot access protected routes. |

### 🐛 Bug Identified and Fixed

**Issue:** When a user entered an incorrect password, the backend returned a `401 Unauthorized` response. However, the frontend Axios interceptor treated it as an expired session and redirected the user instead of displaying the login error.

**Root Cause:** The global response interceptor handled login failures in the same way as other unauthorized responses.

**Fix:** Updated the Axios response interceptor to exclude the login endpoint from automatic redirection.

**Result:** Incorrect login attempts now display the appropriate error message without unnecessary redirection.

### Test Results

Latest successful execution:

**4 tests passed.**

The test suite generates:
- HTML test reports
- JUnit XML reports
- Screenshots on test failures
- Playwright execution traces for debugging

### Run Automated Tests Locally

With the application running through Docker:

```powershell
cd devprep-tests

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

playwright install chromium

pytest -v
```

### Test Reports

Generated test reports and failure artifacts are stored in:

```text
devprep-tests/
├── reports/
│   ├── report.html
│   └── results.xml
├── test-results/
└── tests/
    └── test_auth_ui.py
```

## 📸 Screenshots

### Login Page
![Login](images/login.png)

### Home Dashboard
![Home](images/home.png)

### 📚 Learning Hub
![Learning Hub](images/learning-hub.png)

### Notes
![Notes](images/notes.png)

### Flashcards
![Flashcards](images/flashcards.png)

### AI Assistant
![AI](images/ai.png)

### Quizzes
![Quizzes](images/quizzes.png)

### Achievements
![Achievements](images/achievements.png)

## 🎯 Key Learning Outcomes

- Full-stack application development
- REST API development using FastAPI
- Database design and integration
- JWT authentication and authorization
- AI API integration
- Docker-based application setup
- Automated UI testing using Pytest and Playwright
- Bug identification, debugging, and regression testing
- Test reporting and failure analysis

## 👩‍💻 Author

**Ghanta Eesha**

[GitHub Profile](https://github.com/EeshaChowdhary)

---

⭐ If you find this project interesting, feel free to explore the repository!