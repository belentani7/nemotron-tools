import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_tramites.tramites import TramitesDB


def test_add_list(tmp_path):
    db = tmp_path / "t.json"
    td = TramitesDB(db)
    td.add("Residencia", ["pasaporte", "foto"], "pendiente")
    assert td.list()[0]["nombre"] == "Residencia"
    td.set_estado("Residencia", "aprobado")
    assert td.list()[0]["estado"] == "aprobado"
    print("TRAMITES TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_add_list(Path(tempfile.mkdtemp()))
