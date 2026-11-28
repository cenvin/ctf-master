# 2026-11-12 MISC · 私钥泄露后解密 TLS 流量（含会话复用陷阱）

## 题目

- 来源 / 题型 / 难度：Insomni'hack teaser · The Great Escape（平台标 MISC/Easy）/ 实际偏难
- 附件：`greatescape.pcap`（979 KB），混杂 Google/Twitter/SSC 大量 TLS 流

## 信号清单

1. 明文 HTTP 里出现 `GET /search?q=the+great+escape`，说明抓包者是普通浏览器用户，重点不是这条。
2. `strings` 命中 FTP 明文：`331 User bob OK. Password required` / `PASS toto123` / `STOR ssc.key` / `-----BEGIN PRIVATE KEY-----` —— **私钥被明文上传**。
3. 邮件正文：`https://ssc.teaser.insomnihack.ch` 是攻击者要用的「瑞士安全云」→ 目标流量在 `52.214.142.175:443`。
4. 该 IP 的 ServerHello 全是 `0x000a`（TLS_RSA_WITH_3DES_EDE_CBC_SHA, TLS 1.0）—— RSA 密钥交换，可解。

## 验证过程

| 实验 | 结果 |
|---|---|
| 从 pcap 提取 PEM 私钥（`BEGIN/END` 之间） | 有效 RSA 2048 |
| 自写 `tls_rsa_decrypt.py`：重组 TCP → 切 TLS 记录 → CH/SH 取 random + session_id + cipher → CKE 用私钥 PKCS1v15 解 premaster → PRF(MD5⊕SHA1) 派生 master → key_block → 3DES-CBC 解密 | 解出 `port=51390` 的 GET / 与 GET /sscApp.css（含 `PHPSESSID`） |
| 对 51394/51398/51399/51400 同样处理 | **没有 CKE**，握手为 `CH → CCS → Finished(加密)`，即 **TLS session resumption** |
| 用 51390 的 session_id→master 映射去解复用连接（key_block 仍需各自的 random 重算） | session_id 不匹配，仍未解出 |

## 弯路（重要）

- 单条 TCP 流里只有单方向记录，早期版本把「CH 与 SH 必须在同一条流」当条件，导致全部跳过 —— 必须按**连接对**合并两方向。
- 一条 TLS 记录里可串多个 handshake 消息（Firefox 把 CH 和扩展打包成 512 B），只读 `body[0]` 会漏掉 CKE。
- pcap 里有 NAT 双份抓包（`172.17.0.1` 与 `172.31.36.141` 同 seq），重组要按 seq 去重。
- 结论：可解部分只到主页；POST 上传落在会话复用连接里，凭 pcap 无法继续 —— 该题真正路径是用泄露的 `ssc.key` 作为**客户端证书**登录 SSC 应用，属于「私钥复用」而非纯流量解密。

## 沉淀

> 私钥泄露题的四步：找 PEM → 确认 RSA 套件（`0x000a/0x002f/0x0035` 可解，`0xc02f` ECDHE 不可解）→ 按连接对重组 + 展开握手消息 → 解出明文。
> 见到 `CH → CCS → Finished` 且无 CKE，就是 session resumption；能解的前提是**同 session_id 的完整握手已被解开**。
