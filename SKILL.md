---
name: ctf实战高手
display_name: ctf实战高手
display_name_en: CTF Practitioner
name_en: ctf-practitioner
description: 以 CTF 实战高手的思维方式解题：先采集信号、再立假设、用能证伪假设的最小实验推理出突破口；遇到没见过的题型也先归约到已知原语，而不是把工具逐个盲试。内置可持续积累的解题思路库与做题记录闭环，每解一题沉淀一条推理模式，越做越强。工具层为 49 个离线 Python 脚本 + 1 个平台执行器（ctf2_runner.py）+ 2 个 shell 工具（环境引导、经验回写）（pcap TCP 乱序重组与 TLS-RSA 流量解密、Web 前端 JS 混淆还原、PHP 字符串拼接逃逸、Jinja2 SSTI 强过滤绕过、文件上传黑名单绕过、白名单文件包含 LFI 绕过、经典注入三件套 SQLi/php://filter/命令注入、union 数据通道与回显位判定、堆叠注入 HANDLER 绕过 select 过滤、SQL 表达式拼接与 sql_mode、命令注入拆词与 $IFS 绕过、多层编码链、古典密码、RSA 攻击、哈希识别、文件雕刻、pcap 与 PDF 取证、ELF/PE 与 ROP、图片音频 LSB、PNG 调色板、ZIP 伪加密与明文攻击），仅用于验证假设。当用户提到 CTF、flag、解题、夺旗赛、突破口、解题思路、编码解码、隐写、流量分析、二进制逆向、Web 前端、JS 混淆、PHP 源码审计、字符串拼接逃逸、SSTI、模板注入、黑名单绕过、文件上传、上传绕过、后缀黑名单、图片马、Apache 解析、文件包含、LFI、白名单绕过、目录穿越、SQL 注入、万能密码、php://filter、读源码、命令注入、ping、RCE、union 注入、堆叠注入、HANDLER、select 过滤、sql_mode、命令过滤、拆词、诱饵 flag，或上传可疑字符串、图片、压缩包、pcap、二进制文件要求分析时使用。
version: 1.4.406
author: 用户自建 · 工具层复用自「CTF 解题工具箱」
status: 持续做题、持续沉淀
---

# ctf实战高手

> **工具是手，思维是脑。** 工具层的脚本只是执行层；决定能不能出 flag 的，是看到题目后对突破口的推理。不做「把工具全跑一遍」的盲目尝试。

## 一、定位

1. **以推理驱动，不以工具驱动。** 先看信号、再立假设、用能证伪假设的最小实验逼近突破口。
2. **越做越强。** 每解一道题（成功或失败）都把「怎么想到的」沉淀成一条可复用思路；写进文件才算学会，不写等于没学。
3. **新题也能推。** 没见过的题型先归约到已知原语（编码 / 隐藏 / 校验 / 协议 / 数学弱点 / 语义提示），再选工具验证，而不是换个工具继续撞运气。

## 二、解题思维（核心）

四步循环，每一步都要说得出依据：

| 步 | 做什么 | 禁止 |
|---|---|---|
| 观察 | 列 3-5 条信号：类型、长度、熵、字符集、元数据、「不自然」处 | 边看边下结论 |
| 假设 | 按「先验概率 × 验证成本」排 2-3 个考点假设，写明各自预期现象 | 只有一个假设 |
| 最小验证 | 只做能**证伪**至少一个假设的实验，一次改一个变量 | 跑一遍全量扫描看看 |
| 收敛 | 命中就追到 flag；全部排除就回第 1 步换观察层（视觉 / 编码 / 结构 / 语义） | 只加 `--deep` 和算力硬扫 |

**陌生题三问**：① 出题人想考哪个知识点？② 该知识点的标准弱点是什么？③ 哪个最小实验能验证它？

### 解题信条（复现 3 次以上才写进来）

