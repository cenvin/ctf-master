# 2026-11-12 Web · Apache 默认页 + substr 密码反推 + 上传黑名单绕过

> 按 `assets/case_template.md` 记录。重点写「怎么想到的」，不贴工具输出。

## 题目

- 来源 / 题型 / 难度：DASCTF CTF2 · Web（第 4 题，靶场 URL 略）/ 中等
- 附件与题面：无附件，只给一个 URL。首屏是纯净版 **Apache2 Ubuntu Default Page**（2014 版），`Server: openresty`、`Last-Modified: 2018-08-07`、无 Cookie。

## 信号清单

1. 首页是**未改一字的 Apache 默认页**，但外层反代是 openresty —— 说明真正应用不在 `/`，这是「找入口」型题，不是直接给源码/回显点（与前 3 题都不同）。
2. 路径探测（404 基准 `329 B` 用于区分真伪）：`/index.php`（200，登录页）、`/phpinfo.php`（200，81 KB）、`/flag.php`（200 但**空响应**）、`/fllllllllll1ag.php`（后由 `$next` 给出）存在；`.git`/备份/`robots`/`server-info` 全 404，`.htaccess`/`server-status`/`/icons/` 403。
3. `/index.php` 的 `<h1>` 里有一整段被注释的**伪代码**：6 条 `substr($password, ...) === '<5~7位十六进制>'` 嵌套判断，末尾 `echo $next;`。密码输入框还是 `disabled`。
4. `phpinfo.php`：PHP **5.5.9** / Apache **2.4.7 (Ubuntu)** / `Server API: Apache 2.0 Handler`（mod_php）、`DOCUMENT_ROOT=/var/www/html`、`open_basedir` 空、`disable_functions` 只禁 `pcntl_*`（`system` 可用）、`sendmail_path=/usr/sbin/sendmail`。
5. 上传页 `/fllllllllll1ag.php`：字段 `file`，标题「不要PHP文件！」。上传成功会回显落盘绝对路径 `/var/www/html/uploads/<md5>.<ext>`；被拦时回显不同文案（「不要PHP文件！」/「还想骗我？」）—— **响应文案是免费的 oracle**。

## 假设与排序

| 序 | 假设 | 依据 | 预期看到什么 | 验证成本 |
|---|---|---|---|---|
| 1 | 注释伪代码是「约束反推」题，不是注入 | 6 条切片各给 5~7 位片段、`===` 严格比较、长度线索 | 能唯一解出 password，POST 后回显 `$next` | 极低（本地算） |
| 2 | 上传是后缀黑名单，存在漏网可执行后缀 | 「不要PHP文件！」+ mod_php（Apache 用 `FilesMatch` 认 `php/php3/php4/php5/pht/phtml`） | 黑名单拦 `php*`，但某个 `pht` 类后缀可上传且被执行 | 低 |
| 3 | flag 在 `/flag.php` 变量里，需读源码 | 200 但空响应 = 只赋值不 echo | `file_get_contents` 能看到 `$flag` | 低（需先 RCE） |
| 4 | 直接 SQLi / 弱口令 / 扫大字典 | 常规 Web 直觉 | 无 | 高，且信号不支持 → 排除 |

## 验证过程

| 实验 | 结果 | 排除或确认了什么 |
|---|---|---|
| 404 基准 + 批量探 30 个路径 | 只 4 个真 200；404 大小差异 = Apache 把请求路径回显进错误页 | 找到入口，排除 `.git`/备份泄露；避免把「404 长度不同」误判成存在 |
| 读 `/index.php` 全文 | 拿到 6 条 `substr` 约束 | 确认 H1，题目是反推不是注入 |
| 本地反推：`substr(s,5,-22)` 长度恒 5 → `len(s)=32` | 6 个片段在 0..32 上**无重叠且刚好铺满** | 唯一解 `409e27ea33842edd5c7f112b68d27f2a`，6 条全 OK |
| POST 该 password | 页面回显 `fllllllllll1ag.php` | 确认 H1，拿到第二关入口 |
| 上传纯文本 `.txt` / `.php` 对照 | `.txt`→「还想骗我？」、`.php`→「不要PHP文件！」 | 有**内容校验 + 后缀黑名单**两层；`.php` 先被后缀层拦 |
| 合法 1x1 GIF + 19 种后缀矩阵 | 拦 `php/php3/php5/phtml/xxx.php/.`（末后缀、大小写敏感）；`pHp/PHP/php.jpg/pht` 等放行 | 黑名单边界画全：`pHp` 大小写在黑名单外，`php.jpg` 末后缀是 jpg |
| 图片马（GIF 头 + `<?php echo MARK;?>`）批量上传后访问 | **第一次判据用 `MARK in body`，11 个后缀全报「已执行」** | 判据无区分度 → 误报（见弯路） |
| 改用「响应含 `<?php` 原文 = 静态，否则含 MARK = 执行」 | 只有 `.pht`/`.jpg.pht` 真执行（24~25 B），`pHp`/`php.jpg`/`pht5` 全静态（43 B），`.phps` 403 | **确认 H2**：apache 认 `.pht`、黑名单没列它 |
| `.pht` 上传读取型 shell | 读到 `/var/www/html/flag.php` 源码里的 `$flag` | 确认 H3，拿到 flag |
| GET `fi1eRead1.php`（目录列表里看到的） | 直接吐同一个 flag | 存在更短备用路径，如实记录，不夸大 getshell 是唯一解 |

