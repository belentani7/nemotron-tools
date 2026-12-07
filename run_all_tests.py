import importlib.util
import inspect
import sys
import tempfile
from pathlib import Path

ROOT = Path("C:/Users/USER/nemotron-tools")
repos = sorted([d for d in ROOT.iterdir() if d.is_dir()])
tmp = tempfile.TemporaryDirectory()
total = 0
failed = 0
failures = []

for repo_dir in repos:
    test_dir = repo_dir / "tests"
    if not test_dir.is_dir():
        continue
    pkg = repo_dir.name.replace("-", "_")
    sys.path.insert(0, str(repo_dir))
    for f in sorted(test_dir.glob("test_*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        m = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(m)
        except Exception as e:
            failed += 1
            failures.append((repo_dir.name, f.name, "<import>", repr(e)))
            print(f"IMPORT-FAIL {repo_dir.name}/{f.name}: {e!r}")
            continue
        for name in dir(m):
            if name.startswith("test_"):
                total += 1
                try:
                    fn = getattr(m, name)
                    sig = inspect.signature(fn)
                    kwargs = {}
                    if "tmp_path" in sig.parameters:
                        kwargs["tmp_path"] = Path(tmp.name)
                    fn(**kwargs)
                    print(f"PASS {repo_dir.name}/{f.name}::{name}")
                except Exception as e:
                    failed += 1
                    failures.append((repo_dir.name, f.name, name, repr(e)))
                    print(f"FAIL {repo_dir.name}/{f.name}::{name}: {e!r}")

print(f"\n============================")
print(f"TOTAL TESTS: {total}  FALLIDOS: {failed}")
for repo_name, f, test_name, err in failures:
    print(f"  FAIL {repo_name}/{f}::{test_name}: {err}")
sys.exit(1 if failed else 0)
