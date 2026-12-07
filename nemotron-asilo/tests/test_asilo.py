import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_asilo.asilo import AsiloProceso


def test_pasos(tmp_path):
    db = tmp_path / "a.json"
    p = AsiloProceso(db)
    p.add_paso(1, "Solicitud", "Formulario", "1 anio")
    p.add_paso(2, "Entrevista", "Oficina de asilo")
    pasos = p.list()
    assert len(pasos) == 2
    p.marcar_hecho(1)
    assert p.list()[0]["hecho"] is True
    print("ASILO TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_pasos(Path(tempfile.mkdtemp()))
