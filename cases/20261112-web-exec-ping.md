# [ACTF2020 新生赛] Exec · ping 命令注入

- 日期：2026-11-12（Agent 自动刷第 4 题）
- 方向：Web / 命令注入（BUUCTF 练习场）
- 靶机：`http://d030dcd563f43e4d04e7af34.http-ctf2.dasctf.com:80`
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{37549809-d529-4532-8f9b-a6fb191a39c7}`

## 信号

1. 题名 Exec、标题 PING；`POST target`，页面留 `<pre>` 回显容器，PHP 7.3.13。
2. `target=127.0.0.1` → 标准 busybox ping 输出（3 packets），确认参数被拼进 `ping -c 3 <target>` 类命令。
3. `;`、`&&`、`|` 三种分隔符都能追加 `echo CTFPROBE44` 并回显 —— **零过滤**。

## 假设与排序

- **H1（先验最高）**：命令注入，用分隔符追加命令读 flag。理由：ping 回显 + 题名 Exec + 分隔符探针全通过。
- H2：需绕过黑名单 —— 零过滤，排除。
- H3：flag 在数据库 / 前端 —— 无任何相关接口，排除。

## 最小验证

先正常值确认回显格式，再每次只换一个分隔符做无害 `echo` 探针（能证伪「有过滤」）。`;` 确认可用后，先用 `ls -la /` + `find` 定位到根目录 `/flag`（43B），再 `cat /flag` 收工——**先确认文件名再读，不猜路径**。

## 突破口

不是「背 ping 注入 payload」，而是识别出「**用户输入落在 shell 命令的字符串里**」这一结构：只要能闭合/分隔，就能让解释器执行第二条命令。和第 2 题 SQLi、第 3 题 include 是同一个原语——可控输入拼进解释器。

## 弯路 / 陷阱

- ping 输出很长，解析 `<pre>` 时要按行过滤掉 `PING / bytes from / packets / round-trip` 再读目录列表，否则噪音淹没结果。
- 直接 `cat /flag*` 也行，但先 `ls` 定位更符合「命中即停、不猜」的纪律。

## 沉淀

- 新工具：`scripts/web_classic_inject.py`（`--mode cmd`），playbook「ping 型命令注入」，三题共同支撑 `reasoning.md` 的「解释器拼接」归约。
