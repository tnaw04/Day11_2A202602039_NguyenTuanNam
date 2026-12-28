import React from 'react';
import { Sparkles } from 'lucide-react';

export const TypingIndicator: React.FC = () => {
  return (
    <div className="flex gap-3 my-4 justify-start items-center animate-fade-in">
      <div className="w-8 h-8 rounded-full bg-accent-gradient flex items-center justify-center text-white shrink-0 shadow-sm">
        <Sparkles className="w-4 h-4" />
      </div>

      <div className="bg-white border border-border-subtle rounded-[20px] rounded-bl-[4px] px-4 py-3 shadow-sm flex items-center gap-1.5">
        <div className="typing-dot w-2 h-2 rounded-full bg-indigo-500" />
        <div className="typing-dot w-2 h-2 rounded-full bg-purple-500" />
        <div className="typing-dot w-2 h-2 rounded-full bg-pink-500" />
        <span className="text-xs text-text-tertiary ml-2 font-medium">GPT-4o-mini is thinking...</span>
      </div>
    </div>
  );
};
