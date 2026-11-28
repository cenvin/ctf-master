# 2026-11-12 MISC · 「工具缺失」不是跳过理由：四类缺口的纯代码兜底

## 背景

一次 20 题里跳过了 10 题，其中 7 题的真实原因不是没思路，是**沙箱里没有对应工具**：

| 跳过原因 | 真实缺口 | 兜底方案 |
|---|---|---|
| Rabbit：openssl 3 已移除 rabbit | 无 Rabbit 实现 | node + crypto-js（`scripts/sandbox_bootstrap.sh` 自动装） |
| 萌萌哒的八戒：无 unrar/7z/bsdtar | 无 RAR 解压 | 下 rarlab 官方静态包；`unrar-free` 解不了 RAR5 |
| 信息化时代的步伐：无中文电码表 | 缺对照表 | 内置精简表 + 在线表对照，**不要现场手打** |
| 凯撒？替换？呵呵!：无 quipqiup | 无单表替换求解器 | `crypto_chain.py subst`（退火 + bigram/trigram） |
| 世上无难事：需语句还原 | 缺语料 | 交给人/大模型，别写程序 |
| 权限获得第一步：需 NTLM 字典 | 缺字典 | rockyou 前 10 万 + `hashcat -m 1000` |
| RSA5：Fermat + 小素数试除失败 | 分解能力不足 | `--factordb` 查表；再不行上 yafu/pari |

## 判断原则

**「工具没有」和「思路没有」要分开记账。** 前者可以在 60 秒内补（`sandbox_bootstrap.sh`），
后者才值得跳过。把两者混在一起，会导致「明明会做的题被记为不会」。

## 兜底代码的三条铁律

1. **纯标准库优先**：`fromhex`、`zlib`、`hashlib` 能解决的，绝不装包。
2. **一条命令一个判据**：脚本必须自己说「命中/未命中」，不要输出一堆让人二次判断的中间量。
3. **失败要给出下一步**：`[-] 未命中` 后面必须跟「试 X 或换 Y」，否则等于没写。

## 沉淀

> 新沙箱第一件事：`bash ~/ctf/sandbox_bootstrap.sh`，60 秒补齐 unrar/7z/upx/pycryptodome/crypto-js。
> 遇到「环境缺 X」先问：**这是 60 秒能补的，还是 30 分钟都补不上的？** 前者绝不跳过。