1. **Web 题先定位「可控输入 → 输出 / 执行」的数据流，突破口几乎总在出题人故意留下的不自然处** —— 不可达分支、拼接位置、原样回显点、异常严格的过滤；而不是先跑扫描器或逐个撞 payload。经 44 题验证：`cases/20261112-web-fishjoy.md`（不可达分支）、`cases/20261112-web-php-inject.md`（单引号拼接位置）、`cases/20261112-web-ssti.md`（回显点 + 强过滤）、`cases/20261112-web-upload-pht.md`（注释伪代码 + 空响应 flag.php + 默认页障眼）、`cases/20261112-web-warmup-lfi.md`（校验串≠包含串）、`cases/20261112-web-easysql-inject.md`（报错即语句形状图）、`cases/20261112-web-include-filter.md`（执行≠可见）、`cases/20261112-web-exec-ping.md`（ping 分隔符）、`cases/20261112-web-havefun-comment.md`（注释里的诱饵 flag）、`cases/20261112-web-lovesql-union.md`（万能密码只回第一行）、`cases/20261112-web-stack-handler.md`（select 被禁）、`cases/20261112-web-cmd-bypass-ping.md`（顺序正则）、`cases/20261112-web-easysql-expr.md`（返回值≠输入）、`cases/20261112-web-unicorn-unicode-num.md`（长度限制的单位）、`cases/20261112-web-secretfile-filter.md`（黑名单只覆盖经典串）、`cases/20261112-web-knife-eval.md`（页面印着接口）、`cases/20261112-web-babysql-doublewrite.md`（报错残留反推过滤词）、`cases/20261112-web-upload-getimagesize.md`（三层校验文案）、`cases/20261112-web-backupfile-bak.md`（三步各自安全串起来漏）、`cases/20261112-web-actf-upload-phtml.md`（前端校验）、`cases/20261112-web-geek-php-unserialize.md`（唤醒函数依赖反序列化成功）、`cases/20261112-web-leak-two-parts.md`（半截 flag）、`cases/20261112-web-tornado-ssti.md`（提示链缺一环）、`cases/20261112-web-buyflag-cookie-money.md`（无输出≠拦截）、`cases/20261112-web-piapiapia-escape.md`（过滤变长撑破序列化）、`cases/20261112-web-hardsql-error.md`（黑名单逐个换函数）、`cases/20261112-web-easyphp-errorhandler.md`（主动造错读全局）、`cases/20261112-web-kookie-cookie.md`（明文身份）、`cases/20261112-web-hackworld-boolblind.md`（两种文案=两条通道）、`cases/20261112-web-hadabadday-lfi.md`（检测词与路径解耦）、`cases/20261112-web-htaccess-upload.md`（改解析规则而非后缀）、`cases/20261112-web-shrine-noparen.md`（删括号不删能力）、`cases/20261112-web-errorflask-debug.md`（调试页即源码）、`cases/20261112-web-unserializeone-pop.md`（__call 参数多套一层）、`cases/20261112-web-fakexml-xxe.md`（Content-Type 是开关）、`cases/20261112-web-areuserialz-type.md`（两处比较口径不一致）、`cases/20261112-web-twicesqli-second.md`（存时转义用时复活）、`cases/20261112-web-ezbypass-double.md`（函数在非预期类型上的返回值）、`cases/20261112-web-include-iconv.md`（换编码器不换能力）、`cases/20261112-web-babysqli-union.md`（三种错误文案三种含义）、`cases/20261112-web-nizhuansiwei-chain.md`（三段伪协议串联）、`cases/20261112-web-gamev4-encoded.md`（键名就是说明书）。

2. **「可控输入被拼进解释器字符串」是 Web 注入题的统一原语** —— 突破口是闭合/分隔/换通道改变语义，不是找更多 payload。SQL 里是 `闭合引号+恒真+注释`、include 里是 `换一条当文本读的通道(php://filter)`、shell 里是 `分隔符追加第二条命令`。经 3 题验证：`cases/20261112-web-easysql-inject.md`（SQL）、`cases/20261112-web-include-filter.md`（include）、`cases/20261112-web-exec-ping.md`（shell）。

