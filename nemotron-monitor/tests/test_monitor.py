import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_monitor.monitor import Monitor


def test_exito_sin_reinicios():
    m = Monitor("echo ok", restart=True, max_restarts=3)
    m.run()
    assert m.restarts == 0
    print("MONITOR TESTS PASSED")


if __name__ == "__main__":
    test_exito_sin_reinicios()
