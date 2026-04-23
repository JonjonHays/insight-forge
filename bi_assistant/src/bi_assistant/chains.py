from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ChainContext:
    user_question: str
    route_name: str | None = None
    retrieval_payload: dict[str, Any] = field(default_factory=dict)
    analytics_payload: dict[str, Any] = field(default_factory=dict)


@dataclass
class ChainResult:
    answer: str
    citations: list[dict[str, Any]] = field(default_factory=list)
    trace: list[str] = field(default_factory=list)


class BIChainRunner:
    """
    How to implement this module:
    - Build route-specific chains (analytics, retrieval, hybrid).
    - Add consistent output schema and failure handling.
    - Track intermediate trace for explainability.

    Docs:
    - LangChain chains: https://python.langchain.com/docs/
    """

    def run(self, ctx: ChainContext) -> ChainResult:
        raise NotImplementedError(
            "TODO[chains.run]: Implement route-aware chain orchestration."
        )