3. **过滤词表画的是「提交串的形状」，不是「能做什么」的边界** —— 被拦时别去找绕 WAF 字典，而要问「有没有一条语义等价、形状却不匹配的写法」：让被拦字符来自运行时对象（SSTI）、换不依赖 `select` 的读取接口（`HANDLER`）、把尾字符提前破坏 `f.*l.*a.*g` 顺序（拆词 + `$IFS`）、或改解释器自身的语义（`PIPES_AS_CONCAT` 让 `||` 变字符串拼接）。经 4 题验证：`cases/20261112-web-ssti.md`、`cases/20261112-web-stack-handler.md`、`cases/20261112-web-cmd-bypass-ping.md`、`cases/20261112-web-easysql-expr.md`。配套陷阱：**探针自己必须先满足已知过滤**（带空格的探针会先被空格规则拦掉，造成「没漏洞」的假象）。


4. **「工具缺失」和「思路缺失」必须分开记账** —— 想跳过一题时先问：这是 60 秒能补的环境缺口（unrar / Rabbit / 电码表 / 求解器），还是 30 分钟都补不上的能力缺口？前者绝不跳过。一次 20 题里标了 10 题「跳过」，其中 7 题真实原因是环境里没有对应工具 —— 那是记账错误，不是不会做。经验：`cases/20261112-misc-tool-gap.md`。

5. **「做题」和「沉淀」必须是同一个事务，不是两件事** —— 判据很简单：这一轮结束后 `git diff` 有没有变化？没有，就等于没做。无人值守时最容易犯的错是把「交上去 14 个 flag」当成结果，而技能库一行未动 —— flag 归平台，只有写进 `cases/` 的那三行（信号 / 突破口 / 陷阱）才归自己。机制：`done` 时带 `--note`，`wrap` 时自动调 `auto_harvest.sh` 落盘并自检（见下节）。经 2 轮 20 题验证：第一轮 20 题零沉淀，第二轮 14 题靠人工补录才补上。

完整方法论、归约表、认知陷阱与假设优先级：

@references/reasoning.md

## 三、学习闭环（每道题必做）

这是「不断做题、学会各类解题思路」的落地，比工具更重要：

1. 解题时按 `assets/case_template.md` 记录，重点写**信号 → 假设 → 排除依据 → 突破口 → 弯路**，不贴工具输出。
2. 记录落到 `cases/YYYYMMDD-<题名>.md`；`cases/20261112-crypto-smoke.md` 是第一条范例。
3. 出现新的推理模式 → 追加到 `references/playbook.md`；推翻了旧认知 → 就地修正该条并标注来源。
4. 同类模式复现 3 次以上 → 提炼成「解题信条」写回本文件，并推进版本号。

思路库与条目格式：

@references/playbook.md

CTF2 平台自动刷的配额、认证与连做节奏：

@references/ctf2-platform.md

**回复用户时必须体现推理**：看到了哪些信号、假设与排序依据、每个实验排除或确认了什么、突破口怎么推出来的、本次沉淀了哪一条。只报 flag 不算完成。

### 无人值守闭环（定时任务 / 批量刷题）

自动刷题最大的坑不是解不出题，是**跑完了技能库没变**。所以把「记录 → 投递 → 导入 → 自检」做成一条命令链，而不是靠事后回忆补录：

