from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SummarizerConfig:
    openai_api_key: str | None = None
    openai_model: str = "gpt-4.1-mini"


class DeterministicSummarizer:
    """
    How to implement this module:
    - Add deterministic, testable summary generation from analytics payloads.
    - Keep outputs stable for regression tests.
    """

    def summarize(self, payload: dict) -> str:
        raise NotImplementedError(
            "TODO[summarizer.DeterministicSummarizer.summarize]: Implement rule-based summary logic."
        )


class OpenAISummarizer:
    """
    How to implement this module:
    - Add optional API-backed narrative enhancement.
    - Keep citation and provenance constraints in system prompt.

    Docs:
    - OpenAI API reference: https://platform.openai.com/docs/
    """

    def __init__(self, config: SummarizerConfig) -> None:
        self.config = config

    def summarize(self, payload: dict) -> str:
        raise NotImplementedError(
            "TODO[summarizer.OpenAISummarizer.summarize]: Implement API call path with safe fallbacks."
        )


def build_summarizer(config: SummarizerConfig):
    """
    Wiring helper only.
    """

    if config.openai_api_key:
        return OpenAISummarizer(config)
    return DeterministicSummarizer()
