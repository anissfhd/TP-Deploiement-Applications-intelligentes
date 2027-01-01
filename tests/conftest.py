from importlib.util import find_spec
from pathlib import Path

import pytest

# Les tests du RAG demandent requirements-rag.txt. Sans ces bibliothèques, on ne les lance pas.
if find_spec("chromadb") is None:
    collect_ignore = ["test_rag.py"]

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT


@pytest.fixture(scope="session")
def cadrage_dir(root: Path) -> Path:
    return root / "docs" / "cadrage"
