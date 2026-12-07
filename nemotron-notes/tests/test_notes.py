import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_notes.notes import NotesDB


def test_roundtrip(tmp_path):
    db = tmp_path / "notes.db"
    ndb = NotesDB(db)
    ndb.upsert("Nota A", "Contenido sobre [[Nota B]]")
    ndb.upsert("Nota B", "Otra nota")
    n = ndb.get("Nota A")
    assert n["body"] == "Contenido sobre [[Nota B]]"
    assert "Nota B" in ndb.wiki_links(n["body"])
    assert any(r["title"] == "Nota B" for r in ndb.search("Otra nota"))
    assert "Nota A" in [x["title"] for x in ndb.list_all()]
    ndb.close()


if __name__ == "__main__":
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        test_roundtrip(Path(td))
    print("NOTES TESTS PASSED")
