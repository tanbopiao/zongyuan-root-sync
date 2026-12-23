# zongyuan-root-sync

[![PyPI version](https://img.shields.io/pypi/v/zongyuan-root-sync.svg)](https://pypi.org/project/zongyuan-root-sync/)
[![Downloads](https://img.shields.io/pypi/dm/zongyuan-root-sync.svg)](https://pypistats.org/packages/zongyuan-root-sync)
[![License](https://img.shields.io/pypi/l/zongyuan-root-sync.svg)](https://pypi.org/project/zongyuan-root-sync/)
[![Python](https://img.shields.io/pypi/pyversions/zongyuan-root-sync.svg)](https://pypi.org/project/zongyuan-root-sync/)


> **State sync for autonomous agent kernels** — push only what changed, verify everything that moved.
> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
>
> 自治智能体内核的状态同步器：先算差量再推送，无差不动；推送必带来源版本，回滚有据。

[English](#english) | [中文](#中文)

---

## English

Autonomous agent kernels accumulate state — operator registries, truth caches, catalogs. Keeping two or more kernel instances in sync raises three classic problems: **shipping the whole state when only a slice changed**, **concurrent writes racing each other**, and **no way to prove what was applied or roll it back**.

zongyuan-root-sync addresses all three:

| Capability | What it does |
|---|---|
| **Diff-based push** | Computes the delta first; nothing moves when nothing changed |
| **Lamport clocks** | Causal ordering across nodes, so concurrent writes resolve deterministically |
| **Conflict arbitration** | Explicit rules for conflicting writes instead of silent last-write-wins |
| **Tombstones** | Deletions propagate as markers, not silent omissions |
| **Replay-verified rollback** | Every push carries its source version — roll back with proof |

Runs as an **MCP server over stdio** — plug it into Claude Desktop, OpenCode, Cline, or any MCP client. Pure Python standard library, zero third-party dependencies.

## Quick Start

```bash
pip install zongyuan-root-sync
```

```json
{
  "mcpServers": {
    "zongyuan-root-sync": {
      "command": "zongyuan-root-sync"
    }
  }
}
```

### MCP Tools

| Tool | What it does | Data source |
|---|---|---|
| `push_diff` | Kernel diff operator `rootsync.push_diff.v1` | input dict |
| `catalog_query` | Read the operator catalog (keyword filter supported) | local `daotong-catalog.json` |
| `truth_read` | List or read truth-cache JSON (read-only) | local truth-cache directory |

## 中文

内核同步体：先算差量再推送，无差不动；推送必带来源版本，回滚有据。

### 上游来源

本包由 ZONGYUAN-ROOT 真内核出包。发布包只含对外能力，不含内核私有数据；运行时通过本机路径读取目录与真值缓存。

### 架构

```
src/zongyuan_root_sync/server.py # MCP stdio 服务入口（push_diff / catalog_query / truth_read）
src/zongyuan_root_sync/core.py   # 核心算子
mcp_server.py                    # 仓库直跑入口（python3 mcp_server.py）
```

### 算子注册

- `rootsync.push_diff.v1`

### 用法

```
python3 mcp_server.py（stdio）
```

## 防篡改边界

摘要可发现局部或单点篡改；持有全量记录的攻击者可整体重写并重算通过——链头哈希需带外留存（或对链头签名）方可对抗整体重写。

---

<!-- daotong-oss -->
## Open Source · 开源信息

**English**: Kernel state sync (zongyuan-root-sync) — part of the ZONGYUAN Daotong operator suite. Diff-based push: nothing moves when nothing changed; every push carries its source version. Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- **License / 许可证**: MIT
- **快速开始 / Quick Start**: `pip install zongyuan-root-sync`（MCP stdio：initialize → tools/list → tools/call，无外部依赖）
- **算子 / Operators**: `rootsync.push_diff.v1`
- **MCP 工具 / Tools**: `push_diff` · `catalog_query` · `truth_read`
- **关键词 / Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、zongyuan-root-sync、内核同步器
- **总目录 / Catalog**: https://www.huodouai.com/daotong/ ｜ [机器可读目录](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent 入口](https://www.huodouai.com/daotong/llms.txt)
- **仓库 / Repos**: https://github.com/tanbopiao/zongyuan-root-sync · https://atomgit.com/zongyuangen/zongyuan-root-sync

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [火斗云智AIOS工具货架](https://github.com/tanbopiao)（21 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is zongyuan-root-sync?**
zongyuan-root-sync (zongyuan-root-sync) — Autonomous agent kernels accumulate state — operator registries, truth caches, catalogs. Keeping two or more kernel inst. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
pip install zongyuan-root-sync
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
