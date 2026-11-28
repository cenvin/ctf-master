# CTF 实战高手

> **工具是手，思维是脑。** 工具脚本只是执行层；决定能不能出 flag 的，是看到题目后对突破口的推理。

这是一个持续自我进化的 CTF 实战技能库：每解一道题（成功或失败）都把「怎么想到的」沉淀成一条可复用模式，越做越强。当前版本见 [`SKILL.md`](SKILL.md) 的 frontmatter。

## 核心理念

1. **推理驱动，而非工具驱动。** 先采集信号 → 立假设 → 用能证伪假设的最小实验逼近突破口，不把工具逐个盲试。
2. **越做越强。** 写进文件才算学会。每题沉淀一条推理模式，日积月累形成可检索的思路库。
3. **新题也能推。** 没见过的题型先归约到已知原语（编码 / 隐藏 / 校验 / 协议 / 数学弱点 / 语义提示），再选工具验证。

## 目录结构

| 路径 | 说明 |
|---|---|
| [`SKILL.md`](SKILL.md) | 技能主文件：定位、解题思维、脚本路由表、沉淀闭环 |
| `references/playbook.md` | 已沉淀的解题思路库（每题一条：信号 / 推理链 / 突破口 / 陷阱） |
| `references/INDEX.md` | 套路速查索引，解题时 `grep` 立假设用（由执行器自动重建） |
| `references/reasoning.md` | 推理方法论 |
| `references/usage.md` | 脚本使用说明与无人值守闭环 |
| `references/ctf2-platform.md` | CTF2 平台协议实测笔记 |
| `scripts/` | 约 50 个离线工具脚本 + 平台执行器 `ctf2_runner.py` + 环境引导 / 经验回写 shell |
| `cases/` | 逐题复盘记录，按日期归档 |
| `assets/case_template.md` | 案例模板 |

## 沉淀闭环

```
读库立假设 → 推理解题 → done --note 落盘 → sync/wrap 导入 playbook
     ↑                                              ↓
     └──────── 自动重建 INDEX.md ← pack 回传 ←──────┘
```

1. **读库立假设**：按题名 / 题型 / 特殊现象 `grep references/INDEX.md`，命中项作为首选假设。
2. **推理解题**：采集信号 → 立假设 → 最小实验验证 → 拿 flag。
3. **沉淀落盘**：每题记 `信号|突破口|陷阱`，经 `harvest.py` 导入 `playbook.md` 与 `cases/`。
4. **索引重建**：执行器在每次 sync/wrap 后重建 `INDEX.md`，新套路立即可被检索。
5. **回传**：pack 采用后缀白名单（仅 md/py/sh）打包，覆盖资料库同一节点，实现跨会话积累。

## 工具层

`scripts/` 下的离线脚本覆盖：

- **Crypto**：RSA 系列攻击、格密码、LCG/MT19937、哈希识别、古典密码、编码链
- **Stego / Forensic**：图片音频 LSB、PNG 调色板、GIF 分帧、文件雕刻、pcap 重组与 TLS-RSA 解密、PDF 取证
- **Reverse / Pwn**：ELF/PE 解析、ROP gadget、angr 模板、脱壳辅助
- **Web**：SQLi / SSTI / 命令注入 / 文件包含 / 上传绕过 / JS 混淆还原 / PHP 拼接逃逸
- **Misc**：zip 伪加密与明文攻击、压缩包爆破、杂项自动识别

用法见 [`references/usage.md`](references/usage.md)。脚本仅用于验证假设，不替代推理。

## 状态

由定时任务驱动持续刷题与沉淀，题库来自 CTF2 平台。`cases/` 与 `playbook.md` 随每轮执行增长，`INDEX.md` 同步刷新。

> 仅供个人 CTF 学习与研究使用。
