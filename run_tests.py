import glob
import importlib.util
import inspect
import sys
import tempfile
from pathlib import Path

test_dir = Path(sys.argv[1])
sys.path.insert(0, str(test_dir.parent))
tmp = tempfile.TemporaryDirectory()


def call_test(fn):
    sig = inspect.signature(fn)
    kwargs = {}
    if "tmp_path" in sig.parameters:
        kwargs["tmp_path"] = Path(tmp.name)
    return fn(**kwargs)


failed = 0
total = 0
for f in sorted(test_dir.glob("test_*.py")):
    spec = importlib.util.spec_from_file_location(f.stem, f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for name in dir(m):
        if name.startswith("test_"):
            total += 1
            try:
                call_test(getattr(m, name))
                print(f"PASS {f.name}::{name}")
            except Exception as e:
                failed += 1
                print(f"FAIL {f.name}::{name}: {e!r}")
print(f"\nTOTAL {total}  FAILED {failed}")
sys.exit(1 if failed else 0)
