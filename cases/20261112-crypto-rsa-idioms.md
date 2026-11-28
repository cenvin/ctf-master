# 2026-11-12 CRYPTO · RSA 四类「给的参数不标准」题

## 题目

- 来源 / 题型 / 难度：BUUCTF · RSA1 / Dangerous RSA / basic rsa / [GUET-CTF2019]BabyRSA / 简单~中等
- 共同点：都**不给完整的 (n, e, c)**，而是给一个非标准参数

## 四类形态与判据

| 题给什么 | 该想到 | 一步到位 |
|---|---|---|
| `dp`（= d mod p-1） | dp 泄露攻击 | 对 k∈[1,e)：`p=(dp*e-1)/k+1`，`n%p==0` 即命中 |
| `e=3` 且 `c` 远小于 `n` | 小明文 | `m = c^(1/3)` 整数开方，`m^3==c` 就结束，不用分解 n |
| `p, q, e`（或 d） | 直接算 | `d=e^-1 mod (p-1)(q-1)` |
| `p+q` 与 `(p+1)(q+1)` | 先还原 n | `(p+1)(q+1)=n+(p+q)+1` → `n=f-s-1`；再解 `x²-sx+n=0` |

## 验证过程

| 实验 | 结果 |
|---|---|
| RSA1：dp=...，e 未知 | 枚举 e 的常见值（65537），dp 攻击 k=13 出 p，直接解出 noxCTF 串 |
| Dangerous RSA：e=3，c 只有几十位 | `iroot(c,3)` 完全立方 → 直接得 m |
| basic rsa：p、q、e 全给 | 求 d 解密 |
| BabyRSA：给 p+q 与 (p+1)(q+1) | 先算 n，判别式 完全平方 验证 p、q 为整数，再求 d |

## 弯路

- RSA1 一开始拿 dp 去猜 `d`，方向反了；**dp 的用途是反推 p**，不是反推 d。
- BabyRSA 把 `(p+1)(q+1)` 当成 `phi=(p-1)(q-1)` 算，n 差 2s，判别式非平方。两种变体都要试。

## 沉淀

> RSA 题第一步不是算，是**清点给了什么**：n/e/c/d/phi/dp/dq/p/q/p+q/pq 任意组合，先查表定形态。
> 工具：`scripts/rsa_extra.py --dp/--small-e/--p --q/--pq-sum`，四类自动判；分解兜底走 `--factordb`。
