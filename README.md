# Todo SaaS Backend API

FastAPI backend for centralizing todos across multiple channels (WhatsApp, Gmail, Slack, Teams, etc.)

## Setup

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

1. Install dependencies (already done with `uv add`):
```bash
uv sync
```

2. Create a `.env` file (if needed):
```bash
cp .env.example .env
```

3. Edit `.env` and add your credentials if using email reader:
   - `GMAIL_ADDRESS`: Your Gmail address
   - `GMAIL_APP_PASSWORD`: Your Google App Password (16-character password)

## Running the API Server

### Development Mode (with auto-reload)

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Or simply:

```bash
uv run python main.py
```

### Production Mode

```bash
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive API Docs**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

## API Endpoints

### Health Check

- **GET** `/health`
  - Returns the health status of the API
  - Response: `{ "status": "healthy", "message": "Service is running normally" }`

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application instance
│   ├── models/              # Pydantic response models
│   │   ├── __init__.py
│   │   └── health.py
│   └── routers/             # API route handlers
│       ├── __init__.py
│       └── health.py
├── email_reader/            # Email reading functionality
├── ai_agent/               # AI service for processing emails into todos
├── main.py                 # Application entry point
└── pyproject.toml          # Project dependencies (managed by uv)
```

## Email Reader (Legacy)

The email reader system can read emails from Gmail using Google App Passwords. See the email reader module for more details.

### Getting a Google App Password

1. Go to your [Google Account settings](https://myaccount.google.com/)
2. Enable **2-Step Verification** (required for App Passwords)
3. Go to **Security** → **2-Step Verification** → **App passwords**
4. Generate a new app password for "Mail"
5. Copy the 16-character password (spaces can be included or removed)

