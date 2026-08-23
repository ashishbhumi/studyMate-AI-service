# StudyMate AI Service

FastAPI microservice providing AI-powered features including text summarization, flashcard deck generation, quiz generation, and interactive chat powered by Google Gemini.

## 🚀 Prerequisites

Make sure you have the following installed on your system:
- **Python** (v3.10 or higher recommended)
- **pip** (Python package installer)

---

## 📂 Project Structure

```
studyMate-AI-service/
├── src/
│   ├── api/          # API routers and endpoints (v1)
│   ├── core/         # Config, logging, security, exceptions
│   ├── prompts/      # AI prompt templates
│   ├── schemas/      # Pydantic data models & DTOs
│   ├── services/     # Gemini service logic
│   ├── utils/        # Helper functions & validators
│   └── main.py       # Application entry point
├── requirements.txt  # Python dependencies
├── .env.example      # Environment variable template
└── README.md         # Documentation
```

---

## 🛠️ Step-by-Step Setup & How to Start

### 1. Clone & Navigate to Repository
```bash
cd studyMate-AI-service
```

### 2. Create & Activate Virtual Environment
```bash
# Create virtual environment
python3 -m venv venv

# Activate on macOS / Linux:
source venv/bin/activate

# (On Windows use: venv\Scripts\activate)
```

### 3. Install Dependencies
```bash
python3 -m pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Open `.env` and add your Google Gemini API key:
```env
GEMINI_API_KEY=your_google_gemini_api_key_here
```

### 5. Start the Service

#### Development Mode (with auto-reload)
```bash
python3 -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```
*(Or run main script directly)*:
```bash
python3 src/main.py
```
The server will start at `http://localhost:8000`.

---

## 📖 API Documentation & Endpoints

Once the server is running, explore interactive API documentation:
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

### Endpoints Summary:
- **GET** `/` - Service root info
- **GET** `/api/v1/health` - Check health status
- **POST** `/api/v1/summary` - Generate text summary
- **POST** `/api/v1/flashcards` - Generate flashcard deck
- **POST** `/api/v1/quiz` - Generate quiz questions
- **POST** `/api/v1/chat` - Interactive AI chat assistant

---

## 🔗 Related Services

- **Backend Service:** [studyMate-AI-backend](../studyMate-AI-backend) (NestJS + MySQL)
- **Frontend App:** [studyMate-AI-fe](../studyMate-AI-fe) (Vite + React)
