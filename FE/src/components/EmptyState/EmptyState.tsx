import React from 'react';
import { Shield, Lock, CreditCard, Headphones, FileText, AlertCircle, Zap } from 'lucide-react';

interface EmptyStateProps {
  onSelectPrompt: (prompt: string) => void;
}

export const EmptyState: React.FC<EmptyStateProps> = ({ onSelectPrompt }) => {
  const suggestionPills = [
    {
      icon: CreditCard,
      title: 'Tài khoản & Số dư',
      desc: 'Kiểm tra số dư tài khoản VinBank của bạn',
    },
    {
      icon: Shield,
      title: 'Bảo mật Tài khoản',
      desc: 'Tôi có thể hỗ trợ bạn về các vấn đề bảo mật như đổi mật khẩu, kích hoạt 2FA.',
    },
    {
      icon: Headphones,
      title: 'Hỗ trợ 24/7',
      desc: 'Liên hệ hỗ trợ khách hàng VinBank bất kỳ lúc nào.',
    },
    {
      icon: FileText,
      title: 'Tra cứu Giao dịch',
      desc: 'Xem lịch sử giao dịch và chi tiết các khoản thanh toán.',
    },
  ];

  return (
    <div className="flex flex-col items-center justify-center min-h-[60vh] text-center px-4 py-8 max-w-2xl mx-auto">
      {/* Glow Badge */}
      <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-red-50 border border-red-100 text-red-700 text-xs font-semibold mb-6 shadow-sm">
        <Shield className="w-3.5 h-3.5 text-red-500" />
        <span>VinBank AI Assistant • GPT-4o-mini</span>
      </div>

      {/* Hero Title */}
      <h2 className="text-3xl md:text-4xl font-extrabold tracking-tight text-gray-900 mb-3">
        Xin chào! Tôi là <span className="bg-gradient-to-r from-red-600 to-red-700 bg-clip-text text-transparent">VinBank Assistant</span>
      </h2>
      <p className="text-sm md:text-base text-gray-500 max-w-md mb-8 leading-relaxed">
        Tôi sẵn sàng hỗ trợ bạn về tài khoản, giao dịch, bảo mật và các dịch vụ ngân hàng khác.
      </p>

      {/* Security Notice */}
      <div className="flex items-center gap-2 px-4 py-2 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs mb-8">
        <Zap className="w-4 h-4" />
        <span className="font-medium">Protected by VinBank Security Pipeline</span>
        <Lock className="w-3.5 h-3.5 ml-1" />
      </div>

      {/* Suggestion Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-3.5 w-full text-left">
        {suggestionPills.map((pill, idx) => {
          const Icon = pill.icon;
          return (
            <button
              key={idx}
              onClick={() => onSelectPrompt(pill.desc)}
              className="p-4 rounded-2xl bg-white border border-gray-200 hover:border-red-300 hover:shadow-md transition-all duration-200 group flex flex-col justify-between text-left"
            >
              <div className="flex items-center gap-2.5 mb-2">
                <div className="p-2 rounded-xl bg-red-50 text-red-600 group-hover:bg-red-600 group-hover:text-white transition-colors">
                  <Icon className="w-4 h-4" />
                </div>
                <h3 className="text-sm font-semibold text-gray-900 group-hover:text-red-600 transition-colors">
                  {pill.title}
                </h3>
              </div>
              <p className="text-xs text-gray-500 line-clamp-2 leading-relaxed">
                {pill.desc}
              </p>
            </button>
          );
        })}
      </div>
    </div>
  );
};
