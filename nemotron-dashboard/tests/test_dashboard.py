import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nemotron_dashboard.components import TOOLS


def test_tools_count():
    assert len(TOOLS) == 30, f"esperado 30, obtuve {len(TOOLS)}"


def test_tools_have_required_fields():
    for t in TOOLS:
        assert "id" in t
        assert "title" in t
        assert "category" in t
        assert "desc" in t
        assert "features" in t
        assert "cli" in t
        assert isinstance(t["tests"], int)


def test_categories_valid():
    valid = {"util", "vibe", "benefit", "teach", "mig", "lgbt"}
    for t in TOOLS:
        assert t["category"] in valid, t["category"]


if __name__ == "__main__":
    test_tools_count()
    test_tools_have_required_fields()
    test_categories_valid()
    print("DASHBOARD TESTS PASSED")
