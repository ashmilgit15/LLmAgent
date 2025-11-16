# LLM Model Selector

A production-grade web application for interacting with multiple Large Language Models through a unified interface.

## Supported Models

1. **Gemini 2.0 Flash** (Google) - `gemini-2.0-flash`
2. **Groq GPT-OSS 120B** - `openai/gpt-oss-120b`
3. **OpenRouter Mixtral 8x7B** - `mistralai/mixtral-8x7b-instruct`

## Tech Stack

- **Backend**: FastAPI (Python) - Async REST API
- **Frontend**: Next.js (React) - Modern web UI
- **HTTP Client**: httpx (async)

## Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

## Setup Instructions

### 1. Clone and Navigate

```bash
cd LLmagent
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# Edit .env and add your API keys
```

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env.local
# Edit .env.local if needed (default: http://localhost:8000)
```

### 4. Get API Keys

You need API keys from the following providers:

- **Gemini**: https://makersuite.google.com/app/apikey
- **Groq**: https://console.groq.com/keys
- **OpenRouter**: https://openrouter.ai/keys

Add them to `backend/.env`:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### 5. Run Locally

**Start Backend** (from `backend/` directory):

```bash
uvicorn main:app --reload
```

Backend will run on: `http://localhost:8000`

**Start Frontend** (from `frontend/` directory):

```bash
npm run dev
```

Frontend will run on: `http://localhost:3000`

### 6. Access the Application

Open your browser and navigate to:
```
http://localhost:3000
```

## Usage

1. Select a model from the dropdown
2. Enter your prompt in the text area
3. Click "Send"
4. View the response from the selected model

## API Documentation

### Endpoint: `POST /api/chat`

**Request:**
```json
{
  "model": "gemini-2.0-flash",
  "prompt": "Explain quantum computing"
}
```

**Response:**
```json
{
  "response": "Quantum computing is...",
  "model": "gemini-2.0-flash"
}
```

**Error Response:**
```json
{
  "error": "Missing API key or invalid model"
}
```

## Project Structure

```
LLmagent/
├── backend/
│   ├── main.py              # FastAPI app with /api/chat endpoint
│   ├── requirements.txt      # Python dependencies
│   ├── .env                 # API keys (not in git)
│   └── .env.example         # Template for API keys
├── frontend/
│   ├── pages/
│   │   ├── index.js         # Main UI with dropdown
│   │   └── _app.js          # Next.js app wrapper
│   ├── package.json         # Node dependencies
│   ├── .env.local           # Frontend config (not in git)
│   └── .env.example         # Template for frontend config
└── README.md                # This file
```

## Features

✅ **Async API calls** - Non-blocking, high performance  
✅ **Clean error handling** - User-friendly error messages  
✅ **No token limits** - Unless enforced by provider  
✅ **Modular design** - Easy to add new models  
✅ **Responsive UI** - Works on desktop and mobile  
✅ **Production-ready** - Clean, maintainable code  

## Troubleshooting

**Backend won't start:**
- Ensure virtual environment is activated
- Check Python version: `python --version`
- Verify all dependencies installed: `pip list`

**Frontend won't start:**
- Delete `node_modules` and `.next`, then run `npm install`
- Check Node version: `node --version`

**API errors:**
- Verify API keys in `backend/.env`
- Check backend logs for detailed error messages
- Ensure backend is running on port 8000

**CORS errors:**
- Ensure backend CORS settings allow `http://localhost:3000`
- Check `NEXT_PUBLIC_BACKEND_URL` in `frontend/.env.local`

## License

MIT