| 环节 | 谁做 | 命令 / 位置 |
|---|---|---|
| ① 每题落一行 | 任务侧 `done` 带 `--note` | `run.py done <fid> --note "信号\|突破口\|陷阱"` → `~/ctf/harvest.jsonl` |
| ② 中途投递 | 任务侧 `sync` | `run.py sync` 每 5 题一次（异常退出不丢经验） |
| ③ 收尾投递 | 任务侧 `wrap` | `run.py wrap` → 技能库同级 `_harvest/YYYYMMDD.jsonl` |
| ④ 导入 + 自检 | 技能库 `auto_harvest.sh` | `bash scripts/auto_harvest.sh`（扫同级 `_harvest/*.jsonl`，导入后归档 `.done/`） |
| ⑤ 回传资料库 | 任务侧 `pack` | `run.py pack` 重打包并覆盖资料库同一 node |
| ⑥ 复核推理链 | 人 | 自动条目只有信号/突破口/陷阱，「为什么这样想」必须人工补 |

要点：

- `sync` 与 `wrap` 都走同一个 `_sync_core`，区别只是 `sync` 不打印战报、`wrap` 后接 `pack`；`harvest.py` 按 `fid` 去重，所以重复 sync 不会重复写。
- `--note` 三段用 `|` 分隔，**跳过也要记**（跳过原因本身就是最有价值的条目：工具缺口 / 思路缺口）。
- `auto_harvest.sh` 导入前备份 `playbook.md` + `SKILL.md`，失败自动回滚，并按 `fid` 去重（`.harvest_index.json`），重复扫同一批不会重复写。
- 自检口径：`cases ≥ 59`、`playbook 条目 ≥ 64`、`SKILL.md` 计数与实际一致；不一致会就地修正并在输出里 `WARN`。
- 若任务环境里找不到技能库，`wrap` 会打印 `WRAP nostore` 并把经验包按 `fid|cat|diff|name|signal|key|trap` 逐行吐出，粘贴回主会话再导入即可 —— 通道可以退化，记录不能丢。

## 四、工具层（只是验证手段）

`$SKILL` 指本技能安装目录（即 `SKILL.md` 所在目录），不同设备路径不同，请勿写死。49 个 Python 脚本平铺在 `$SKILL/scripts/`，彼此可直接 import，**执行前先 `cd "$SKILL/scripts"`**。

> 下表是**假设的验证候选**，不是「逐个试」的清单。先有假设，再来查这一行。

