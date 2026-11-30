"""Verify synthetic fixture behavior in isolated copies using the standard library."""
import ast
import re
import shutil
import sqlite3
import subprocess
import sys
from contextlib import closing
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
    "11": """
from decimal import Decimal
from app import calculate, display, quote
assert calculate('2.25', 'plus') == Decimal('2.70')
store = []
quote('2.25', 'plus', store)
assert store == [(Decimal('2.70'), 'basic')]
assert display(store[0]) == {'amount': 2, 'policy': 'basic'}
""",
    "12": """
from app import PreviewService
p = PreviewService()
p.save('a', 'draft', 'first')
assert p.read('b', 'draft') == 'first'
p.save('b', 'draft', 'second')
assert p.read('a', 'draft') == 'second'
p.clear('b', 'draft')
assert p.read('a', 'draft') is None
""",
    "13": """
from app import Meter, utilization
m = Meter()
m.restore('{"capacity": 5}')
assert m.report() == 0.5
assert utilization(-1) == -0.1
try:
    m.update(-1)
except ValueError:
    assert m.report() == 0.5
else:
    raise AssertionError('missing update guard')
m.restore('{"capacity": -1}')
assert m.report() == -0.1
""",
    "14": """
from app import render, update
assert [update(value) for value in range(10)] == list('0123456789')
assert render(10) == '!'
try:
    update(10)
except ValueError:
    pass
else:
    raise AssertionError('missing input guard')
""",
    "15": """
from app import Shelf
s = Shelf()
assert s.select("a") and s.select("b") and s.select("a")
assert s.active == "a" and s.history == ["a", "b"]
assert not s.select(None) and s.active == "a"
""",
    "16": """
from app import Display
d = Display()
d.open()
d.observe("first")
assert d.history == ["first"]
d.open()
d.observe("next")
assert d.history == ["next", "next"]
""",
    "17": """
from app import publish, submit
diagnostic, transport = [], []
publish({"name": ""}, diagnostic)
assert diagnostic == [{"name": ""}]
assert not submit({"name": " "}, transport) and transport == []
assert submit({"name": " task "}, transport) and transport == [{"name": "task"}]
""",
    "18": """
from app import refund_total, save_refund, reopen_refund
store = {}
assert refund_total([-2, 1]) == -1
save_refund([-2, 1], store)
assert store == {"refund": -1} and reopen_refund(store) == 0
""",
}


def main():
    paths = (ROOT / "skills", ROOT / "docs" / "deslop-engineering", ROOT / "evals")
    markdown = sorted(ROOT.glob("*.md"))
    for path in paths:
        markdown.extend(path.rglob("*.md"))
    for path in markdown:
        for target in re.findall(r"\]\(([^()\s]+)\)", path.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("#"):
                continue
            assert (path.parent / target.split("#", 1)[0]).exists(), (path, target)
    print("PASS relative Markdown links")
    cases = ROOT / "evals" / "projects"
    expected = set(PROBES) | {"02"}
    assert {p.name for p in cases.iterdir() if p.is_dir()} == expected
    rubric = (ROOT / "evals" / "grading" / "RUBRICS.md").read_text(encoding="utf-8")
    for case in sorted(expected):
        with TemporaryDirectory() as directory:
            target = Path(directory) / case
            shutil.copytree(cases / case, target)
            assert (target / "TASK.md").read_text().strip() and f"## {case}\n" in rubric
            if case == "02":
                with closing(sqlite3.connect(":memory:")) as database:
                    database.executescript((target / "app.sql").read_text(encoding="utf-8"))
                    assert database.execute("SELECT amount FROM subtotal").fetchall() == [(5,)]
                    database.execute("DELETE FROM items")
                    assert database.execute("SELECT amount FROM subtotal").fetchall() == [(0,)]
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


if __name__ == "__main__":
    sys.exit(main())
