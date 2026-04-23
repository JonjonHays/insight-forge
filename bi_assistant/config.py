from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    """
    Lightweight configuration shell for the scaffold.

    Core runtime behavior should be implemented by you in later milestones.
    """

    project_root: Path
    raw_data_path: Path
    processed_data_path: Path
    docs_dir: Path
    openai_api_key: str | None
    openai_model: str


def load_dotenv_if_available(dotenv_path: Path) -> None:
    """
    Best-effort .env loading that keeps scaffold imports resilient.
    """

    try:
        from dotenv import load_dotenv
    except Exception:
        return
    load_dotenv(dotenv_path=dotenv_path, override=False)


def get_settings() -> Settings:
    project_root = Path(__file__).resolve().parent
    env_path = project_root / ".env"
    load_dotenv_if_available(env_path)

    raw_data_path = Path(os.getenv("RAW_DATA_PATH", "data/raw/sales_data.csv"))
    processed_data_path = Path(
        os.getenv("PROCESSED_DATA_PATH", "data/processed/sales_summary.json")
    )
    docs_dir = Path(os.getenv("DOCS_DIR", "../course_materials/Datasets_New/PDF Folder"))

    return Settings(
        project_root=project_root,
        raw_data_path=project_root / raw_data_path,
        processed_data_path=project_root / processed_data_path,
        docs_dir=(project_root / docs_dir).resolve(),
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
    )
