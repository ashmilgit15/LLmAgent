import { useState } from 'react';
import axios from 'axios';
import Head from 'next/head';
import ModelSelector from '../components/ModelSelector';
import PromptInput from '../components/PromptInput';
import ResponsePanel from '../components/ResponsePanel';

export default function Home() {
  const [selectedModel, setSelectedModel] = useState('gemini-2.0-flash');
  const [prompt, setPrompt] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [touchDebug, setTouchDebug] = useState(''); // For debugging mobile touches

  const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000';

  const modelNames = {
    'gemini-2.0-flash': 'Gemini 2.0 Flash',
    'openai/gpt-oss-120b': 'Groq GPT-OSS-120B',
    'mistralai/mixtral-8x7b-instruct': 'OpenRouter Mixtral 8x7B',
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!prompt.trim()) {
      setError('Please enter a prompt');
      return;
    }

    setTouchDebug('Send button clicked at ' + new Date().toLocaleTimeString());
    setResponse('');
    setError('');
    setLoading(true);

    try {
      const res = await axios.post(
        `${BACKEND_URL}/api/chat`,
        {
          model: selectedModel,
          prompt: prompt.trim(),
        },
        {
          headers: { 'Content-Type': 'application/json' },
          timeout: 120000,
        }
      );

      if (res.data && res.data.response) {
        setResponse(res.data.response);
      } else {
        setError('Invalid response from server');
      }
    } catch (err) {
      if (err.response?.data?.error) {
        setError(err.response.data.error);
      } else if (err.response?.data?.detail) {
        setError(err.response.data.detail);
      } else if (err.request) {
        setError('Unable to connect to backend. Please ensure the server is running.');
      } else {
        setError(`Error: ${err.message}`);
      }
    } finally {
      setLoading(false);
    }
  };

  const handleClear = (e) => {
    // Prevent any form submission or event bubbling
    if (e) {
      e.preventDefault();
      e.stopPropagation();
    }
    setTouchDebug('Clear button clicked at ' + new Date().toLocaleTimeString());
    setPrompt('');
    setResponse('');
    setError('');
  };

  return (
    <>
      <Head>
        <title>LLM Model Selector</title>
        <meta name="description" content="Mobile-responsive LLM selection interface" />
        <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=5, user-scalable=yes" />
        <meta name="apple-mobile-web-app-capable" content="yes" />
        <meta name="mobile-web-app-capable" content="yes" />
        <link rel="icon" href="/favicon.ico" />
      </Head>

      <main className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50 py-8 px-4 sm:px-6 lg:px-8">
        <div className="max-w-3xl mx-auto">
          {/* Header */}
          <div className="text-center mb-8">
            <h1 className="text-3xl sm:text-4xl md:text-5xl font-bold text-gray-900 mb-2">
              LLM Model Selector
            </h1>
            <p className="text-sm sm:text-base text-gray-600">
              Choose your AI model and start chatting
            </p>
          </div>

          {/* Main Card */}
          <div className="bg-white rounded-2xl shadow-xl p-6 sm:p-8 space-y-6">
            {/* Model Selector */}
            <ModelSelector
              value={selectedModel}
              onChange={setSelectedModel}
              disabled={loading}
            />

            {/* Prompt Input */}
            <form onSubmit={handleSubmit} className="space-y-6">
              <PromptInput
                value={prompt}
                onChange={setPrompt}
                disabled={loading}
                placeholder="Ask anything... e.g., 'Explain quantum computing in simple terms'"
              />

              {/* Action Buttons */}
              <div className="flex flex-col sm:flex-row gap-3">
                <button
                  type="submit"
                  disabled={loading || !prompt.trim()}
                  className="flex-1 py-3 px-6 min-h-[48px] text-sm sm:text-base font-semibold text-white 
                           bg-blue-600 rounded-xl shadow-md
                           hover:bg-blue-700 active:bg-blue-800
                           disabled:bg-gray-300 disabled:cursor-not-allowed
                           transition-colors duration-200
                           focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2
                           touch-manipulation select-none cursor-pointer
                           relative z-10"
                  style={{ WebkitTapHighlightColor: 'transparent' }}
                  aria-label="Send prompt"
                >
                  {loading ? 'Sending...' : 'Send'}
                </button>
                <button
                  type="button"
                  onClick={handleClear}
                  disabled={loading}
                  className="py-3 px-6 min-h-[48px] text-sm sm:text-base font-semibold text-gray-700 
                           bg-gray-100 rounded-xl shadow-md
                           hover:bg-gray-200 active:bg-gray-300
                           disabled:bg-gray-50 disabled:cursor-not-allowed
                           transition-colors duration-200
                           focus:outline-none focus:ring-2 focus:ring-gray-400 focus:ring-offset-2
                           touch-manipulation select-none cursor-pointer
                           relative z-10"
                  style={{ WebkitTapHighlightColor: 'transparent' }}
                  aria-label="Clear prompt and response"
                >
                  Clear
                </button>
              </div>
            </form>
          </div>

          {/* Response Panel */}
          {(loading || response || error) && (
            <div className="mt-6">
              <ResponsePanel
                response={response}
                error={error}
                loading={loading}
                modelName={modelNames[selectedModel]}
              />
            </div>
          )}

          {/* Debug info - remove in production */}
          {touchDebug && (
            <div className="mt-4 p-3 bg-yellow-50 border border-yellow-200 rounded-lg text-xs text-yellow-800">
              Debug: {touchDebug}
            </div>
          )}
        </div>
      </main>
    </>
  );
}


