# UI Prompt — AI Chat Interface (Gemini 3.6 Flash High)

## 1. Project Overview

**Project Name:** Gemini Chat UI
**Model:** Gemini 3.6 Flash (High)
**Frontend:** ReactJS + Vite + TypeScript
**Backend:** FastAPI (Python)
**Target:** Modern AI chat interface — clean, bright, visually stunning

---

## 2. Design Philosophy

Inspired by **Apple Design Language** and **React-bits** component patterns:

### Core Principles
- **Bright & Airy** — Light backgrounds, generous whitespace, no visual clutter
- **Fluid Motion** — Spring-based animations (GSAP/Motion), interruptible, physics-aware
- **Translucent Materials** — Glass/blur surfaces for floating UI elements
- **Direct Manipulation** — Instant feedback, 1:1 tracking for draggable elements
- **Typography** — System fonts, optical sizing, size-specific letter-spacing

### Color Palette (Light Theme)
```css
--bg-primary: #FAFBFC;        /* Main background - near white */
--bg-secondary: #FFFFFF;       /* Cards, panels */
--bg-tertiary: #F3F4F6;       /* Subtle sections */
--accent-primary: #6366F1;     /* Indigo - primary actions */
--accent-secondary: #8B5CF6;   /* Violet - accents */
--accent-gradient: linear-gradient(135deg, #6366F1 0%, #8B5CF6 50%, #EC4899 100%);
--text-primary: #111827;       /* Main text */
--text-secondary: #6B7280;     /* Muted text */
--text-tertiary: #9CA3AF;     /* Placeholders */
--border: #E5E7EB;            /* Subtle borders */
--glass-bg: rgba(255, 255, 255, 0.7);
--glass-border: rgba(255, 255, 255, 0.5);
```

### Typography
```css
--font-sans: system-ui, -apple-system, 'SF Pro Display', sans-serif;
--font-mono: 'SF Mono', 'Fira Code', monospace;

/* Display */
font-size: clamp(2rem, 4vw, 3rem);
line-height: 1.05;
letter-spacing: -0.02em;

/* Body */
font-size: 1rem;
line-height: 1.6;
letter-spacing: 0;
```

### Spacing System
```css
--space-xs: 4px;
--space-sm: 8px;
--space-md: 16px;
--space-lg: 24px;
--space-xl: 32px;
--space-2xl: 48px;
--space-3xl: 64px;
```

---

## 3. Layout Structure

### Main Layout (Desktop)
```
┌─────────────────────────────────────────────────────────────┐
│  [Logo]  Gemini Chat              [Settings] [Theme] [User] │  ← Header (glass)
├─────────────────────────────────────────────────────────────┤
│                                                             │
│                                                             │
│                    Chat Messages Area                       │  ← Scrollable
│                    (centered, max-width: 800px)             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────┐   │
│  │ Type your message...                      [🎤] [📎] │   │  ← Input (glass)
│  └─────────────────────────────────────────────────────┘   │
│  [Gemini 3.6 Flash ●]                      [Send Arrow]    │
└─────────────────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- **Mobile (< 640px):** Full-width, bottom sheet input
- **Tablet (640px - 1024px):** Slightly padded, floating input
- **Desktop (> 1024px):** Centered content, max-width 800px

---

## 4. Component Specifications

### 4.1 ChatMessage Component

**User Message (Right-aligned)**
```css
.message-user {
  background: var(--accent-gradient);
  color: white;
  border-radius: 20px 20px 4px 20px;
  padding: var(--space-md) var(--space-lg);
  max-width: 70%;
  margin-left: auto;
  box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
}
```

**AI Message (Left-aligned)**
```css
.message-ai {
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  border-radius: 20px 20px 20px 4px;
  padding: var(--space-md) var(--space-lg);
  max-width: 70%;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}
```

**Animation (from React-bits FadeContent pattern)**
```tsx
// Entrance animation using GSAP
gsap.from(messageRef, {
  opacity: 0,
  y: 20,
  duration: 0.4,
  ease: "power2.out"
});
```

### 4.2 MessageInput Component

**Container (Glass morphism)**
```css
.input-container {
  background: var(--glass-bg);
  backdrop-filter: blur(20px) saturate(180%);
  -webkit-backdrop-filter: blur(20px) saturate(180%);
  border: 1px solid var(--glass-border);
  border-radius: 24px;
  padding: var(--space-sm);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
}
```

**Textarea**
```css
.input-textarea {
  background: transparent;
  border: none;
  outline: none;
  resize: none;
  font-family: var(--font-sans);
  font-size: 1rem;
  line-height: 1.5;
  padding: var(--space-md);
  min-height: 56px;
  max-height: 200px;
}

