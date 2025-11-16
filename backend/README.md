# Multi-Agent LLM Orchestrator - Backend

A production-ready FastAPI backend that orchestrates three cloud-based LLM agents with automatic failover. The orchestrator tries agents in priority order (Gemini → Groq → OpenRouter) and automatically switches to the next agent if one fails.

## Features

- **Automatic Failover**: Seamlessly switches between agents if one fails or returns an error
- **Priority-Based Agent Selection**: Tries agents in order: Gemini → Groq → OpenRouter
- **Cloud-Based Architecture**: All agents use cloud APIs (no local models required)
- **Async Execution**: Fully async implementation for optimal performance
- **Error Resilience**: Graceful error handling - continues with next agent on failure
- **No Token Limits**: No restrictions on response length (configurable per agent if needed)

## Prerequisites

- **Python 3.8+** (Python 3.9 or higher recommended)
- **API Keys** for at least one of the following:
  - **Gemini API Key**: Get from https://makersuite.google.com/app/apikey
  - **Groq API Key**: Get from https://console.groq.com/keys
  - **OpenRouter API Key**: Get from https://openrouter.ai/keys

**Note**: You need at least one API key. The system will automatically try agents in priority order and use the first available one.

## Installation (Windows)

### Step 1: Install Python

1. Download Python from https://www.python.org/downloads/
2. During installation, check "Add Python to PATH"
3. Verify installation: Open PowerShell and run:
   ```powershell
   python --version
   ```

### Step 2: Set Up Backend

1. Navigate to the backend directory:
   ```powershell
   cd backend
   ```

2. Create a virtual environment (recommended):
   ```powershell
   python -m venv venv
   ```

3. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   
   If you get an execution policy error, run:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

5. Configure environment variables:
   - Copy `.env.example` to `.env`:
     ```powershell
     copy .env.example .env
     ```
   - Edit `.env` and add your API keys:
     ```
     GEMINI_API_KEY=your_gemini_api_key_here
     GROQ_API_KEY=your_groq_api_key_here
     OPENROUTER_API_KEY=your_openrouter_api_key_here
     ```
   
   **Important**: You only need at least one API key. The system will automatically use the first available agent.

## Running the Backend

### Development Mode

From the `backend` directory:

```powershell
# Make sure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Run the server with uvicorn (recommended)
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Or run directly (alternative):

```powershell
# From the backend directory
python main.py
```

Or use the run script:

```powershell
python run.py
```

The API will be available at:
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## API Endpoints

### POST /prompt

Process a prompt through multi-agent orchestration with automatic failover.

**Request:**
```json
{
  "prompt": "Your question or request here"
}
```

**Response:**
```json
{
  "refined_output": "Response from the first successful agent"
}
```

**Example using PowerShell:**
```powershell
$body = @{
    prompt = "What is machine learning?"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/prompt" -Method POST -Body $body -ContentType "application/json"
```

**Example using curl:**
```powershell
curl -X POST "http://localhost:8000/prompt" -H "Content-Type: application/json" -d "{\"prompt\": \"What is machine learning?\"}"
```

### GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## How It Works

### Agent Priority Order

The orchestrator tries agents in this priority order:

1. **Gemini Agent** (Highest Priority)
   - Free-tier available
   - Model: `gemini-1.5-flash-latest` (Note: May need API key format adjustments)
   - Get API key: https://makersuite.google.com/app/apikey

2. **Groq Agent** (Medium Priority) ✅ **WORKING**
   - Free-tier available
   - Model: `llama-3.3-70b-versatile`
   - Get API key: https://console.groq.com/keys

3. **OpenRouter Agent** (Lowest Priority / Fallback) ✅ **WORKING**
   - Free-tier available
   - Model: `meta-llama/llama-3.2-3b-instruct:free`
   - Get API key: https://openrouter.ai/keys

### Automatic Failover

1. User submits prompt → Backend receives at `/prompt` endpoint
2. Orchestrator tries **Gemini** agent first
3. If Gemini fails (returns `None`, times out, or errors) → Automatically tries **Groq**
4. If Groq fails → Automatically tries **OpenRouter**
5. If all agents fail → Returns error message with helpful instructions
6. First successful agent's response is returned immediately

### Error Handling

- **Agent Failure**: Logs error and automatically tries next agent
- **Timeout**: 60-second timeout per agent request
- **API Errors**: HTTP errors are caught and logged, failover occurs automatically
- **All Agents Fail**: Returns meaningful error message suggesting to check API keys

## Project Structure

```
backend/
├── main.py              # FastAPI application
├── orchestrator.py      # Multi-agent orchestration with failover
├── agents/
│   ├── __init__.py
│   ├── gemini_agent.py   # Gemini API agent
│   ├── groq_agent.py     # Groq API agent
│   └── openrouter_agent.py # OpenRouter API agent
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
└── README.md           # This file
```

## Configuration

### Environment Variables

Create `backend/.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

**Note**: You only need at least one API key. Add keys for the agents you want to use.

### Timeout Configuration

Each agent has a 60-second timeout. To change this, edit the `timeout` attribute in each agent file:
- `agents/gemini_agent.py`
- `agents/groq_agent.py`
- `agents/openrouter_agent.py`

### Model Selection

You can change the models used by each agent:

- **Groq**: Edit `self.model` in `agents/groq_agent.py` (currently: `llama-3.3-70b-versatile`)
- **OpenRouter**: Edit `self.model` in `agents/openrouter_agent.py` (currently: `meta-llama/llama-3.2-3b-instruct:free`)
- **Gemini**: Edit the `url` in `agents/gemini_agent.py` (currently trying: `gemini-1.5-flash-latest`)

**Note**: If Gemini API fails, the system will automatically use Groq or OpenRouter due to failover.

## Troubleshooting

### No API Keys Set

**Error**: "All agents failed to process the prompt"

**Solution**: 
- Ensure at least one API key is set in `.env` file
- Verify API keys are correct and active
- Check that `.env` file is in the `backend/` directory

### Gemini API Errors

- Verify your API key is valid: https://makersuite.google.com/app/apikey
- Check API quota/limits on Google Cloud Console
- Ensure the key has proper permissions

### Groq API Errors

- Verify your API key is valid: https://console.groq.com/keys
- Check rate limits on Groq console
- Ensure you're using the correct model name

### OpenRouter API Errors

- Verify your API key is valid: https://openrouter.ai/keys
- Check account balance if using paid models
- Ensure model name is correct and available

### Port Already in Use

If port 8000 is already in use:

```powershell
# Change port in main.py or use:
uvicorn main:app --port 8001
```

### Import Errors

- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`
- Verify you're in the `backend/` directory when running

## Testing

Test the API with a simple prompt:

```powershell
$testPrompt = @{
    prompt = "Explain quantum computing in simple terms"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/prompt" -Method POST -Body $testPrompt -ContentType "application/json"
```

Check which agent was used by viewing the server logs.

## Next Steps

1. Start the backend server
2. Configure at least one API key in `.env`
3. Test the `/prompt` endpoint
4. Start the frontend application (if using)
5. Monitor logs to see which agents are being used

## License

MIT
