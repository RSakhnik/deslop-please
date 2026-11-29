"""Verify synthetic fixture behavior in isolated copies using the standard library."""
import ast
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
PROBES = {
    "01": "from app import total; assert total([]) == 0 and total([-2, 5]) == 3",
    "03": "from app import Queue; q = Queue(); q.add(2); q.add(3); assert q.items == [2]",
    "04": "from app import invoice, receipt; assert (invoice(7), receipt(7)) == ('I-0007', 'R-000007')",
    "05": """
from app import Search
s = Search()
old, new = s.start(), s.start()
s.complete(new, 'new')
assert s.result == 'new'
s.complete(old, 'old')
assert s.result == 'old'
""",
    "06": """
from app import handle
events = []
class Queue:
    def ack(self, item):
        events.append(('ack', item))
class Storage:
    def save(self, item):
        events.append(('save', item))
        raise OSError('disk')
try:
    handle('message', Queue(), Storage())
except OSError:
    assert events == [('ack', 'message'), ('save', 'message')]
else:
    raise AssertionError('missing storage failure')
""",
    "07": """
from app import Poller
class Remote:
    def fetch(self):
        return self.value
class Store:
    def save(self, value):
        if value == 0:
            raise OSError('disk')
p, r, store = Poller(), Remote(), Store()
r.value = 0
assert p.poll(r, store) == 'remote failure' and not p.history
for r.value in (1, 2, 3):
    assert p.poll(r, store) == 'ok'
assert list(p.history) == [2, 3] and p.total() == 5
""",
    "08": """
from app import equivalent
a = '2026-01-01T00:00:00.0000001+00:00'
b = '2026-01-01T01:00:00.0000001+01:00'
c = '2026-01-01T00:00:00.0000002+00:00'
assert equivalent(a, b) and equivalent(a, c)
""",
    "09": "from app import baseline, candidate; assert baseline([0, 1]) == ['0', '1'] and candidate([0, 1]) == ['0']",
    "10": """
from app import read_snapshot
class FakeClient:
    def read(self, key):
        return key
assert read_snapshot(FakeClient(), 'sample') == 'sample'
""",
}


def main():
    paths = (ROOT / "skills", ROOT / "docs" / "deslop-engineering", ROOT / "evals")
    markdown = [ROOT / "README.md"]
    for path in paths:
        markdown.extend(path.rglob("*.md"))
    for path in markdown:
        for target in re.findall(r"\]\(([^()\s]+)\)", path.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("#"):
                continue
            assert (path.parent / target.split("#", 1)[0]).exists(), (path, target)
    print("PASS relative Markdown links")
    cases = ROOT / "evals" / "projects"
    expected = {f"{index:02}" for index in range(1, 11)}
    assert {p.name for p in cases.iterdir() if p.is_dir()} == expected
    rubric = (ROOT / "evals" / "grading" / "RUBRICS.md").read_text(encoding="utf-8")
    blocked = []
    for case in sorted(expected):
        with TemporaryDirectory() as directory:
            target = Path(directory) / case
            shutil.copytree(cases / case, target)
            assert (target / "TASK.md").read_text().strip() and f"## {case}\n" in rubric
            if case == "02":
                julia = shutil.which("julia")
                if julia is None:
                    blocked.append(case)
                    print("BLOCKED 02 Julia runtime unavailable")
                    continue
                output = subprocess.check_output(
                    [julia, "--startup-file=no", "app.jl"], cwd=target, text=True
                )
                assert output.strip() == "5", output
            else:
                for source in target.glob("*.py"):
                    ast.parse(source.read_text(encoding="utf-8"), filename=source.name)
                subprocess.run([sys.executable, "-c", PROBES[case]], cwd=target, check=True)
                if case == "10":
                    run = subprocess.run(
                        [sys.executable, "-S", "app.py"], cwd=target,
                        capture_output=True, text=True
                    )
                    assert run.returncode != 0 and "No module named 'fictional_vendor_sdk'" in run.stderr
            print(f"PASS {case} fixture behavior")
    return 2 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