.input-textarea::placeholder {
  color: var(--text-tertiary);
}
```

**Send Button**
```css
.send-button {
  background: var(--accent-gradient);
  color: white;
  border: none;
  border-radius: 50%;
  width: 48px;
  height: 48px;
  cursor: pointer;
  transition: transform 0.1s ease-out, box-shadow 0.2s ease;
}

.send-button:active {
  transform: scale(0.95);
}

.send-button:hover {
  box-shadow: 0 4px 16px rgba(99, 102, 241, 0.4);
}
```

### 4.3 TypingIndicator Component

**Dots animation (like Apple typing indicator)**
```tsx
const DotsAnimation = () => (
  <div className="typing-dots">
    <span className="dot" />
    <span className="dot" />
    <span className="dot" />
  </div>
);

.css
.typing-dots {
  display: flex;
  gap: 4px;
  padding: var(--space-md);
}

.typing-dots .dot {
  width: 8px;
  height: 8px;
  background: var(--text-tertiary);
  border-radius: 50%;
  animation: bounce 1.4s infinite ease-in-out;
}

.typing-dots .dot:nth-child(1) { animation-delay: 0s; }
.typing-dots .dot:nth-child(2) { animation-delay: 0.2s; }
.typing-dots .dot:nth-child(3) { animation-delay: 0.4s; }

