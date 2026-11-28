# Copyright 2026 Protorikis
# SPDX-License-Identifier: Apache-2.0

from rikis.runtimes.base import Runtime, LLMResult


class LMStudioRuntime(Runtime):
    def run_prompt(self, prompt: str, model: str, *, temperature: float | None = None, thinking: bool = True, preserve_thinking: bool | None = None, reasoning_effort: str | None = None, max_tokens: int | None = None, seed: int | None = None, history: list | None = None) -> LLMResult:
        extra_messages = [{"role": "assistant", "content": "<think>\n</think>"}] if not thinking else None
        return self._openai_stream(prompt, model, temperature=temperature, thinking=thinking, preserve_thinking=preserve_thinking, reasoning_effort=reasoning_effort, max_tokens=max_tokens, seed=seed, history=history, extra_messages=extra_messages)
