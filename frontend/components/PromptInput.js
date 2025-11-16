/**
 * PromptInput Component
 * Auto-expanding, mobile-responsive textarea for user prompts
 */
import { useRef, useEffect } from 'react';

export default function PromptInput({ value, onChange, disabled, placeholder }) {
  const textareaRef = useRef(null);

  // Auto-expand textarea based on content
  useEffect(() => {
    const textarea = textareaRef.current;
    if (textarea) {
      textarea.style.height = 'auto';
      textarea.style.height = `${textarea.scrollHeight}px`;
    }
  }, [value]);

  return (
    <div className="w-full">
      <label
        htmlFor="prompt-input"
        className="block text-sm font-medium text-gray-700 mb-2"
      >
        Your Prompt
      </label>
      <textarea
        ref={textareaRef}
        id="prompt-input"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        disabled={disabled}
        placeholder={placeholder || 'Ask anything...'}
        rows={4}
        className="w-full px-4 py-3 text-sm sm:text-base border border-gray-300 rounded-xl
                   focus:ring-2 focus:ring-blue-500 focus:border-transparent
                   disabled:bg-gray-100 disabled:cursor-not-allowed
                   transition-all duration-200 resize-none
                   shadow-sm hover:border-gray-400 min-h-[100px] max-h-[400px]"
      />
    </div>
  );
}