@keyframes bounce {
  0%, 80%, 100% { transform: translateY(0); }
  40% { transform: translateY(-8px); }
}
```

### 4.4 Header Component

```css
.header {
  background: var(--glass-bg);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid var(--border);
  padding: var(--space-md) var(--space-xl);
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-logo {
  font-size: 1.25rem;
  font-weight: 600;
  background: var(--accent-gradient);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
```

### 4.5 CodeBlock Component (for AI responses)

```css
.code-block {
  background: #1E1E2E;  /* Dark code theme */
  border-radius: 12px;
  overflow: hidden;
  margin: var(--space-md) 0;
}

.code-header {
  background: rgba(255, 255, 255, 0.1);
  padding: var(--space-sm) var(--space-md);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.75rem;
  color: rgba(255, 255, 255, 0.7);
}

.code-content {
  padding: var(--space-md);
  font-family: var(--font-mono);
  font-size: 0.875rem;
  overflow-x: auto;
}
```

---

## 5. Animation Specifications

### 5.1 Spring Configurations (Apple Design)

```tsx
// Standard UI spring - critically damped
const SPRING_DEFAULT = { damping: 25, stiffness: 300 };

// Bouncy spring - for momentum interactions
const SPRING_BOUNCY = { damping: 20, stiffness: 300, bounce: 0.2 };

// Smooth entrance
const ENTER_SPRING = { damping: 25, stiffness: 400, mass: 1 };
```

### 5.2 Animation Timings (GSAP)

```tsx
// Message entrance
gsap.from(messageRef, {
  opacity: 0,
  y: 20,
  duration: 0.4,
  ease: "power2.out"
});

// Button press feedback
gsap.to(buttonRef, {
  scale: 0.97,
  duration: 0.1,
  ease: "power1.out"
});

// Typing indicator dots
gsap.to(".dot", {
  y: -8,
  duration: 0.4,
  ease: "power1.inOut",
  yoyo: true,
  repeat: -1,
  stagger: 0.1
});
```

### 5.3 Micro-interactions

**Hover Effects**
```css
.interactive:hover {
  transform: translateY(-2px);
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.interactive:active {
  transform: scale(0.98);
  transition: transform 0.1s ease-out;
}
```

**Focus States**
```css
.input-textarea:focus {
  box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.3);
  border-radius: 20px;
}
```

---

## 6. Features & Interactions

### 6.1 Send Message Flow
1. User types in textarea (auto-grows up to 200px)
2. Press Enter or click Send button
3. Input clears immediately
4. Typing indicator appears (bouncing dots)
5. AI response streams in (word by word with fade)
6. Message settles with subtle spring animation
7. Scroll to bottom smoothly

### 6.2 Markdown Rendering
Support for:
- Bold, italic, strikethrough
- Code blocks with syntax highlighting
- Inline code
- Links (open in new tab)
- Ordered/unordered lists
- Blockquotes

### 6.3 Keyboard Shortcuts
- `Enter` — Send message
- `Shift + Enter` — New line
- `Ctrl/Cmd + K` — Focus input

### 6.4 Empty State
```tsx
const EmptyState = () => (
  <div className="empty-state">
    <AuroraBackground /> {/* React-bits Aurora component */}
    <h2>Start a conversation</h2>
    <p>Ask Gemini anything — I'm here to help!</p>
  </div>
);
```

### 6.5 Error Handling
- Network error: Show retry button with toast
- Rate limit: Show countdown timer
- Empty input: Disable send button, subtle shake on attempt

---

## 7. Technical Stack (Frontend)

### Dependencies
```json
{
  "react": "^18.2.0",
  "react-dom": "^18.2.0",
  "react-router-dom": "^6.x",
  "framer-motion": "^11.x",
  "gsap": "^3.12.x",
  "@gsap/react": "^2.x",
  "react-markdown": "^9.x",
  "react-syntax-highlighter": "^15.x",
  "lucide-react": "^0.x",
  "clsx": "^2.x",
  "tailwindcss": "^3.4.x",
  "typescript": "^5.x",
  "vite": "^5.x"
}
```

### Project Structure
```
FE/
├── src/
│   ├── components/
│   │   ├── ChatMessage/
│   │   ├── MessageInput/
│   │   ├── TypingIndicator/
│   │   ├── CodeBlock/
│   │   ├── Header/
│   │   ├── EmptyState/
│   │   └── ui/  (shared components)
│   ├── hooks/
│   │   ├── useChat.ts
│   │   └── useAutoScroll.ts
│   ├── styles/
│   │   └── globals.css
│   ├── lib/
│   │   └── api.ts
│   ├── App.tsx
│   └── main.tsx
├── index.html
├── package.json
├── vite.config.ts
├── tailwind.config.js
└── tsconfig.json
```

---

## 8. Backend API (FastAPI)

### Endpoints

**POST /api/chat**
```python
from pydantic import BaseModel
from typing import Optional, List

class Message(BaseModel):
    role: str  # "user" | "assistant"
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]
    model: str = "gemini-3.6-flash-high"

class ChatResponse(BaseModel):
    message: Message
    usage: Optional[dict] = None
```

### FastAPI Server
```python
# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import router

app = FastAPI(title="Gemini Chat API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Project Structure
```
BE/
├── main.py
├── requirements.txt
├── routers/
│   ├── __init__.py
│   └── chat.py
├── models/
│   ├── __init__.py
│   └── schemas.py
├── services/
│   ├── __init__.py
│   └── gemini.py
└── config.py
```

---

## 9. Accessibility Requirements

- Support `prefers-reduced-motion`
- Support `prefers-color-scheme` (light/dark)
- Keyboard navigation for all interactive elements
- ARIA labels for icons and buttons
- Focus visible states
- Screen reader compatible

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## 10. Performance Targets

- First Contentful Paint: < 1s
- Time to Interactive: < 2s
- Lighthouse Score: > 90
- Bundle size: < 200KB gzipped

---

## 11. Visual Reference Components (React-bits)

### Recommended Components to Use
1. **Aurora** (`Backgrounds/Aurora/`) — Hero section background
2. **AnimatedList** (`Components/AnimatedList/`) — Message list entrance
3. **FadeContent** (`Animations/FadeContent/`) — Scroll-triggered reveals
4. **BorderGlow** (`Components/BorderGlow/`) — Accent button effects

### Animation Patterns
```tsx
// Use useGSAP hook for React components
import { useGSAP } from "@gsap/react";

function Message({ content }) {
  const containerRef = useRef(null);

  useGSAP(() => {
    gsap.from(containerRef.current, {
      opacity: 0,
      y: 20,
      duration: 0.4,
      ease: "power2.out"
    });
  }, { scope: containerRef });

  return <div ref={containerRef}>{content}</div>;
}
```

---

## 12. Deliverables Checklist

- [ ] Project setup with Vite + React + TypeScript
- [ ] Tailwind CSS configuration with custom theme
- [ ] Component library (ChatMessage, Input, Header, etc.)
- [ ] GSAP/Motion animations
- [ ] Markdown rendering with syntax highlighting
- [ ] FastAPI backend with Gemini integration
- [ ] CORS configuration
- [ ] Responsive design
- [ ] Accessibility features
- [ ] Empty state with Aurora background
- [ ] Error handling and loading states
