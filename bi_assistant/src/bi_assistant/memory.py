from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class MemoryTurn:
    user_message: str
    assistant_message: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class MemoryState:
    session_id: str
    turns: list[MemoryTurn] = field(default_factory=list)
    active_filters: dict[str, Any] = field(default_factory=dict)


class ConversationMemory:
    """
    How to implement this module:
    - Persist session turns.
    - Store and merge active filters from prior turns.
    - Convert memory into compact context for prompts/chains.

    Docs:
    - Conversation memory concepts: https://python.langchain.com/docs/
    """

    def append_turn(self, state: MemoryState, turn: MemoryTurn) -> MemoryState:
        raise NotImplementedError(
            "TODO[memory.append_turn]: Implement immutable or safe mutable turn append."
        )

    def update_filters(self, state: MemoryState, updates: dict[str, Any]) -> MemoryState:
        raise NotImplementedError(
            "TODO[memory.update_filters]: Implement filter merge policy for follow-up queries."
        )

    def to_prompt_context(self, state: MemoryState) -> str:
        raise NotImplementedError(
            "TODO[memory.to_prompt_context]: Implement concise memory summarization for prompts."
        )
