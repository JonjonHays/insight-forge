from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class RouteType(str, Enum):
    ANALYTICS = "analytics"
    RETRIEVAL = "retrieval"
    HYBRID = "hybrid"


@dataclass(frozen=True)
class RouteDecision:
    route: RouteType
    reason: str


class QueryRouter:
    """
    How to implement this module:
    - Classify intent into analytics, retrieval, or hybrid.
    - Use deterministic rules first, then optionally an LLM classifier.
    - Include a fallback path for ambiguous queries.

    Decision matrix TODO:
    - analytics: numeric trend/comparison/segmentation/statistics asks
    - retrieval: asks tied to external BI docs or conceptual frameworks
    - hybrid: asks needing both computed metrics and contextual references

    Docs:
    - Prompt design: https://python.langchain.com/docs/
    """

    def route(self, question: str) -> RouteDecision:
        raise NotImplementedError(
            "TODO[router.route]: Implement intent routing rules and fallback behavior."
        )