## 突破口

> 真正打开局面的是两个「反推」，都不是撞 payload。

1. **从切片长度反推字符串长度**。`substr(s, 5, -22) === '7ea33'` 是 5 个字符，而 PHP 负 length 表示截到 `len-22`，故 `len-22-5 = 5` → **`len = 32`**。有了总长，其余 5 条里的负偏移全部变成确定的正索引（`substr(s,-32,-27)`→`s[0:5]`、`-17,-12`→`s[15:20]`…），六段互不重叠且恰好铺满 `[0,32)`，拼起来就是答案。这里的关键不是「算得快」，而是**意识到出题人给的约束是完备的**——六条切片覆盖全部 32 位，不需要猜任何字符。
2. **把黑名单和解析器当成两个不同的集合**。黑名单管「文件名字符串」（大小写敏感、精确匹配末后缀），Apache 的 `FilesMatch ".+\.ph(p[345]?|t|tml)$"` 管「由谁执行」。出题人列了 `php/php3/php5/phtml` 却**漏了 `pht`** —— 这个差集就是 getshell 点。所以动作是「同一份图片马 + 变后缀」一次测绘，同时拿到拦截表和可执行表，而不是逐个撞常见马。

## 弯路

- **探针判据无区分度（最值得记）**：验证「文件是否被执行」时，标记串 `CTFPROBE_OK_44` 同时存在于「执行后的输出」和「静态返回的文件原文」里，用 `MARK in body` 会把所有静态返回全误报成成功（11/13 亮灯）。改用**状态互斥判据**：响应里含 `<?php` 原文 → 一定没执行；否则含 MARK → 执行。教训：**验证实验必须能区分「命中」和「未命中」两种状态**，只检查「有没有出现」不够。
- **用 200 和长度判存在会翻车**：404 页把请求 URL 回显进正文，导致 30 个 404 大小从 312 到 330 不等；先用一条不存在的路径取 404 基准，再看差异，才没把噪声当信号。
- 上传成功响应用的是 `<h3>` 而非拦截时的 `<h2>`，第一版正则取不到「上传成功 + 落盘路径」，得读全文才拿到 md5 名；**服务端会重命名，但把路径回显了**，这属于该当场用上的降噪点。
- PHP 图片马里 `echo '\n'` 用单引号不解析换行（输出字面的 `\n`），是可读性瑕疵，已在新脚本里改成双引号。

## Flag 与复现

- flag：`CTF2{4ac0d618-a35d-41c7-8ec9-1183ce4f7959}`
- 最小复现：
  1. `POST /index.php` `password=409e27ea33842edd5c7f112b68d27f2a` → `fllllllllll1ag.php`
  2. `POST /fllllllllll1ag.php` 上传 `GIF89a...<?php echo file_get_contents('/var/www/html/flag.php');?>`，文件名 `x.pht`
  3. `GET /uploads/<回显的md5>.pht`
  4. 或更短：`GET /fi1eRead1.php`
- 藏在哪一层 / 考点：`flag.php` 的源码变量里（只赋值不 echo）+ Apache mod_php 后缀解析与黑名单的差集 + 字符串约束完备性。

## 沉淀

- 新增 `playbook.md` 第 5 条「黑名单 vs 解析器的后缀差 · Web/上传」与「完备约束反推 · Crypto/Web」（本例两模式合并记一条主模式，约束反推单列半条）。
- 新增 `reasoning.md` 认知陷阱「探针无区分度」与优先级「首页是默认页/障眼法」「上传题先画两集合」。
- **是否达复现 3 次**：本题是文件上传初见 1 次，不升信条；但信条 #1「Web 先定位可控输入→输出/执行的数据流、突破口在不自然处」再获 1 次验证（不自然处 = 注释伪代码 + 空响应 flag.php + 默认页障眼），累计 4 题，补进信条佐证列表。
- 工具层新增 `scripts/web_upload_bypass.py`（第 38 个脚本），真实靶场 `--probe` / `--read` 复测通过。
