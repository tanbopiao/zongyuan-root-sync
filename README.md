# ZONGYUAN-ROOT 同步器 · zongyuan-root-sync

> 铭文：内核同源，差量而行

## 逻辑本体

内核同步体：先算差量再推送，无差不动；推送必带来源版本，回滚有据。

## 架构

```
src/zongyuan_root_sync/core.py   # 核心算子
mcp_server.py # MCP stdio 服务入口
tests/test_core.py
```

## 算子注册

- `rootsync.push_diff.v1`

## 用法

```
python3 mcp_server.py（stdio）
```
