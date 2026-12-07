import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_timer.timer import Cronometro


def test_cronometro():
    c = Cronometro()
    c.iniciar()
    time.sleep(0.05)
    t = c.detener()
    assert t > 0
    print("TIMER TESTS PASSED")


if __name__ == "__main__":
    test_cronometro()
