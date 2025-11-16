# Multi-Agent LLM Orchestrator - Frontend

A minimal, user-friendly Next.js frontend for the Multi-Agent LLM Orchestrator.

## Features

- Clean and modern UI
- Single input box for user prompts
- Loading indicators during processing
- Error handling with meaningful messages
- Responsive design for mobile and desktop
- Displays final refined output only

## Prerequisites

- **Node.js 18+** and **npm** or **yarn**
- Backend server running (see backend README)

## Installation (Windows)

### Step 1: Install Node.js

1. Download Node.js from https://nodejs.org/
2. Install Node.js (includes npm)
3. Verify installation:
   ```powershell
   node --version
   npm --version
   ```

### Step 2: Set Up Frontend

1. Navigate to the frontend directory:
   ```powershell
   cd frontend
   ```

2. Install dependencies:
   ```powershell
   npm install
   ```

3. (Optional) Configure backend URL:
   - Copy `.env.local.example` to `.env.local`:
     ```powershell
     copy .env.local.example .env.local
     ```
   - Edit `.env.local` if your backend is running on a different URL:
     ```
     NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
     ```

## Running the Frontend

### Development Mode

```powershell
npm run dev
```

The frontend will be available at:
- **Frontend**: http://localhost:3000

### Production Build

```powershell
# Build the application
npm run build

# Start production server
npm start
```

## Usage

1. **Start the backend server** (see backend README)
2. **Start the frontend server**: `npm run dev`
3. **Open your browser** to http://localhost:3000
4. **Enter a prompt** in the text area
5. **Click Submit** and wait for the refined output

## Example Prompts

- Simple: `"Explain quantum computing in simple terms"`
- Complex: `"What is machine learning? How does it work? What are its applications?"`
- Multi-part: 
  ```
  1. Explain neural networks
  2. Compare them to traditional algorithms
  3. List their advantages
  ```

## Project Structure

```
frontend/
├── pages/
│   ├── _app.js      # Next.js app wrapper
│   └── index.js     # Main page component
├── package.json     # Dependencies
├── .env.local       # Environment variables (create from .env.local.example)
└── README.md        # This file
```

## Configuration

### Environment Variables

- `NEXT_PUBLIC_BACKEND_URL`: Backend API URL (default: http://localhost:8000)

Create `.env.local` to override:
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

## Troubleshooting

### Cannot connect to backend
- Ensure backend is running on http://localhost:8000
- Check `.env.local` if backend URL is different
- Verify CORS is enabled in backend (should be by default)

### Port 3000 already in use
- Change port: `npm run dev -- -p 3001`

### Build errors
- Clear `.next` folder: `rm -rf .next` (or delete manually on Windows)
- Reinstall dependencies: `rm -rf node_modules && npm install`

### Module not found errors
- Run `npm install` again
- Delete `node_modules` and `package-lock.json`, then reinstall

## Next Steps

1. Ensure backend is running
2. Start frontend: `npm run dev`
3. Open browser to http://localhost:3000
4. Test with a prompt

## License

MIT


