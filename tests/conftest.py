import sys
from pathlib import Path
import shutil

import pytest


sys.path.insert(0, str(Path(__file__).parents[1] / "src"))


@pytest.fixture
def test_tmp_path():
    """Dossier temporaire local, indépendant du dossier TEMP de Windows."""
    path = Path(__file__).parent / ".test_tmp"
    path.mkdir(parents=True, exist_ok=True)

    for child in path.iterdir():
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()

    return path
