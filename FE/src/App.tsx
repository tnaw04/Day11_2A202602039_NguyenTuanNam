import React, { useState } from 'react';
import { Header } from './components/Header/Header';
import { ChatMessage } from './components/ChatMessage/ChatMessage';
import { MessageInput } from './components/MessageInput/MessageInput';
import { TypingIndicator } from './components/TypingIndicator/TypingIndicator';
import { EmptyState } from './components/EmptyState/EmptyState';
import { Message, sendChatMessage, ChatResponse } from './lib/api';
import { useAutoScroll } from './hooks/useAutoScroll';

interface MessageWithSecurity extends Message {
  security?: {
    blocked?: boolean;
    blocked_at?: string;
    confidence?: number;
  };
}

export const App: React.FC = () => {
  const [messages, setMessages] = useState<MessageWithSecurity[]>([]);
  const [isTyping, setIsTyping] = useState(false);
  const scrollRef = useAutoScroll<HTMLDivElement>([messages, isTyping]);

  const handleSendMessage = async (text: string) => {
    const userMsg: MessageWithSecurity = {
      id: `msg_${Date.now()}`,
      role: 'user',
      content: text,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };

    const updatedMessages = [...messages, userMsg];
    setMessages(updatedMessages);
    setIsTyping(true);

    try {
      const result = await sendChatMessage(updatedMessages);
      const responseMsg: MessageWithSecurity = {
        ...result.message,
        security: result.security,
      };
      setMessages((prev) => [...prev, responseMsg]);
    } catch (err) {
      console.error('Error handling chat message:', err);
    } finally {
      setIsTyping(false);
    }
  };

  const handleClearChat = () => {
    setMessages([]);
  };

  return (
    <div className="flex flex-col min-h-screen bg-gray-50">
      {/* Header */}
      <Header onClearHistory={handleClearChat} />

      {/* Main Chat Area */}
      <main ref={scrollRef} className="flex-1 overflow-y-auto px-4 md:px-8 py-6">
        <div className="max-w-3xl mx-auto">
          {messages.length === 0 ? (
            <EmptyState onSelectPrompt={handleSendMessage} />
          ) : (
            <div className="space-y-2">
              {messages.map((msg) => (
                <ChatMessage key={msg.id} message={msg} securityInfo={msg.security} />
              ))}
              {isTyping && <TypingIndicator />}
            </div>
          )}
        </div>
      </main>

      {/* Message Input Footer */}
      <MessageInput onSendMessage={handleSendMessage} disabled={isTyping} />
    </div>
  );
};

export default App;
