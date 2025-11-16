/**
 * ResponsePanel Component
 * Mobile-responsive panel for displaying AI responses
 */
export default function ResponsePanel({ response, error, loading, modelName }) {
  if (loading) {
    return (
      <div className="w-full p-6 bg-blue-50 border border-blue-200 rounded-xl">
        <div className="flex items-center justify-center gap-3">
          <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-blue-600"></div>
          <p className="text-sm sm:text-base text-blue-700 font-medium">
            Processing your request...
          </p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="w-full p-6 bg-red-50 border border-red-200 rounded-xl">
        <h3 className="text-sm sm:text-base font-semibold text-red-800 mb-2">
          Error
        </h3>
        <p className="text-sm text-red-700 whitespace-pre-wrap break-words">
          {error}
        </p>
      </div>
    );
  }

  if (!response) {
    return null;
  }

  return (
    <div className="w-full">
      <div className="mb-2 flex items-center justify-between">
        <h3 className="text-sm sm:text-base font-semibold text-gray-800">
          Response
        </h3>
        {modelName && (
          <span className="text-xs sm:text-sm text-gray-500 font-medium">
            from {modelName}
          </span>
        )}
      </div>
      <div
        className="w-full p-6 bg-white border border-gray-200 rounded-xl 
                   shadow-sm max-h-[500px] overflow-y-auto"
      >
        <div className="prose prose-sm sm:prose-base max-w-none">
          <p className="text-sm sm:text-base text-gray-800 whitespace-pre-wrap break-words leading-relaxed">
            {response}
          </p>
        </div>
      </div>
    </div>
  );
}
