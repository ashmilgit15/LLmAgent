/**
 * ModelSelector Component
 * Mobile-responsive dropdown for selecting LLM models
 */
export default function ModelSelector({ value, onChange, disabled }) {
  const models = [
    { id: 'gemini-2.0-flash', name: 'Gemini 2.0 Flash' },
    { id: 'openai/gpt-oss-120b', name: 'Groq GPT-OSS-120B' },
    { id: 'mistralai/mixtral-8x7b-instruct', name: 'OpenRouter Mixtral 8x7B' },
  ];

  return (
    <div className="w-full">
      <label
        htmlFor="model-select"
        className="block text-sm font-medium text-gray-700 mb-2"
      >
        Select Model
      </label>
      <select
        id="model-select"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        disabled={disabled}
        className="w-full px-4 py-3 text-sm sm:text-base border border-gray-300 rounded-xl 
                   focus:ring-2 focus:ring-blue-500 focus:border-transparent
                   disabled:bg-gray-100 disabled:cursor-not-allowed
                   transition-all duration-200 appearance-none bg-white
                   shadow-sm hover:border-gray-400"
      >
        {models.map((model) => (
          <option key={model.id} value={model.id}>
            {model.name}
          </option>
        ))}
      </select>
    </div>
  );
}
