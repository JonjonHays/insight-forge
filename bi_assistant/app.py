from __future__ import annotations

from datetime import datetime

from config import get_settings


def _streamlit_or_exit():
    try:
        import streamlit as st
    except Exception as exc:
        raise RuntimeError(
            "Streamlit is not installed. Install requirements and run again."
        ) from exc
    return st


def main() -> None:
    st = _streamlit_or_exit()
    settings = get_settings()

    st.set_page_config(page_title="InsightForge (Scaffold)", layout="wide")
    st.title("InsightForge BI Assistant")
    st.caption("Learning scaffold: implementation pending for core BI logic.")

    with st.sidebar:
        st.subheader("Scaffold Status")
        st.write("Generated:", datetime.utcnow().isoformat())
        st.write("Raw data path:", str(settings.raw_data_path))
        st.write("Processed data path:", str(settings.processed_data_path))
        st.write("Docs directory:", str(settings.docs_dir))
        st.info("Core modules intentionally raise NotImplementedError.")

    tab_chat, tab_dashboard, tab_evidence, tab_eval = st.tabs(
        ["Assistant Chat", "Dashboard", "Evidence", "Evaluation"]
    )

    with tab_chat:
        st.subheader("Assistant Chat (Shell)")
        st.text_area("Ask a business question", value="", height=120, disabled=False)
        st.button("Run (pending implementation)", disabled=True)
        st.warning(
            "TODO: wire router + chains + memory after core module implementation."
        )

    with tab_dashboard:
        st.subheader("Business Dashboard (Shell)")
        st.write("TODO: render sales trends, product comparisons, regional analysis.")
        st.write("TODO: render customer segmentation and statistics.")

    with tab_evidence:
        st.subheader("Retrieval Evidence (Shell)")
        st.write("TODO: display retrieved passages and citations.")

    with tab_eval:
        st.subheader("Evaluation and Monitoring (Shell)")
        st.write("TODO: show retrieval relevance, groundedness, completeness, latency.")


if __name__ == "__main__":
    main()
