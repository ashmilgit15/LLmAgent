# Quick Start Guide

## Installation & Setup

### 1. Install Ollama and Model

```powershell
# Download and install Ollama from https://ollama.ai

# Pull the required model
ollama pull deepseek-r1:7b

# Verify
ollama list
```

### 2. Backend Setup

```powershell
cd backend

# Create virtual environment
python -m venv venv

# Activate
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Create .env file and add your Gemini API key (optional)
# Copy .env.example to .env and edit it
```

### 3. Frontend Setup

```powershell
cd ..\frontend

# Install dependencies
npm install

# (Optional) Create .env.local for backend URL
# Copy .env.local.example to .env.local
```

## Running the Application

### Terminal 1 - Backend

```powershell
cd backend
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend runs at: http://localhost:8000

### Terminal 2 - Frontend

```powershell
cd frontend
npm run dev
```

Frontend runs at: http://localhost:3000

## Testing

1. Open http://localhost:3000 in your browser
2. Try these example prompts:

**Simple:**
- `"Explain quantum computing in simple terms"`

**Complex (will be split into subtasks):**
- `"What is machine learning? How does it work? What are its applications?"`

**Multi-part:**
```
1. Explain neural networks
2. Compare them to traditional algorithms
3. List their advantages
```

## What to Expect

- **First request**: May take 10-30 seconds (agents processing)
- **Subsequent requests**: Faster due to caching
- **Complex prompts**: Automatically split and processed in parallel
- **Output**: Refined, polished response from multiple agents

## Troubleshooting

### Backend won't start
- Ensure Ollama is running: `ollama serve`
- Check model is installed: `ollama list`
- Verify virtual environment is activated

### Frontend can't connect
- Ensure backend is running on port 8000
- Check CORS settings in backend/main.py

### Agent errors
- Check Ollama is running
- Verify Gemini API key in `.env` (if using Gemini)
- Check logs in terminal for details

## API Testing

Test the API directly:

```powershell
$body = @{
    prompt = "Explain quantum computing"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/prompt" -Method POST -Body $body -ContentType "application/json"
```

## Next Steps

- Customize token limits in `backend/orchestrator.py`
- Adjust caching size in `backend/main.py`
- Modify UI in `frontend/pages/index.js`
- Add more agents in `backend/agents/`


