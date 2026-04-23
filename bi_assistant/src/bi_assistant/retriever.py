from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class KnowledgeDoc:
    doc_id: str
    source_name: str
    source_type: str
    content: str
    tags: list[str] = field(default_factory=list)
    source_ref: str | None = None


@dataclass(frozen=True)
class RetrievalResult:
    passages: list[str]
    citations: list[dict[str, Any]]
    scores: list[float]


@dataclass(frozen=True)
class RetrieverConfig:
    enable_metric_cards: bool = True
    enabled_pdf_paths: tuple[Path, ...] = ()
    top_k: int = 4


class BIRetriever:
    """
    How to implement this module:
    - Build configurable document ingestion for metric cards and optional PDFs.
    - Add chunking, embedding, and FAISS index creation.
    - Return passage text plus citation metadata (source name/path/page).

    Docs:
    - LangChain retrieval: https://python.langchain.com/docs/
    - FAISS wiki: https://github.com/facebookresearch/faiss/wiki
    """

    def __init__(self, config: RetrieverConfig) -> None:
        self.config = config

    def ingest_documents(self, documents: list[KnowledgeDoc]) -> None:
        raise NotImplementedError(
            "TODO[retriever.ingest_documents]: Implement chunking + embedding + index population."
        )

    def build_index(self) -> None:
        raise NotImplementedError(
            "TODO[retriever.build_index]: Implement FAISS index build and persistence strategy."
        )

    def query(self, question: str, top_k: int | None = None) -> RetrievalResult:
        raise NotImplementedError(
            "TODO[retriever.query]: Implement similarity search with citations and scores."
        )
