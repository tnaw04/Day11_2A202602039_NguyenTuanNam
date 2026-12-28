import React from 'react';
import { Shield, Settings, Sun, User, ShieldCheck, Lock } from 'lucide-react';

interface HeaderProps {
  onClearHistory?: () => void;
}

export const Header: React.FC<HeaderProps> = ({ onClearHistory }) => {
  return (
    <header className="glass-panel sticky top-0 z-50 px-6 py-3.5 flex items-center justify-between shadow-sm">
      {/* Left Logo - VinBank */}
      <div className="flex items-center gap-3">
        <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-red-600 to-red-700 flex items-center justify-center text-white shadow-lg">
          <Shield className="w-5 h-5" />
        </div>
        <div>
          <div className="flex items-center gap-2">
            <h1 className="text-lg font-bold text-gray-900">
              VinBank
            </h1>
            <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full bg-red-100 text-red-700 border border-red-200">
              AI Assistant
            </span>
          </div>
          <p className="text-xs text-gray-500 flex items-center gap-1">
            <ShieldCheck className="w-3.5 h-3.5 text-emerald-500" />
            <span className="text-emerald-600 font-medium">Security Active</span>
            <span className="text-gray-400">• GPT-4o-mini</span>
          </p>
        </div>
      </div>

      {/* Right Controls */}
      <div className="flex items-center gap-2">
        <div className="hidden md:flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs font-medium">
          <Lock className="w-3 h-3" />
          <span>Protected</span>
        </div>

        <button
          className="p-2 rounded-xl text-gray-400 hover:bg-gray-100 hover:text-gray-600 transition-colors"
          title="Theme Toggle"
        >
          <Sun className="w-5 h-5" />
        </button>

        <button
          className="p-2 rounded-xl text-gray-400 hover:bg-gray-100 hover:text-gray-600 transition-colors"
          title="Settings"
        >
          <Settings className="w-5 h-5" />
        </button>

        <div className="h-5 w-px bg-gray-200 mx-1" />

        <div className="w-8 h-8 rounded-full bg-gradient-to-r from-red-600 to-red-700 p-0.5 cursor-pointer">
          <div className="w-full h-full rounded-full bg-white flex items-center justify-center text-red-600 font-semibold text-xs">
            <User className="w-4 h-4" />
          </div>
        </div>
      </div>
    </header>
  );
};
