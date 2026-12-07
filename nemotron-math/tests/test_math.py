import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_math.math import add_frac, mul_frac, convert, is_prime


def test_frac():
    assert add_frac("1/2", "1/3") == "5/6"
    assert mul_frac("2/3", "3/4") == "1/2"


def test_convert():
    assert abs(convert(100, "cm", "m") - 1.0) < 1e-9
    assert abs(convert(0, "c", "f") - 32.0) < 1e-9


def test_prime():
    assert is_prime(17) is True
    assert is_prime(4) is False
    assert is_prime(1) is False
    print("MATH TESTS PASSED")


if __name__ == "__main__":
    test_frac()
    test_convert()
    test_prime()
