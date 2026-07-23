# StudyMate AI Service

FastAPI service for AI-powered features including text summarization.

## Project Structure

```
StudyMate-AI-service/
├── src/
│   ├── controllers/      # API endpoint handlers
│   ├── services/         # Business logic
│   ├── interfaces/       # Data models and DTOs
│   └── main.ts           # Application entry point
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Installation

```bash
pip install -r requirements.txt
```

## Running the Service

```bash
# Development
python src/main.ts

# Production with uvicorn
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## API Endpoints

### Health Check

- **GET** `/ai/health`
- Returns service health status

### Generate Summary

- **POST** `/ai/summary`
- Request body: `{ "content": "text to summarize" }`
- Returns: `{ "summary": "generated summary" }`

## API Documentation

Interactive API documentation available at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

source venv/bin/activate && pip install -r requirements.txt
