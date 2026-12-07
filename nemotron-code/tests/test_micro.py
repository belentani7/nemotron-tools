import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_code.micro import LESSONS


def test_hola():
    les = LESSONS["hola"]
    ok, msg = les.run_check('print("Hola, mundo")')
    assert ok, msg


def test_suma():
    les = LESSONS["suma"]
    ok, msg = les.run_check("resultado = 2 + 3")
    assert ok, msg
    print("CODE TESTS PASSED")


if __name__ == "__main__":
    test_hola()
    test_suma()
