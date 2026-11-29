"""内核同步：差量算子。"""
from __future__ import annotations
from typing import Any, Dict


def push_diff(local: Dict[str, Any], remote: Dict[str, Any]) -> Dict[str, Any]:
    """计算差量：仅 local 有或值不同者入推送集。"""
    diff = {k: v for k, v in local.items() if k not in remote or remote[k] != v}
    return {"push": diff, "noop": not diff}


DISPATCH = {"push_diff": push_diff}
TOOLS_META = {"push_diff": {"desc": "计算内核差量", "schema": {"type": "object", "properties": {"local": {"type": "object"}, "remote": {"type": "object"}}, "required": ["local", "remote"]}}}
