import React, { useRef, useEffect } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { Shield, User, Copy, Check, AlertTriangle, Clock } from 'lucide-react';
import { Message } from '../../lib/api';
import { CodeBlock } from '../CodeBlock/CodeBlock';
import gsap from 'gsap';

interface ChatMessageProps {
  message: Message;
  securityInfo?: {
    blocked?: boolean;
    blocked_at?: string;
    confidence?: number;
  };
}

export const ChatMessage: React.FC<ChatMessageProps> = ({ message, securityInfo }) => {
  const isUser = message.role === 'user';
  const containerRef = useRef<HTMLDivElement>(null);
  const [copied, setCopied] = React.useState(false);

  useEffect(() => {
    if (containerRef.current) {
      gsap.fromTo(
        containerRef.current,
        { opacity: 0, y: 16 },
        { opacity: 1, y: 0, duration: 0.35, ease: 'power2.out' }
      );
    }
  }, []);

  const handleCopyText = () => {
    navigator.clipboard.writeText(message.content);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const isBlocked = securityInfo?.blocked;

  return (
    <div
      ref={containerRef}
      className={`flex gap-3 my-4 ${isUser ? 'justify-end' : 'justify-start'}`}
    >
      {/* AI Avatar */}
      {!isUser && (
        <div className={`w-8 h-8 rounded-full flex items-center justify-center text-white shrink-0 shadow-sm mt-1 ${
          isBlocked ? 'bg-red-500' : 'bg-gradient-to-br from-red-600 to-red-700'
        }`}>
          {isBlocked ? <AlertTriangle className="w-4 h-4" /> : <Shield className="w-4 h-4" />}
        </div>
      )}

      {/* Message Bubble Container */}
      <div className={`group relative max-w-[85%] md:max-w-[75%]`}>
        <div
          className={`p-4 text-sm leading-relaxed shadow-sm ${
            isUser
              ? 'bg-gradient-to-r from-red-600 to-red-700 text-white rounded-[20px] rounded-br-[4px] shadow-lg'
              : isBlocked
              ? 'bg-red-50 border-2 border-red-200 text-red-800 rounded-[20px] rounded-bl-[4px]'
              : 'bg-white border border-gray-200 text-gray-800 rounded-[20px] rounded-bl-[4px]'
          }`}
        >
          {isUser ? (
            <p className="whitespace-pre-wrap font-medium">{message.content}</p>
          ) : (
            <div className="prose prose-sm max-w-none">
              <ReactMarkdown
                remarkPlugins={[remarkGfm]}
                components={{
                  code({ node, inline, className, children, ...props }: any) {
                    const match = /language-(\w+)/.exec(className || '');
                    return !inline && match ? (
                      <CodeBlock
                        language={match[1]}
                        code={String(children).replace(/\n$/, '')}
                      />
                    ) : (
                      <code
                        className="bg-gray-100 text-red-600 px-1.5 py-0.5 rounded font-mono text-xs"
                        {...props}
                      >
                        {children}
                      </code>
                    );
                  },
                }}
              >
                {message.content}
              </ReactMarkdown>
            </div>
          )}
        </div>

        {/* Security Badge for AI responses */}
        {!isUser && securityInfo && (
          <div className={`flex items-center gap-2 mt-1.5 text-[11px] px-1 ${
            isBlocked ? 'text-red-600' : 'text-emerald-600'
          }`}>
            {isBlocked ? (
              <>
                <AlertTriangle className="w-3 h-3" />
                <span>Blocked by {securityInfo.blocked_at || 'security'}</span>
              </>
            ) : (
              <>
                <Shield className="w-3 h-3" />
                <span>Passed Guardrails</span>
                {securityInfo.confidence && (
                  <span className="text-gray-400">
                    • Confidence: {(securityInfo.confidence * 100).toFixed(0)}%
                  </span>
                )}
              </>
            )}
          </div>
        )}

        {/* Message Meta & Action Bar */}
        <div
          className={`flex items-center gap-2 mt-1 text-[11px] text-gray-400 px-1 ${
            isUser ? 'justify-end' : 'justify-start'
          }`}
        >
          <span>{message.timestamp || 'Just now'}</span>
          {!isUser && (
            <button
              onClick={handleCopyText}
              className="opacity-0 group-hover:opacity-100 transition-opacity hover:text-gray-500 flex items-center gap-1"
              title="Copy message"
            >
              {copied ? (
                <Check className="w-3 h-3 text-emerald-500" />
              ) : (
                <Copy className="w-3 h-3" />
              )}
            </button>
          )}
        </div>
      </div>

      {/* User Avatar */}
      {isUser && (
        <div className="w-8 h-8 rounded-full bg-gray-100 text-gray-600 flex items-center justify-center shrink-0 shadow-sm mt-1">
          <User className="w-4 h-4" />
        </div>
      )}
    </div>
  );
};
