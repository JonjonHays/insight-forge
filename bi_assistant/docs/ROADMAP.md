# InsightForge Roadmap and Assignment Traceability

This roadmap is a requirement-by-requirement mapping from the capstone prompt to implementation work in this repository.

## Assignment Scope (Copied from Prompt)

### Part 1: AI-Powered Business Intelligence Assistant
1. Data preparation
- Focus on analyzing and extracting insights from pre-prepared data, rather than on data cleaning.

2. Knowledge base creation
- Load and explore the dataset.
- Organize the data into a structured format suitable for retrieval and analysis.

3. LLM application development
- Advanced data summary:
  - Sales performance by time period
  - Product and regional analysis
  - Customer segmentation by demographics
  - Statistical measures (e.g., median, standard deviation)
- Integration with RAG system:
  - Utilize pandas for data processing
  - Develop a custom retriever to extract relevant statistics
  - Implement prompt engineering to guide the LLM in generating accurate responses

4. Chain prompts
- Design prompts to ensure the LLM produces coherent and contextually relevant responses.

5. RAG system setup
- Implement the RAG system to enhance the LLM’s ability to generate detailed and accurate responses based on retrieved data.

6. Memory integration
- Integrate memory systems so the model retains and uses previous interaction context.

### Part 2: LLMOps (Model Evaluation, Monitoring, and Streamlit UI)
7. External tool integration
- Model evaluation: Apply QAEvalChain to assess model performance and accuracy.
- Data visualization:
  - Sales trends over time
  - Product performance comparisons
  - Regional analysis
  - Customer demographics and segmentation
- Streamlit UI:
  - Build an interface to interact with the assistant and access insights/visualizations.

## How We Meet Each Requirement

| Requirement | How We Achieve It | Main Files | Acceptance Signal |
|---|---|---|---|
| Part 1.1 Data preparation | Use pre-prepared CSV as canonical input. Keep transformation focused on type parsing and validation, not heavy cleaning pipelines. | `src/bi_assistant/data_loader.py`, `data/raw/sales_data.csv` | Loader reads CSV, validates schema/dtypes, returns canonical dataframe. |
| Part 1.2 Knowledge base creation | Build structured artifacts from dataset for analysis and retrieval (for example summary objects and metric cards). | `src/bi_assistant/data_loader.py`, `src/bi_assistant/retriever.py`, `data/processed/` | Structured dataset summary and retrieval-ready documents can be generated from raw data. |
| Part 1.3 Advanced data summary | Implement deterministic analytics for time trends, product/region analysis, customer segmentation, and descriptive statistics. | `src/bi_assistant/analytics.py`, `src/bi_assistant/visualization.py` | Query outputs include correct aggregates and required metrics (including median/std dev). |
| Part 1.3 RAG integration with pandas/custom retriever/prompt engineering | Use pandas for data processing, custom retriever class for statistic/context retrieval, and route-specific prompts for grounded responses. | `src/bi_assistant/analytics.py`, `src/bi_assistant/retriever.py`, `src/bi_assistant/prompts.py` | Responses reference retrieved evidence and computed stats, with clear citation/provenance. |
| Part 1.4 Chain prompts | Implement explicit prompt chaining by route (analytics, retrieval, hybrid). | `src/bi_assistant/chains.py`, `src/bi_assistant/prompts.py` | Chain path is consistent, coherent, and traceable per request. |
| Part 1.5 RAG setup | Configure document ingestion + indexing + similarity retrieval with citations. | `src/bi_assistant/retriever.py` | Retrieved passages are relevant and surfaced with source metadata. |
| Part 1.6 Memory integration | Persist turn context and active filters for follow-up queries. | `src/bi_assistant/memory.py` | Follow-up questions correctly inherit prior context (e.g., region/time filters). |
| Part 2.7 Model evaluation | Implement evaluation runner with QAEvalChain target integration. If environment/version constraints block it, log equivalent rubric scores and document fallback. | `evals/run_evals.py`, `evals/bi_eval_set.jsonl`, `outputs/logs/` | Evaluation report includes per-query quality signals and pass/fail summary. |
| Part 2.7 Data visualization | Render required visuals for trends, product comparison, region analysis, and demographics/segmentation. | `src/bi_assistant/visualization.py`, `app.py` | Dashboard displays all required visual categories from prompt. |
| Part 2.7 Streamlit UI | Build user-facing assistant + dashboard + evidence + evaluation views. | `app.py` | User can ask questions, view charts, and inspect citations/eval status in one app. |

## Implementation Milestones

1. `data_loader.py`: canonical load/validate/summary generation.
2. `analytics.py`: deterministic BI computations for all required metrics.
3. `visualization.py`: required plot builders.
4. `retriever.py`: custom retriever with citations and configurable sources.
5. `router.py` + `prompts.py` + `chains.py`: intent routing and coherent response flow.
6. `memory.py`: follow-up context handling.
7. `app.py`: integrate assistant, charts, evidence, and eval panels.
8. `evals/run_evals.py`: QAEvalChain-first evaluation path plus logged fallback.

## Definition of Done (Prompt Coverage)

- Every Part 1 and Part 2 requirement maps to a concrete implemented module.
- The app demonstrates both deterministic analytics and retrieval-augmented context.
- Evaluation artifacts are produced and reviewable.
- A demo walkthrough can explicitly point from each prompt requirement to visible behavior/output.