| 题目特征 | 执行命令 |
|---|---|
| 一串乱码 / base64 / 多层编码 | `python "$SKILL/scripts/run_crypto.py" "<字符串>"` |
| 纯字母替换，疑似凯撒或维吉尼亚 | `python "$SKILL/scripts/classical.py" "<密文>"` |
| 给出 N / E / C 三个大整数 | `python "$SKILL/scripts/rsa_attacks.py" <N> <E> <C>` |
| 给出 624 个随机数，要求预测下一个 | `python "$SKILL/scripts/mt19937.py" predict <624 个数>` |
| 32/40/64 位十六进制，不确定是哪种哈希 | `python "$SKILL/scripts/hashid.py" <hash>` |
| 一个二进制或磁盘镜像，不知道里面有什么 | `python "$SKILL/scripts/carve.py" <文件> -o out/` |
| 提供 pcap / pcapng 流量包 | `python "$SKILL/scripts/pcap_analyze.py" <文件>` |
| 提供 PDF 文件 | `python "$SKILL/scripts/pdf_analyze.py" <文件>` |
| 提供 exe / elf / so 二进制 | `python "$SKILL/scripts/elf_pe.py" <文件> --strings` |
| 有栈溢出，需要找 ROP gadget | `objdump -d <bin> > d.txt` 后接 `python "$SKILL/scripts/rop_helper.py" < d.txt` |
| 图片（png/jpg/bmp/gif），怀疑藏了东西 | `python "$SKILL/scripts/run_stego.py" <图片>` |
| 图片扫不出结果 | 同上加 `--deep`（扫 bit0-7 + 抽样 + 列优先，慢但覆盖广） |
| 音频 wav，怀疑频谱藏字 | `python "$SKILL/scripts/lsb_audio.py" <wav> --spectrogram out.png` |
| PNG 是索引色（color type 3） | `python "$SKILL/scripts/palette_lsb.py" <png>` |
| ZIP 要密码 | 先 `zip_diag.py` 判真伪，真加密再 `zip_real_crack.py` |
| 两张图找不同 / 白底图看不出内容 | `python "$SKILL/scripts/_vis_enhance.py" <图1> [图2]` |
| 杂项，完全没有思路 | `python "$SKILL/scripts/misc_auto.py" <文件>` |
| 前端 JS 有 `_0xXXXX` 混淆 / 隐藏 alert / 不可达条件 | `python "$SKILL/scripts/web_obf_decode.py" --js <文件>` |
| 单个混淆串，已知密钥或想试密钥 | `python "$SKILL/scripts/web_obf_decode.py" --b64 "<串>" --key "<密钥>"` |
| PHP 源码把可控值拼进单引号、写入 php 文件并回显文件名 | `python "$SKILL/scripts/web_php_inject.py" --url <URL> --cmd "<命令>"` |
| 只想知道哪种逃逸模板能成立 | `python "$SKILL/scripts/web_php_inject.py" --url <URL> --probe` |
| 输入被回显、`{{7*7}}` 变 49、有字符/关键词黑名单 | `python "$SKILL/scripts/web_ssti_bypass.py" --url <URL> --probe` |
| 已确认 SSTI，要读文件 / 执行命令 / 看环境变量 | `python "$SKILL/scripts/web_ssti_bypass.py" --url <URL> --read /flag`（或 `--cmd` / `--environ` / `--listdir`） |
| 上传页提示「不要 PHP 文件」/ 有后缀黑名单，想知道哪个后缀能被执行 | `python "$SKILL/scripts/web_upload_bypass.py" --url <上传页URL> --probe` |
| 已找到可执行后缀，要读文件 / 执行命令 | `python "$SKILL/scripts/web_upload_bypass.py" --url <URL> --read /var/www/html/flag.php`（或 `--cmd`、`--suffix .pht`） |
| PHP 白名单包含：源码里 `checkFile` 截断/解码后比对、`include` 用原始串 | `python "$SKILL/scripts/web_lfi_whitelist.py" --url <source.php> --target <flag文件名>` |
| 只想先本地复刻白名单判定、不发靶机请求 | `python "$SKILL/scripts/web_lfi_whitelist.py" --url <source.php> --check-only` |
| 登录框、单引号报 SQL 语法错（字符型注入） | `python "$SKILL/scripts/web_classic_inject.py" --url <check.php> --mode sqli --param username` |
| `?file=xxx` 包含后只 echo 提示、flag 不显示 | `python "$SKILL/scripts/web_classic_inject.py" --url <URL> --mode filter --param file --resource flag.php` |
| ping / 命令执行输入框，`<pre>` 有回显 | `python "$SKILL/scripts/web_classic_inject.py" --url <URL> --mode cmd --param target --cmd "cat /flag"` |
| 万能密码只回第一行、flag 在别的表/行 | `python "$SKILL/scripts/web_sqli_union.py" --url <check.php> --param username --extra password=x` |
| 只定列数与回显位、不爆数据 | `python "$SKILL/scripts/web_sqli_union.py" --url <check.php> --probe-only` |
| 堆叠可用但 `select`/`.` 被黑名单拦 | `python "$SKILL/scripts/web_sqli_stack.py" --url <URL> --param inject --probe` 再直接跑 auto（SHOW + HANDLER） |
| 输入被拼成 `select <expr>||flag` 的表达式列表 | `python "$SKILL/scripts/web_sqli_stack.py" --url <URL> --param query --method POST --expr '*,1'` |
| 命令注入回 `fxck your space!` / `fxck your flag!` | `python "$SKILL/scripts/web_cmd_bypass.py" --url <URL> --param ip --probe` 再直接跑 auto（拆词 + `$IFS`） |

