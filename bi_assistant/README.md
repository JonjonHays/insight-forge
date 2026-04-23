# InsightForge (Learning Scaffold)

This repository is a **TODO-first scaffold** for the capstone project:
**Enabling AI-Powered Business Intelligence for Organizations**.

Core BI logic is intentionally not implemented. Each core module contains:
- clear interfaces
- step-by-step TODO checklists
- educational links to official documentation

## Scaffold Goals

- Keep architecture modular and easy to reason about.
- Let you implement the business logic yourself.
- Provide a safe shell for iterative coding, review, and learning.

## High-Level Vision

`InsightForge` is designed as a **BI copilot** with two complementary capabilities:

1. Deterministic business analysis over structured data (`sales_data.csv`).
2. Retrieval-augmented narrative/context from optional BI documents (PDFs).

The point is not to let an LLM “guess” metrics. Instead, the system should:
- compute metrics with code,
- retrieve context with RAG when relevant,
- and only then generate a grounded response with citations and traceability.

## Architecture Guide

For a one-page system view, see:
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

## Roadmap and Prompt Coverage

For requirement-by-requirement mapping to Part 1 and Part 2:
- [docs/ROADMAP.md](docs/ROADMAP.md)

## Methodology (What Is Actually Going On)

We are using a **hybrid analytical methodology**:

1. **Analytics-first computation**
- Core KPIs, trends, comparisons, segmentation, and statistics are computed in Python (`pandas`/`numpy`).
- This is the source of truth for numeric business analysis.

2. **RAG for context augmentation**
- RAG is used to retrieve relevant conceptual context from configurable documents (for example BI frameworks or case-study papers).
- RAG should not replace KPI computation; it enriches recommendations/explanations.

3. **Route-aware orchestration**
- A router decides whether a query is:
  - analytics-only,
  - retrieval-only,
  - or hybrid (both).
- Chains then combine outputs in a controlled flow.

## Is This an “Agent with Tools”?

Short answer: **yes, but constrained**.

- It is a tool-using assistant architecture (router + analytics module + retriever + summarizer + memory).
- It is **not** intended to be a fully autonomous, open-ended agent.
- Design goal is reliability and interpretability over autonomy:
  - deterministic tools for numbers,
  - retrieval for context,
  - explicit citations and execution trace.

## End-to-End Query Flow

1. User asks a BI question in Streamlit.
2. `router.py` classifies intent (`analytics`, `retrieval`, `hybrid`).
3. `analytics.py` computes required metrics if needed.
4. `retriever.py` fetches relevant passages if needed.
5. `chains.py` assembles final response using prompts from `prompts.py`.
6. `memory.py` stores turn context for follow-up questions.
7. `visualization.py` prepares chart payloads for dashboard views.
8. `evals/run_evals.py` later scores quality and logs outcomes.

## Module Responsibilities at a Glance

- `data_loader.py`: canonical data loading, parsing, schema checks.
- `analytics.py`: KPI and statistical computations.
- `retriever.py`: document ingestion, indexing, similarity retrieval, citations.
- `router.py`: intent routing policy.
- `prompts.py` + `chains.py`: response assembly and grounding constraints.
- `memory.py`: conversational context persistence.
- `summarizer.py`: deterministic and optional LLM-backed summarization interface.
- `visualization.py`: chart specs/payloads for Streamlit.

## Project Layout

```text
bi_assistant/
├── README.md
├── requirements.txt
├── .env
├── .gitignore
├── app.py
├── config.py
├── data/
│   ├── raw/
│   │   └── sales_data.csv
│   └── processed/
│       └── .gitkeep
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_prompt_playground.ipynb
│   └── 03_eval_analysis.ipynb
├── src/
│   └── bi_assistant/
│       ├── __init__.py
│       ├── analytics.py
│       ├── chains.py
│       ├── data_loader.py
│       ├── memory.py
│       ├── prompts.py
│       ├── retriever.py
│       ├── router.py
│       ├── summarizer.py
│       ├── utils.py
│       └── visualization.py
├── evals/
│   ├── bi_eval_set.jsonl
│   └── run_evals.py
├── outputs/
│   ├── charts/
│   ├── logs/
│   └── examples/
└── tests/
    ├── conftest.py
    ├── test_analytics.py
    └── test_router.py
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure local environment:

```bash
cp .env.example .env
```

4. Run tests (expected to pass with TODO stubs):

```bash
pytest -q
```

5. Run the Streamlit scaffold:

```bash
streamlit run app.py
```

## Implementation Order (Suggested)

1. `src/bi_assistant/data_loader.py`
2. `src/bi_assistant/analytics.py`
3. `src/bi_assistant/visualization.py`
4. `src/bi_assistant/retriever.py`
5. `src/bi_assistant/router.py`
6. `src/bi_assistant/prompts.py`
7. `src/bi_assistant/chains.py`
8. `src/bi_assistant/memory.py`
9. `src/bi_assistant/summarizer.py`
10. `evals/run_evals.py`

## Documentation Links

- Pandas: https://pandas.pydata.org/docs/
- NumPy: https://numpy.org/doc/
- Python `statistics`: https://docs.python.org/3/library/statistics.html
- LangChain: https://python.langchain.com/docs/
- FAISS: https://github.com/facebookresearch/faiss/wiki
- Streamlit: https://docs.streamlit.io/
- Plotly Express: https://plotly.com/python/plotly-express/
- Pytest: https://docs.pytest.org/

## Notes

- `data/processed/` is for generated artifacts only.
- `outputs/` is for generated charts, logs, and demo outputs.
- Keep core logic in `src/bi_assistant/` (not in notebooks).
