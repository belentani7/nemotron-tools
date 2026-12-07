import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_lang.flashcards import Deck


def test_add_due(tmp_path):
    db = tmp_path / "deck.json"
    d = Deck(db)
    d.add("hola", "hello")
    d.add("adios", "bye")
    due = d.due()
    assert len(due) == 2
    print("LANG TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_add_due(Path(tempfile.mkdtemp()))
