import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from zongyuan_root_sync.core import push_diff


def test_diff_only_changes():
    r = push_diff({"a": 1, "b": 2}, {"a": 1})
    assert r["push"] == {"b": 2} and not r["noop"]


def test_noop_when_same():
    assert push_diff({"a": 1}, {"a": 1})["noop"]