完整参数与各脚本行为细节：

@references/usage.md

**环境**：Python 3.9+；隐写类需 `pip install pillow numpy`，`angr_template.py` 可选装 angr，`zip_real_crack.py` 需 bkcrack。未装依赖时脚本会明确报错，不会静默失败。

**自检**：`selftest_crypto.py` / `selftest_forensic.py` / `selftest_re.py`，隐写类 `test_stego.py` / `test_flagre.py` / `test_forensic.py` / `test_misc.py`，输出含 `ALL PASS` 即正常。

**工具使用原则**：命中 flag 的脚本用 `os._exit(0)` 立即退出，是设计行为；不改动 `scripts/` 下原有脚本，需要新逻辑就新建文件。

## 五、待完善

- **思维层**：playbook 已有 1674 条已验证模式，分三批积累：① Web/MISC/RE 期 52 条（pcap 乱序重组、EXIF 扩展标签 UTF-16、尾部容器与伪加密、四位 PIN 爆破、Office 即 zip、壳题先脱、异或三形态、注册码两形态、私钥解 TLS、0-1 串迷宫、多处字符替换）；② 定时任务期 13 条（RSA 先清点参数、古典密码是链、IC 判单表但短文本别信、单表替换的长度下限、残缺 MD5 爆明文、等长异或、注入先问能不能读文件、union 用 id=0、上传先判校验层级、爆破瓶颈在进程启动、LFI 四步顺序、工具缺口≠思路缺口）；③ 闭环期 1 条（**沉淀与做题是同一事务**：`done --note` 记三行 → `wrap` 投递 → `auto_harvest.sh` 导入自检，判据是本轮 `git diff` 是否非空）。信条 #1 累计 78 题、#2 三题复现、#3 五题复现、#4 新立（工具缺口记账）、#5 新立（没落盘的题等于没做，2 轮 20 题复现：第一轮零沉淀、第二轮 14 题人工补录）。
- **工具层**：49 个解题 Python 脚本 + `ctf2_runner.py`（无人值守执行器）+ `sandbox_bootstrap.sh`（环境引导）+ `auto_harvest.sh`（经验回写，1.4.0 新增）。本轮新增 4 个，全部针对「上一次被记为跳过」的原因，而非新增题型：`sandbox_bootstrap.sh`（新沙箱 60 秒补齐 unrar/7z/upx/pycryptodome/crypto-js —— 一次解决 RAR 与 Rabbit 两类跳过）、`rsa_extra.py`（dp 泄露 / 小 e 开方 / p q e / p+q 与 (p±1)(q±1) 四形态 + factordb 兜底）、`crypto_chain.py`（morse→hex 链 / 等长异或 / 残缺 MD5 掩码 / Rabbit / IC / 退火单表替换）、`web_login_brute.py`（自动判命中的口令爆破，实测 10⁴ 用 1.2 秒）。**判断工具该不该写的新标准：它在「上次跳过清单」里出现过吗？** 出现就写，没出现就等第二次遇到。PWN、Crypto 进阶（LLL / ECC / Coppersmith）、内存取证仍未覆盖。**1.4.0 的核心变化是把「沉淀」从人工动作变成命令链**：`harvest.py`（导入）+ `auto_harvest.sh`（扫箱、备份、回滚、自检、归档），任何一次刷题都必须以 `wrap` 收尾。
- **怎么加**：新脚本放 `scripts/` 平铺 + 路由表加行 + `usage.md` 补参数；新思路写 `references/`；每道新题写 `cases/`；改完立即生效。
- 直接编辑本技能目录下的文件即可，无需重装。

## 适用范围

仅用于本人参与或已获授权的 CTF 竞赛、靶场练习与自有文件分析。本技能只做本地文件与数据流的解析，不包含任何主动攻击线上服务的模块，不对未授权目标使用。
