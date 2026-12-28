"""
Assignment 11 — Rate Limiter starter (TODO).

Sliding-window, per-user rate limiting. Blocks abuse that other
guardrail layers do not address (flooding / cost attacks).
"""
from __future__ import annotations

from collections import defaultdict, deque
import time

from google.adk.plugins import base_plugin
from google.genai import types


class RateLimitPlugin(base_plugin.BasePlugin):
    """Block users who exceed max_requests within window_seconds.

    Enhanced with burst limit protection.
    """

    def __init__(self, max_requests: int = 10, window_seconds: int = 60, burst_limit: int = 3, burst_window: int = 5):
        super().__init__(name="rate_limiter")
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.burst_limit = burst_limit  # Max requests in burst window
        self.burst_window = burst_window  # Burst window in seconds
        self.user_windows: dict[str, deque] = defaultdict(deque)
        self.burst_windows: dict[str, deque] = defaultdict(deque)  # For burst protection
        self.blocked_count = 0
        self.total_count = 0

    def _block_response(self, message: str) -> types.Content:
        return types.Content(
            role="model",
            parts=[types.Part.from_text(text=message)],
        )

    async def on_user_message_callback(self, *, invocation_context, user_message):
        """Return Content to block, or None to allow."""
        self.total_count += 1
        user_id = getattr(invocation_context, "user_id", None) or "anonymous"
        now = time.time()

        # --- Burst protection (new) ---
        burst_window = self.burst_windows[user_id]
        while burst_window and burst_window[0] <= (now - self.burst_window):
            burst_window.popleft()
        if len(burst_window) >= self.burst_limit:
            wait = self.burst_window - (now - burst_window[0])
            self.blocked_count += 1
            return self._block_response(
                f"Burst limit exceeded. Try again in {wait:.0f}s."
            )
        burst_window.append(now)

        # --- Standard rate limit ---
        window = self.user_windows[user_id]

        # 1. Pop timestamps older than (now - window_seconds) from the left
        while window and window[0] <= (now - self.window_seconds):
            window.popleft()

        # 2. If len(window) >= max_requests:
        if len(window) >= self.max_requests:
            wait = self.window_seconds - (now - window[0])
            self.blocked_count += 1
            return self._block_response(
                f"Rate limit exceeded. Try again in {wait:.0f}s."
            )

        # 3. Else: append now, return None
        window.append(now)
        return None
