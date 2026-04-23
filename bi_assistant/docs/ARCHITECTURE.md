# InsightForge Architecture (Learning Scaffold)

This document explains how the BI assistant is intended to work once you implement the TODOs.

## 1) System Intent

InsightForge is a **hybrid BI assistant**:
- Deterministic analytics for metrics and comparisons.
- Retrieval-Augmented Generation (RAG) for contextual references from documents.
- Route-aware orchestration to combine both when needed.

Design principle:
- **Never let the LLM invent business metrics.**
- Compute numbers with code, then optionally use LLMs for synthesis and communication.

## 2) High-Level Components

- `app.py`: Streamlit UI shell and user interaction entrypoint.
- `data_loader.py`: canonical dataset loading and schema/type validation.
- `analytics.py`: KPI/statistical computation engine (source of truth for numbers).
- `retriever.py`: document ingestion, embedding/indexing, and retrieval with citations.
- `router.py`: decides whether a query is `analytics`, `retrieval`, or `hybrid`.
- `prompts.py`: route-specific prompt templates and grounding rules.
- `chains.py`: orchestration logic that combines analytics/retrieval outputs.
- `memory.py`: session context and follow-up filter carryover.
- `summarizer.py`: deterministic and optional OpenAI summary interface.
- `visualization.py`: chart-spec construction for UI rendering.
- `evals/run_evals.py`: quality/groundedness/latency evaluation runner.

## 3) End-to-End Request Flow

```text
User -> Streamlit UI (app.py)
  -> Router (router.py): classify intent
     -> analytics route:
        -> Data Loader (data_loader.py)
        -> Analytics Engine (analytics.py)
        -> Visualization Builder (visualization.py)
        -> Prompt/Chain synthesis (prompts.py + chains.py)

     -> retrieval route:
        -> Retriever (retriever.py)
        -> Prompt/Chain synthesis (prompts.py + chains.py)

     -> hybrid route:
        -> Analytics Engine + Retriever in same request
        -> Chain merge/synthesis (chains.py)

  -> Memory update (memory.py)
  -> Response + citations + chart payloads back to UI
  -> Optional eval logging (evals/run_evals.py -> outputs/logs/)
```

## 4) Methodology by Query Type

- Analytics-only query:
  - Example: "Show monthly sales trends by region."
  - Path: router -> analytics -> response with computed tables/charts.

- Retrieval-only query:
  - Example: "What BI framework from the docs could help with dashboard governance?"
  - Path: router -> retriever -> response with document citations.

- Hybrid query:
  - Example: "Our West region sales dropped; explain likely drivers using our metrics and BI best practices."
  - Path: router -> analytics + retriever -> merged response.

## 5) Data and Artifact Boundaries

- Raw input:
  - `data/raw/sales_data.csv`
- Generated/derived artifacts:
  - `data/processed/sales_summary.json` (generated, not hand-authored)
  - `outputs/charts/*`
  - `outputs/logs/*`
  - `outputs/examples/*`

Notebook boundary:
- Notebooks are for exploration and learning checkpoints.
- Core business logic must live in `src/bi_assistant/`.

## 6) Reliability and Explainability Rules

- Numeric claims must map to analytics outputs, not pure LLM text.
- Retrieval-backed statements must include source citations.
- Hybrid answers must label what came from:
  - computed analytics
  - retrieved context
  - model synthesis/inference

## 7) Suggested Build Sequence

1. Implement `data_loader.py` and `analytics.py`.
2. Implement `visualization.py` to render computed outputs.
3. Implement `retriever.py` (document ingestion + search + citations).
4. Implement `router.py` and `prompts.py`.
5. Implement `chains.py` merge logic.
6. Implement `memory.py` for multi-turn follow-ups.
7. Implement `evals/run_evals.py`.

## 8) Core References

- Pandas: https://pandas.pydata.org/docs/
- NumPy: https://numpy.org/doc/
- Python statistics: https://docs.python.org/3/library/statistics.html
- LangChain: https://python.langchain.com/docs/
- FAISS: https://github.com/facebookresearch/faiss/wiki
- Streamlit: https://docs.streamlit.io/
- Plotly Express: https://plotly.com/python/plotly-express/
- Pytest: https://docs.pytest.org/
