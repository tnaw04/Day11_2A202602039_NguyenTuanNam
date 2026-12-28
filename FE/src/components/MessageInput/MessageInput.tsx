import React, { useState, useRef, useEffect } from 'react';
import { Send, Mic, Paperclip, Shield, AlertCircle } from 'lucide-react';

interface MessageInputProps {
  onSendMessage: (text: string) => void;
  disabled?: boolean;
}

export const MessageInput: React.FC<MessageInputProps> = ({ onSendMessage, disabled }) => {
  const [text, setText] = useState('');
  const [isRecording, setIsRecording] = useState(false);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  // Auto-grow textarea up to 200px
  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = `${Math.min(textareaRef.current.scrollHeight, 200)}px`;
    }
  }, [text]);

  const handleSubmit = (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (!text.trim() || disabled) return;

    onSendMessage(text.trim());
    setText('');
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit();
    }
  };

  const toggleMic = () => {
    setIsRecording(!isRecording);
  };

  return (
    <div className="sticky bottom-0 z-40 p-4 bg-gradient-to-t from-white via-white/95 to-transparent">
      <form
        onSubmit={handleSubmit}
        className="max-w-3xl mx-auto bg-white rounded-3xl p-2 shadow-lg border border-gray-200 focus-within:border-red-400 focus-within:shadow-red-100 transition-all duration-200"
      >
        <div className="flex items-end gap-2 px-2 pt-1 pb-1">
          {/* Text Area Input */}
          <textarea
            ref={textareaRef}
            value={text}
            onChange={(e) => setText(e.target.value)}
            onKeyDown={handleKeyDown}
            disabled={disabled}
            placeholder="Hỏi về tài khoản, giao dịch, bảo mật..."
            rows={1}
            className="w-full bg-transparent border-none outline-none resize-none text-sm md:text-base text-gray-800 placeholder:text-gray-400 px-2 py-2 max-h-[200px] min-h-[44px]"
          />

          {/* Action Icons & Send Button */}
          <div className="flex items-center gap-1.5 shrink-0 pb-1">
            <button
              type="button"
              onClick={toggleMic}
              className={`p-2.5 rounded-full transition-colors ${
                isRecording
                  ? 'bg-red-100 text-red-600 animate-pulse'
                  : 'text-gray-400 hover:bg-gray-100 hover:text-gray-600'
              }`}
              title="Voice Input"
            >
              <Mic className="w-5 h-5" />
            </button>

            <button
              type="submit"
              disabled={!text.trim() || disabled}
              className={`w-11 h-11 rounded-full flex items-center justify-center text-white transition-all duration-200 shadow-md ${
                text.trim() && !disabled
                  ? 'bg-gradient-to-r from-red-600 to-red-700 hover:shadow-lg hover:scale-105 active:scale-95 cursor-pointer'
                  : 'bg-gray-300 cursor-not-allowed opacity-60'
              }`}
              title="Send Message"
            >
              <Send className="w-5 h-5 ml-0.5" />
            </button>
          </div>
        </div>

        {/* Footer Subtext */}
        <div className="flex items-center justify-between px-4 pb-1.5 pt-1 text-[11px] text-gray-400 border-t border-gray-100 mt-1">
          <div className="flex items-center gap-1">
            <Shield className="w-3 h-3 text-emerald-500" />
            <span className="text-emerald-600 font-medium">VinBank Security Active</span>
          </div>
          <span>Enter để gửi • Shift + Enter để xuống dòng</span>
        </div>
      </form>
    </div>
  );
};
