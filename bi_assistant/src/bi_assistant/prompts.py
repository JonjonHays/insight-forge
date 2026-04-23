from __future__ import annotations


ANALYTICS_PROMPT_TEMPLATE = """\
You are a BI analyst assistant.
TODO:
1) Ground claims in computed metrics only.
2) Explain assumptions and filters.
3) Return concise actionable recommendations.
"""


RETRIEVAL_PROMPT_TEMPLATE = """\
You are a BI research assistant.
TODO:
1) Use retrieved passages only.
2) Cite sources explicitly.
3) Distinguish facts from inferences.
"""


HYBRID_PROMPT_TEMPLATE = """\
You are a BI copilot combining internal metrics and external context.
TODO:
1) Merge analytics outputs with retrieved evidence.
2) Keep citations and metric provenance explicit.
3) Flag confidence and uncertainty.
"""


def get_prompt_template(route_name: str) -> str:
    """
    How to implement this module:
    - Add prompt versioning.
    - Add route-specific constraints and output schema requirements.
    - Add test fixtures for prompt regressions.

    Docs:
    - Prompt templates: https://python.langchain.com/docs/
    """

    raise NotImplementedError(
        "TODO[prompts.get_prompt_template]: Implement route-aware prompt selection."
    )
