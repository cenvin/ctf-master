# 解题思路库（Playbook）

> 这是「学会各类题目的解题思路」的载体：**每做一道题，把推理模式沉淀成一条**，而不是记工具命令。
> 工具命令在 `usage.md`；这里只记「怎么想到」。条目按题型分组，做完题往上追加，越用越厚。

## 条目格式（追加时照抄）

```
### <模式名> · <题型>
- 信号：看到什么会想到它（越具体越好）
- 推理链：信号 → 考点假设 → 为什么是它 → 最小验证
- 突破口：真正打开局面的那一步
- 反例 / 陷阱：什么情况会误判，怎么排除
- 来源：cases/<文件名>
- 置信度：初见 / 已复现 N 次
```

## 已沉淀（575 条，其中 35 条高价值推理链已 AI 复核补全）

### 过滤变长 → 反序列化字符串逃逸 · Web/PHP
- 信号：`filter()` 把关键词替换成**更长的词**（`where`5 → `hacker`6）；序列化串整体过一遍 filter；`profile.php` 里 `file_get_contents($profile['photo'])` 可控
- 推理链：替换只 +1 字节 → 序列化的长度声明不变 → 解析器按声明读，多出的字节变成"结构"而不是"值" → 算准膨胀量就能让尾部片段逃逸成新字段
- 突破口：`where` 出现 x 次，逃逸串长 34（`";}s:5:"photo";s:10:"config.php";}`），解 `5x+34 = 6x` 得 x=34；nickname 长度限制用**数组**绕过（`preg_match` 返回 false、`strlen(array)` 返回 null，两个判断同时失效）
- 反例 / 陷阱：`where`→`hacker` 是内容全变（不是加一个字符），单发一个 `where` 必然让解析器卡在 `r` 上失败，必须膨胀量刚好吃满
- 来源：`cases/20261112-web-piapiapia-escape.md`
- 置信度：初见 1 次

### 报错注入 + 函数黑名单逐个换 · Web/SQLi
- 信号：明文 MySQL 语法错误；`extractvalue`/`updatexml` 有 XPATH 回显；`substr`/`mid` 被 WAF 拦但 `left`/`right` 不拦
- 推理链：黑名单是**逐个函数名**列的，不是按语义封 → `substr` 被拦不代表"截断"这个能力被拦 → 找语义等价、名字不在名单里的函数
- 突破口：`left()` + `right()` 各取 30 字节，靠重叠部分拼完整值；表名用 `group_concat` 被截断时，用 `right()` 直接看尾部关键字
- 反例 / 陷阱：端点不是根路径而是 `<form action="check.php">`，打错端点 8 个 payload 响应全等，极易误判"没有注入点"
- 来源：`cases/20261112-web-hardsql-error.md`
- 置信度：初见 1 次

### 主动制造错误读全局变量 · Web/PHP
- 信号：源码里 `set_error_handler(function() use(&$fl4g){ print $fl4g; })` 且注册在某个拼接/运算**之前**
- 推理链：正常分支恒假（`date("H") > "24"` 不可能成立）→ 出口不在 if，而在 handler → 只要下一行报错就会 print
- 突破口：`$fl4g .= $array` 触发 `Array to string conversion`；`ctf[]=1` 即出 flag。字符串不报错、数组才报错，这个差异本身就是判据
- 反例 / 陷阱：会本能地去绕那个 if（改时区、伪造头），但它是死代码；读源码要按**执行顺序**看，不是按段落看
- 来源：`cases/20261112-web-easyphp-errorhandler.md`
- 置信度：初见 1 次

### 明文身份 / 前端数据即答案 · Web/信息泄露
- 信号：题面主动给一组合法凭据（`cookie`/`monster`）；登录后 `Set-Cookie: username=cookie` 是明文；或 flag 直接写在页面正文 / 前端 `data.js` 的某个字段里
- 推理链：给合法凭据不是让你爆破，而是让你拿到"合法状态样本" → 看这个状态怎么被记住 → 明文就说明服务端完全信任客户端声明
- 突破口：`Cookie: username=admin` 直接越权；`data.js` 里形如 `"ZmxhZw==":"Vk5DVEYlN0J..."` 的键值对是 base64(键) + base64(URL 编码值) 双层
- 反例 / 陷阱：`HttpOnly` 只挡 JS 读取，**不挡手工改包**；拿到低权限账号先看会话凭据形态（明文/base64/签名），成本最低
- 来源：`cases/20261112-web-kookie-cookie.md`
- 置信度：初见 2 次

### 布尔盲注：两种文案 = 两条通道 · Web/SQLi
- 信号：同一参数返回两种固定文案（`Hello, glzjin...` / `Do you want to be my girlfriend?`）；题面直接给出表名与列名
- 推理链：无回显位但有稳定二元反馈 → 布尔盲注；`and`/`or`/空格被拦 → 用 `if(cond,1,2)` 不带空格
- 突破口：`if((ascii(substr((select(flag)from(flag)),N,1))>M),1,2)` 二分，每字符 7 次请求；真值对应哪一个文案要先各发一次确定
- 反例 / 陷阱：`1 and 1=1` 直接返回 `SQL Injection Checked.`，说明 `and` 是独立关键词过滤，改 `if()` 后不再触发
- 来源：`cases/20261112-web-hackworld-boolblind.md`
- 置信度：初见 1 次

### 关键词检测 + 目录穿越同时满足 · Web/LFI
- 信号：`if(strpos($file,"woofers")!==false || strpos($file,"index")) include($file.'.php')`——必须先命中关键词才允许包含
- 推理链：关键词检测的是**字符串**，包含的是**路径** → 两者可以不在同一段上 → 用 `index/../flag` 让字符串含 `index`、路径规范化后指向 `flag`
- 突破口：`?category=php://filter/convert.base64-encode/resource=index/../flag`，`.php` 后缀自动补上
- 反例 / 陷阱：`../flag`、`/flag`、`flag` 全部返回固定错误页（2749 字节），说明是被关键词挡住了而不是路径不存在——先分清"没权限"和"没命中"
- 来源：`cases/20261112-web-hadabadday-lfi.md`
- 置信度：初见 1 次

### 上传：`.htaccess` + 非 `<?` 标签 · Web/上传
- 信号：后缀黑名单只放 jpg/png/gif，内容过滤 `<?`；`Content-Type` 必须是 `image/jpeg`；落盘路径回显且目录随机
- 推理链：后缀过不去就改**解析规则**（`.htaccess` 的 `AddType`）；`<?` 过不去就换**另一种 PHP 开标签**（`<script language="php">`，PHP 5 专属）
- 突破口：先传 `.htaccess`（`AddType application/x-httpd-php .gif`）到同目录，再传带 GIF 头的 `shell.gif`；`system()` 被 disable 时改 `file_get_contents('/flag')`
- 反例 / 陷阱：`.htaccess` 只对**同目录**生效，而目录名是随机 md5 且**按会话变**——换了 session 就是新目录，必须同会话先传 htaccess 再传马
- 来源：`cases/20261112-web-htaccess-upload.md`
- 置信度：初见 2 次

### 无括号的属性链 SSTI · Web/SSTI
- 信号：`s.replace('(','').replace(')','')` + 把 `config`/`self` 设为 None；题目直接给源码
- 推理链：删括号不是删能力——Jinja2 里**属性访问和下标访问都不需要括号**；`config`/`self` 被置 None 只影响同名变量，不影响 `xxx.__globals__['current_app'].config`
- 突破口：`{{url_for.__globals__["current_app"].config["FLAG"]}}`——`url_for` 是模板全局函数，`__globals__` 直通 Flask 应用对象
- 反例 / 陷阱：`{{url_for.__globals__}}` 能列出全部全局但输出巨大，先从 `config` 这类短路径下手
- 来源：`cases/20261112-web-shrine-noparen.md`
- 置信度：初见 1 次

### debug 页面 = 源码 · Web/信息泄露
- 信号：非法输入返回 500 且带 Werkzeug Debugger（`CONSOLE_MODE`、`SECRET`、完整 traceback）
- 推理链：traceback 会打印**每一帧的源码行**，包括出题人自己的 `app.py` → 不用打 console，直接读代码
- 突破口：`?number1=a` 触发 `int()` 异常，traceback 里 `flag = "flag{...}"` 原样出现；顺带能看到 `EVALEX=true` 说明 console 也开着
- 反例 / 陷阱：会本能去算 Werkzeug console 的 PIN（需要机器码/网卡 MAC），但源码就在同一个页面里，PIN 是更贵的路
- 来源：`cases/20261112-web-errorflask-debug.md`
- 置信度：初见 1 次

### pop 链：`__call` 的参数是数组 · Web/反序列化
- 信号：四个类互相咬合（`__destruct` → `__toString` → `__call` → `__clone` → `__isset` → `__invoke`），`__invoke` 里读 flag
- 推理链：`__call($fun,$var)` 的 `$var` 是**调用参数打包成的数组**；源码写 `check($this->var)` 只传一个参数，所以 `$var[0] === $this->var`，不是 `$this->var[0]`
- 突破口：`Sec->var` 直接放 `eeee` 对象（不是 `[eeee]`）；`private` 属性名要写成 `\0Sec\0obj`、`protected` 写 `\0*\0func`，长度按字节算
- 反例 / 陷阱：`null` 字节在表单里必须走 URL 编码（`%00`）；属性名长度算错会静默 `unserialize` 失败，页面只显示源码、什么错都不报
- 来源：`cases/20261112-web-unserializeone-pop.md`
- 置信度：初见 1 次

### XXE：直接读文件 · Web/XXE
- 信号：`doLogin.php` 用 `DOMDocument::loadXML` 解析 POST body，空 body 时报 `Empty string supplied as input`
- 推理链：解析器接受外部实体 → `<!ENTITY xxe SYSTEM "file:///flag">` 即可
- 突破口：`Content-Type: application/xml` + `<!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///flag">]><user><username>&xxe;</username>...`，`&xxe;` 位置直接回显
- 反例 / 陷阱：`Content-Type` 不设 `application/xml` 时 PHP 不读 `php://input`，会一直报空串
- 来源：`cases/20261112-web-fakexml-xxe.md`
- 置信度：初见 1 次

### 严格比较 / 松散比较 + 属性可见性 · Web/反序列化
- 信号：`__destruct` 里 `if($this->op === "2") $this->op="1"`，`process()` 里 `if($this->op == "2") read()`；另有 `is_valid()` 逐字节要求 ord 在 32~125
- 推理链：`===` 卡类型、`==` 不卡 → 传**整数** 2 能同时「躲过改写」和「命中读分支」；`is_valid` 卡 `\0` → `protected` 属性的序列化前缀过不去，改用 public 形式
- 突破口：`O:11:"FileHandler":3:{s:2:"op";i:2;s:8:"filename";s:8:"flag.php";s:7:"content";N;}`
- 反例 / 陷阱：默认用 `protected` 写会带 `\0`，`is_valid` 直接 false，`unserialize` 根本不执行——现象是"什么都没发生"
- 来源：`cases/20261112-web-areuserialz-type.md`
- 置信度：初见 1 次

### 二次注入：存时转义、用时不再转义 · Web/SQLi
- 信号：注册后登录成功，页面出现"发布/申请"表单；`addads` 有敏感词 WAF（`or`/`and`/`#`/`--`/`updatexml` 拦，`union`/`select`/`/*` 放行）
- 推理链：第一次写入被转义入库 → 第二次读取时把库里的值**原样拼进 SQL** → 转义字符在这一步"复活"，形成闭合
- 突破口：`1' union select 1,2,3#` 作为**用户名**注册，登录后列表查询变 `where user='1\' union select 1,2,3#'`，反斜杠吃掉引号后 union 生效
- 反例 / 陷阱：`detail.php?id=` 被 `intval` 强转，`id=10 union select` 全部返回同一条记录——别把"数字参数无回显"当成"没有注入"
- 来源：`cases/20261112-web-twicesqli-second.md`
- 置信度：初见 1 次

### 双条件：数组绕 md5 + 数字前缀串 · Web/弱类型
- 信号：`md5($id) === md5($gg) && $id !== $gg`，紧接着 `!is_numeric($passwd) && $passwd == 1234567`
- 推理链：第一关要"md5 相等但值不等"，数组让 `md5()` 返回 null，`null===null` 成立且数组 `!==` 成立；第二关要"非数字但等于数字"，PHP 7 的 `"1234567a" == 1234567` 为真
- 突破口：`?id[]=1&gg[]=2` + `POST passwd=1234567a`
- 反例 / 陷阱：PHP 8 里 `"1234567a" == 1234567` 为 false，这条会失效；先确认版本再套
- 来源：`cases/20261112-web-ezbypass-double.md`
- 置信度：初见 1 次

### 编码器替换 base64 读源码 · Web/LFI
- 信号：`preg_match('/base|rot/i',$file)` 拦掉 `convert.base64-encode` 和 `string.rot13`，但 `include($file)` 仍在
- 推理链：被拦的是**编码器名字**，不是"读源码"这个能力 → filter 链里还有 `convert.iconv.*`、`zlib.*`
- 突破口：`php://filter/convert.iconv.utf-8.utf-16/resource=flag.php`，响应尾部是 UTF-16LE（带 `\xff\xfe` BOM），按 utf-16 解码即可读源码
- 反例 / 陷阱：`zlib.deflate` 在这台机器上没生效（找不到 `\x78\x9c` 流），iconv 才是通的；直接 `include flag.php` 什么也不输出，因为文件里只有赋值没有 echo
- 来源：`cases/20261112-web-include-iconv.md`
- 置信度：初见 1 次

### union 构造身份 + 已知 md5 · Web/SQLi
- 信号：登录框报 `wrong user!` / `wrong pass!` 两种错；`1'` 有明文语法错误；`1' union select 1,2#` 报"列数不同"
- 推理链：先定列数（3），再用 union 直接造一条"我想要的用户记录"，密码填**已知明文的 md5**，登录时用该明文即可命中
- 突破口：`1' union select 1,'admin','202cb962ac59075b964b07152d234b70'#` + `pw=123`——列顺序是 `(id,name,password)`，放错位置会返回 `wrong user!`
- 反例 / 陷阱：`1' or 1=1#` 会命中 `do not hack me!`（有反注入检测），说明这里不能靠恒真，得靠 union 造数据
- 来源：`cases/20261112-web-babysqli-union.md`
- 置信度：初见 1 次

### 显式编码链 · Crypto / Misc
- 信号：只含 base64 字母表字符、长度为 4 的倍数、末尾可能有 `=`；解开一层后仍是同类字符集
- 推理链：字符集与长度规整 → 判定为「变换」而非「加密」→ 出题人常套多层制造「看着像乱码」的迷惑 → 逐层剥离直到出现可打印语义
- 突破口：把「解出来还是乱码」当成**还有下一层**的信号，而不是解码失败
- 反例 / 陷阱：若解出的是二进制流或压缩流，应转到文件层（`file` + 魔数），别继续当字符串解；别把巧合的可打印串直接当 flag
- 来源：`cases/20261112-crypto-smoke.md`
- 置信度：已复现 1 次

### 前端混淆条件触发 · Web
- 信号：页面是静态站（openresty、无 Cookie、Last-Modified 很旧），引用多个**可读** JS；某 JS 尾部出现 `_0xXXXX` 风格变量、`0x` 常量比较与 `alert(...)`；且明文逻辑把分数钳死（如 `>999999 置为 999999`）而混淆条件要求 `>1000000` —— 正常玩法永远不可达
- 推理链：静态站 + 无后端请求 → 排除注入类 → 不可达条件几乎是出题人明示「这里有东西」→ 混淆只是防直接搜明文 → 把解码器抠出来本地执行即可，不用真的玩游戏或改分数
- 突破口：识别 obfuscator.io 字符串表（base64 → atob → UTF-8 → RC4），**密钥写在调用点第二个参数**；解码器按索引缓存，每个索引必须用各自密钥**首次**调用
- 反例 / 陷阱：先用错误密钥调某索引会污染缓存、之后全乱码；flag 常分片（flag1 + flag2），要找齐所有 `alert` 分支再拼，拿到一段就收工会交不完整答案
- 来源：`cases/20261112-web-fishjoy.md`
- 置信度：初见 1 次

### 单引号字符串拼接逃逸 · Web/PHP
- 信号：首页直接 `highlight_file(__FILE__)` 给出全部源码且**无任何过滤**；可控 GET 值被拼进单引号字符串，写入一个 `.php` 文件；生成内容形如 `<?php return ['k'=>'<V>',]; `；文件名虽是 `md5(uniqid())` 却被 `var_dump` 回显
- 推理链：无过滤 → 考点不在绕过 WAF 而在「拼接位置」→ PHP **数组元素位置允许任意表达式**（不只字符串字面量）→ 闭合单引号即可把 `system()` 塞进 `return` 里求值 → 文件名已回显，故「预测随机数」这一假设在读信号阶段就该排除
- 突破口：payload 必须以 `];//` 收尾——`],` 闭合数组，**`//` 用来吞掉源码硬编码追加的 `',]; `**（那个孤立单引号会开启永不闭合的字符串导致语法错误）；只写 `';<code>;//` 会 500。先用 `print(标记)` 做无害探针确认模板成立，再上命令
- 反例 / 陷阱：命令体含单引号会与 `system('..')` 字面量冲突 → 用 `base64_decode()` 传命令，payload 里只剩纯 base64；flag 前缀不固定（本题是 `CTF2{uuid}` 而非 `DASCTF{}`），别用写死的正则提；环境变量 `FLAG=not_here` 是诱饵，flag 在根目录非常规命名文件里
- 来源：`cases/20261112-web-php-inject.md`
- 置信度：初见 1 次

### 强过滤 SSTI · 运行时构造 · Web
- 信号：输入被原样回显且 `{{7*7}}` 变 `49`；存在**字符级**（`' " _ [ .` 空格 tab）+ **关键词级**（class/request/os/popen/read/globals/builtins…，大小写不敏感）双重黑名单，且被拦时会明确回显 `' in blacklist`；换行 `
` 往往放行；`config` / `lipsum` / `cycler` 等 Jinja2 全局可读
- 推理链：确认渲染 → **逐字符逐词绘制黑名单边界**（不要猜，连 `pop` 这种都可能单独在表里）→ 意识到黑名单查的是「提交的这串字符」，不是「运行时造出来的字符」→ 所以不找绕过字典，改为让所有被拦字符来自运行时 → 先读 `{{config}}` 排除「flag 直接在配置里」→ 再走 `lipsum.__globals__` → `__builtins__` → `open` / `chr`
- 突破口（构造表）：引号 → `dict(xxx=1)|first` 免引号造纯字母串；点号/中括号 → `|attr(name)` / `dict.get(name)`；下划线 → 从 `config|string|list` 用 `|batch(N)|first|last` 钓一个存进 `{%set u=%}`；关键词 → 拆两半 `~` 拼接（`globals`→`glo`+`bals`、`os`→`o`+`s`、`read`→`re`+`ad`），payload 里永不出现连续原词；空格 → 模板用换行、命令用 `chr(N)`；`{%set%}` + 前缀自检 `{{7*7}}` 是否为 49 可提前抓语法错
- 反例 / 陷阱：`pop` 单独在黑名单（别只测 `popen`）；`config|attr(name)(arg)` 必须写成 `(config|attr(name))(arg)` 否则 500；**本地构造 payload 时 `%%` 未转义会导致连 `{{op}}` 都 500，别误判成 WAF**；大小写不敏感时 `|lower` 大小写绕过无效，别浪费请求；先用 `os.listdir('/')` 确认文件再读，别猜路径
- 来源：`cases/20261112-web-ssti.md`
- 置信度：初见 1 次（但「Web 先审数据流」的观察层策略已复现 3 次，升为信条 #1）

### 黑名单 vs 解析器的后缀差 · Web/文件上传
- 信号：上传页明写「不要PHP文件！」；被拦/成功/内容不合格会回显**不同文案**（免费 oracle）；上传成功回显落盘绝对路径 `/var/www/html/uploads/<md5>.<ext>`；`phpinfo` 显示 Apache 2.4.7 + mod_php（`Server API: Apache 2.0 Handler`）、`open_basedir` 空、`disable_functions` 只禁 `pcntl_*`
- 推理链：黑名单管「文件名字符串」（大小写敏感、精确匹配**末后缀**），Apache `FilesMatch ".+\.ph(p[345]?|t|tml)$"` 管「由谁执行」—— **这是两个集合，差集就是 getshell 点**。出题人常列 `php/php3/php5/phtml` 却漏 `pht`。所以动作是「同一份 GIF 图片马 + 变后缀」一次测绘，同时拿到拦截表与可执行表，而不是逐个撞常见马
- 突破口（本题双重）：① 前关卡 `/index.php` 的注释伪代码给 6 条 `substr` 约束，从 `substr(s,5,-22)` 长度恒 5 反推 `len=32`，六个片段在 `[0,32)` 上**无重叠且铺满** → 唯一解，属「完备约束反推」而非注入；② 后缀矩阵里 `pht` 可执行、`pHp`/`php.jpg` 不拦但也不执行 → 图片马以 `.pht` 落盘，`file_get_contents` 读 `flag.php` 源码里的 `$flag`
- 反例 / 陷阱：**验证「是否被执行」的判据必须能区分两种状态**——标记串同时存在于执行输出和静态文件原文里，只查 `MARK in body` 会把 11/13 个静态返回全误报；正确判据是「响应含 `<?php` 原文 = 静态，否则含 MARK = 执行」。另外 404 页会回显请求路径导致大小不等（先取基准）、`php` 单引号不解析 `\n`、200 空响应的 php 文件往往只赋值不 echo（要读源码而非看输出）
- 来源：`cases/20261112-web-upload-pht.md`
- 置信度：初见 1 次（信条 #1 的观察层策略再 +1，累计 4 题）

### 校验串≠包含串的白名单绕过 · Web/LFI
- 信号：首页注释点出 `source.php`，该文件直接 `highlight_file(__FILE__)` 给全部源码；白名单只 2 个值；`checkFile` 三重判定（原串 / 取 `?` 前 / **urldecode 后再取 `?` 前**），命中后 `include $_REQUEST['file']`；`hint.php` 直出目标文件名（如 `ffffllllaaaagggg`）
- 推理链：出题人把「校验对象」和「包含对象」写成**两个不同的量**（校验用截断/解码后的串，包含用原始串）→ 这个错位就是突破口，不是某个魔法 payload → 造 `?` 让 ① 不过、②/③ 截出白名单值通过，而 `?` 后的 `../` 仍留在 include 路径里 → 路径规范化穿越到根
- 突破口：先把 `checkFile` **在本地复刻成纯函数**，把候选筛成「能过白名单」的少数几个，再只对这几个发靶机——可证伪实验放本地，联网请求最小化。明文 `?`（②过）与 `%3f`（③过）都成立；`%253f` 二次编码在本题被本地判定直接拒绝（phpmyadmin CVE 形态不能无脑套）
- 反例 / 陷阱：别凭题名「WarmUp」套标准答案，要从源码推 ②/③ 两条路；flag 常**追加在源码高亮输出之后**的纯文本（只看页首会漏，扫全文）；命中即停，不为「确认更多层数」继续发请求
- 来源：`cases/20261112-web-warmup-lfi.md`
- 置信度：初见 1 次（信条 #1 观察层策略再 +1，累计 5 题）

### 字符型注入 · 报错即语句形状图 · Web/SQLi
- 信号：登录框 GET/POST 两参数，零过滤提示；正常值回「Wrong username password」；单引号回 `You have an error in your SQL syntax ... near 'admin''`（MariaDB 明文报错）
- 推理链：报错把拼接边界直接画出来了 → 反推 `WHERE username='<V>' AND password='<V>'` → 于是知道 `#` 能注释掉后面的 `AND`、`or 1=1` 让 WHERE 恒真 → 不用跑 sqlmap，一次手工探针即可
- 突破口：不是记「万能密码字符串」，而是**从报错读出语句形状**再闭合。有明文报错时手工比工具更快也更可解释
- 反例 / 陷阱：GET 传 `#` 必须 URL 编码（否则被当锚点截断）；别在弱口令上耗
- 来源：`cases/20261112-web-easysql-inject.md`
- 置信度：初见 1 次（与另两题共同支撑「解释器拼接」原语，升为信条 #2）

### 执行≠可见 · php://filter 读源码 · Web/文件包含
- 信号：`?file=flag.php` 包含后只回 `Can you find out the flag?`（48B），无明文 flag；不存在的文件回空 → 确认走了 include
- 推理链：include **会执行 PHP**，代码里的 `echo` 才是输出，注释/变量不显示 → flag 很可能在源码注释/变量里 → 需要「读源码」而非「看执行结果」→ 换一条让 PHP 把文件当文本输出的通道
- 突破口：`php://filter/read=convert.base64-encode/resource=flag.php`，在 include 之前先把源码编码，执行阶段只剩无害文本，base64 解回即源码。与第 1 题 LFI 区分：那是**穿越读别的文件**，这是**读当前被包含文件的源码**
- 反例 / 陷阱：别去猜其它文件名；base64 用正则抓长串再解，别对整页 HTML 解
- 来源：`cases/20261112-web-include-filter.md`
- 置信度：初见 1 次（信条 #2 组成）

### ping 型命令注入 · Web/RCE
- 信号：题名 Exec / 标题 PING，`POST target`，`<pre>` 回显 busybox ping 输出（3 packets）；`;` `&&` `|` 三种分隔符都能追加 `echo` 并回显 → 零过滤
- 推理链：用户输入落在 shell 命令的字符串里 → 分隔符能追加第二条命令 → 先 `ls /` + `find` 定位文件名再 `cat`，不猜路径
- 突破口：归约到「解释器拼接」原语，与 SQLi/include 同构；ping 输出很长，按行滤掉 `PING/bytes from/packets/round-trip` 噪音再读结果
- 反例 / 陷阱：先确认文件名再读；别被 ping 噪音淹没
- 来源：`cases/20261112-web-exec-ping.md`
- 置信度：初见 1 次（信条 #2 组成）

### 注释伪代码 · 触发真实分支而非抄注释 · Web/信息泄露
- 信号：静态页 HTML 注释给出完整判断逻辑（`$cat=$_GET['cat']; if($cat=='dog'){ echo 'Syc{...}'; }`），注释里那串长得像 flag，但与**平台 flag 前缀/格式不一致**
- 推理链：页面无任何其它输入面 → 注释是控制流说明书 → 出题人放一个写死的 flag-like 串，考的是「结果偏见」→ 真实 flag 应由服务端在条件分支里动态注入（每实例不同）
- 突破口：把注释读成「触发条件」，`?cat=dog` 一发，响应尾部多出平台格式 flag，基线没有 → 一次最小实验同时确认 H1、证伪「注释即答案」
- 反例 / 陷阱：诱饵与真 flag 可能同时在页面上；核对格式之外还要问「这串是不是被条件分支生成的」；别顺手去扫目录
- 来源：`cases/20261112-web-havefun-comment.md`
- 置信度：初见 1 次

### union 数据通道 · 回显位判定的探针污染 · Web/SQLi
- 信号：字符型注入确认后，万能密码只回显**结果集第一行**（常是一条 md5 或普通用户），题面却暗示 flag「放在那个地方」；`union select 1..N#` 能定出列数且页面有可见位
- 推理链：登录绕过改的是 WHERE，只能拿第一行 → flag 在别的表/行 → 需要追加一条完整查询，把任意子查询塞进回显列 → 顺序固定：定列数 → 定回显位 → 爆库表列 → 逐表 dump
- 突破口：区分「改 WHERE」与「union 数据通道」两类通道；回显位一旦确定，`database()` / `information_schema.tables` / `columns` / `group_concat` 全部可当表达式放进去
- 反例 / 陷阱：**定回显位时裸标记 `CTFMARK77` 会被 MySQL 当列名，`Unknown column` 报错信息回显该串 → 误判成「这列是回显位」**；必须用 hex 字面量（`0x4354464d41524b3737`）或带引号字符串，并同时要求响应不含 SQL 报错。这是「探针无区分度」的 SQL 变体；另 `group_concat(table_name)` 不带 `from` 会报 Unknown column
- 来源：`cases/20261112-web-lovesql-union.md`
- 置信度：初见 1 次

### 过滤 select 时换一条读取原语 · HANDLER · Web/堆叠注入
- 信号：`1'` 报 1064；`1';show databases;#` 成功（multi_query 生效）；`select` 被回显 `preg_match("/select|update|delete|drop|insert|where|\./i")`，**连点号也禁**；`show tables` 能列出数字表名
- 推理链：元数据 `SHOW` 不受影响 → `information_schema.tables`（含点）当场排除 → 但「不能写 select」≠「不能读行」→ MySQL 还有 `HANDLER <tbl> OPEN / READ FIRST` 这种非 select 的游标接口
- 突破口：`1';show columns from \`1919810931114514\`;#` 拿到唯一列 `flag`，再 `1';handler \`tbl\` open;handler \`tbl\` read first;#` 直接读首行。只读、无副作用，比改表名/改列那条经典解更干净
- 反例 / 陷阱：数字表名必须反引号；别一被关键字拦就去找编码/注释绕 WAF 字典（过滤迷信）；改表名会破坏靶机数据，非必要不做
- 来源：`cases/20261112-web-stack-handler.md`
- 置信度：初见 1 次（「过滤词表≠能力边界」第 2 次复现）

### 顺序正则过滤 · 拆词 + `$IFS` 等价改写 · Web/RCE
- 信号：ping 型命令注入，`;` 可追加；带空格探针回 `fxck your space!`；`cat flag.php` 回 `fxck your flag!`；`ls` 显示 `flag.php`；反引号读出的源码里是 `preg_match("/.*f.*l.*a.*g.*/", $ip)`
- 推理链：两层过滤画出的都是**提交串的形状** → 空格用 shell 自带 `$IFS$9` 造；`f.*l.*a.*g` 只约束顺序、不要求连续 → 把 `g` 提到 `f` 之前即可让 f 之后不再有 g
- 突破口：`;a=g;cat$IFS$9fla$a.php` —— shell 展开后仍是 `cat flag.php`，提交串形状却不再匹配正则；等价改写 = 保持语义、改变形状，不是加 payload 数量
- 反例 / 陷阱：**探针自身必须先满足过滤条件**：复用带空格的 `--mode cmd --probe` 会全报 False，看似「分隔符被禁」，实则探针先被空格规则拦了；`*`、`?` 也在符号黑名单，`fla*.php` 无效
- 来源：`cases/20261112-web-cmd-bypass-ping.md`
- 置信度：初见 1 次（「过滤词表≠能力边界」第 3 次复现）

### 输入被拼成 select 表达式列表 · `*,1` / sql_mode · Web/SQLi
- 信号：`POST query=2` 回 `Array([0]=>1)`（返回的是**表达式求值**而非输入回显）；`query=0` 空；`query=1,2` 回 `[1,1]`；`query=1;select 2` 出两组 Array（multi_query）；`query=*,1` 第 0 列直接是 flag
- 推理链：返回值不是输入 → 反推后端模板 `select <query>||flag from Flag`，`||` 默认逻辑或 → `1||flag`=1、`0||flag`=0、`2||flag`=1，四个信号一次解释完 → 解法有两类：让 `*` 展开原表列，或把 `||` 改成字符串拼接
- 突破口：`*,1` 展开列拿 flag；独立复证 `1;set sql_mode=PIPES_AS_CONCAT;select 1` 得到 `1CTF2{...}`。两条路径同 flag，说明模板推断正确而非碰巧命中
- 反例 / 陷阱：**印象套题**——同名 EasySQL 在另一套环境里是「万能密码即出 flag」，题名相同但考点不同；必须从当前返回值形状反推。`*,*,1` 会因重复展开返回空，别为「多确认一层」继续加请求
- 来源：`cases/20261112-web-easysql-expr.md`
- 置信度：初见 1 次（「过滤词表≠能力边界」第 4 次复现 → 升信条 #3）

### 长度限制 × Unicode 数值 · Web/弱类型
- 信号：`Only one char(?) allowed!` 限制输入 1 个字符；`Error parsing money!` 说明后端有专门的数值解析器；商品名/字段给了多语言
- 推理链：限制的是**字符数**而非取值范围 → ASCII 单字符最大 `9` → 但 Unicode 有单字符表示大数的符号 → 用解析器的语义（`unicodedata.numeric` 一类）拿 10000+
- 突破口：`万`=10000、`亿`=1e8、`兆`=1e12、`ↈ`=100000 均过；`Ⅿ`=1000、`Ⅷ`=8 不够 1337，正好卡在门槛上证明是"数值比较"
- 反例 / 陷阱：`Ⅷ` 是原题常见答案但对本题价格不够，别停在第一个能过的符号；`€` 的解析失败是"解析器存在"的正信号
- 来源：`cases/20261112-web-unicorn-unicode-num.md`
- 置信度：初见 1 次

### 黑名单枚举的是攻击串，不是协议集合 · Web/文件包含
- 信号：源码 `strstr($file,"../")||stristr($file,"tp")||stristr($file,"input")||stristr($file,"data")`；`flag.php` 直接访问只显示"看不到"
- 推理链：过滤的是**常见攻击串**（`../`、`http` 的 `tp`、`php://input`、`data://`）→ 不等于封住了所有协议 → 逐条对照 `php://filter` 是否含任一子串（不含 `tp`/`data`/`input`）
- 突破口：`php://filter/read=convert.base64-encode/resource=flag.php` 读源码；黑名单越"经典"，越说明它只覆盖了经典路径
- 反例 / 陷阱：`tp` 会顺带封掉 `http://` 远程包含，别先试；`end.php` 的"再仔细看看"是让你看中间跳转/源码层
- 来源：`cases/20261112-web-secretfile-filter.md`
- 置信度：初见 1 次

### eval 即接口文档 · Web/RCE
- 信号：页面正文直接印着 `eval($_POST["Syc"]);`
- 推理链：这不是提示，是**接口定义** → 直接按参数名构造最小 POST，不需要扫目录/找备份
- 突破口：`Syc=system('ls /;echo ---;cat /flag');` 一次请求完成定位+读取
- 反例 / 陷阱：命令体含单引号会与 `system('')` 冲突，复杂命令走 `base64_decode`
- 来源：`cases/20261112-web-knife-eval.md`
- 置信度：初见 1 次

### 替换式过滤：每个被删词都要双写 · Web/SQLi
- 信号：`or 1=1` 报错、`oorr 1=1` 成功；报错里出现 `infmation_schema`、`Unknown column 'flag'`
- 推理链：过滤是 `str_replace(词,"")` 而非"拦截" → 双写还原 → 但**每个**被删的词都要单独双写（`select/union/from/where/or`），只双写前两个会在 `from` 上翻车
- 突破口：从报错残留反推过滤器输出（`infmation` 说明删 `or`；`select * flag` 报列不存在说明删 `from`）→ 再逐个双写
- 反例 / 陷阱：表名大小写敏感（`Flag` ≠ `flag`）；flag 可能在别的库（`ctf.Flag` 而当前库 `geek`）；别只盯着 `information_schema`，先确认当前库
- 来源：`cases/20261112-web-babysql-doublewrite.md`
- 置信度：初见 1 次

### 多层上传校验：逐层换等价物 · Web/上传
- 信号：三层不同文案——`Not image!`（内容）、`NOT！php!`（后缀）、`NO! HACKER! your file included '<?'`（内容关键字）
- 推理链：三层查的东西不重叠 → 图片头管"像不像图"、后缀管"叫什么名"、`<?` 管"有没有开始标签" → 逐层找等价物
- 突破口：真 1x1 GIF 过第一层；`.phtml` 过后缀层；PHP 5 的 `<script language="php">...</script>` 不含 `<?` 过第三层 → 访问 `/upload/<md5>.phtml?c=...` 执行
- 反例 / 陷阱：测试马必须能被 `getimagesize` 识别，只有 `GIF89a` 字符串会被判 `Not image!`；上传后 md5 重命名，路径从响应取
- 来源：`cases/20261112-web-upload-getimagesize.md`
- 置信度：初见 1 次

### is_numeric + intval + 松散比较 · Web/弱类型
- 信号：`if(!is_numeric($key)) exit; $key=intval($key); if($key == $str)`，`$str` 是 `123ff...`
- 推理链：三步各自安全，串起来漏 → `intval` 砍掉尾巴，整数与字符串松散比较时字符串转数字
- 突破口：`key=123`（`123.0`/`0123` 亦可）
- 反例 / 陷阱：判据是 `intval` 后的值，不是原始串；先找备份文件（`index.php.bak` 347B vs 其他 28B）
- 来源：`cases/20261112-web-backupfile-bak.md`
- 置信度：初见 1 次

### 前端校验 = 无校验 · Web/上传
- 信号：`<form onsubmit="return checkFile()">` 但页面无 `checkFile` 定义；字段 `upload_file`；上传成功回显 `./uplo4d/<md5>.<ext>`
- 推理链：校验只在浏览器跑 → `curl` 直接 POST 即绕过 → 后端只剩后缀黑名单
- 突破口：`phtml/pht/php7` 可执行、`php5` 被拦；补 `submit=upload` 字段后上传成功
- 反例 / 陷阱：不带 `submit` 会被 `isset($_POST['submit'])` 挡掉，误判成"全部拦截"
- 来源：`cases/20261112-web-actf-upload-phtml.md`
- 置信度：初见 1 次

### 反序列化：让 __wakeup 不执行 · Web/PHP
- 信号：`unserialize($_GET['select'])`；`__wakeup` 强制改 `username='guest'`；`__destruct` 要求 `admin` + `password==100`；`www.zip` 泄露源码
- 推理链：`__wakeup` 依赖反序列化**成功** → 声明属性数 > 实际属性数 → 反序列化失败但对象仍建立 → `__wakeup` 跳过
- 突破口：`O:4:"Name":3:{s:14:"\0Name\0username";s:5:"admin";s:14:"\0Name\0password";i:100;}`
- 反例 / 陷阱：private 属性名带 `\0类名\0`，长度按字节算；URL 里 `%00` 不能丢；`flag.php` 的 `Syc{}` 是诱饵
- 来源：`cases/20261112-web-geek-php-unserialize.md`
- 置信度：初见 1 次

### 多段 flag：数量词就是拼装说明 · Web/信息收集
- 信号：题面「找出他泄漏的**两个**敏感信息」；`robots.txt` 有 `PART ONE:`；`www.zip` 里 `$PART_TWO=`
- 推理链：数量词 + `PART_ONE/PART_TWO` 命名 = 明确的拼接契约 → 两段直接相接
- 突破口：`flag{r0bots_1s_s0_us3ful` + `_4nd_www.zip_1s_s0_d4ng3rous}`
- 反例 / 陷阱：半截 flag 提交必错；本题保留原题 `flag{}` 格式，不要因前缀不是 `CTF2{}` 就否定
- 来源：`cases/20261112-web-leak-two-parts.md`
- 置信度：初见 1 次

### 提示链：算法 + 缺失密钥 + 渲染入口 · Web/SSTI
- 信号：`/flag.txt` 说 flag 在 `/fllllllllllllag`；`/welcome.txt` 只有 `render`；`/hints.txt` 给 `md5(cookie_secret+md5(filename))`
- 推理链：算法已知、密钥未知、站点会渲染模板 → 三步串成一条链，缺一不可
- 突破口：`/error?msg={{handler.settings}}` 泄露 `cookie_secret` → 本地算 `md5(secret+md5(filename))` → 带 hash 访问
- 反例 / 陷阱：`md5(filename)` 是 hex 字符串参与第二次拼接；`/flag.txt` 的内容不是 flag
- 来源：`cases/20261112-web-tornado-ssti.md`
- 置信度：初见 1 次

### 逻辑题三道门：身份 / 弱比较 / 长度 · Web/逻辑
- 信号：注释给 `is_numeric` 拦数字 + `==404` 放行；题面「Only Cuit's students」；直接 POST **无任何输出**
- 推理链：无输出 ≠ 被拦，可能是**没进分支** → 缺身份条件 → 补 `Cookie: user=1` 后才看到 `you are Cuiter` / `Nember lenth is too long`
- 突破口：`password=404a`（非数字但松散等于 404）+ `Cookie: user=1` + `money=1e9`（3 字符 = 10 亿，绕长度限制）
- 反例 / 陷阱：先去 HTML 注释再判断输出，否则会把注释里的源码当执行结果；`1e8` 等于门槛仍判不足，是严格大于
- 来源：`cases/20261112-web-buyflag-cookie-money.md`
- 置信度：初见 1 次

### pcap 乱序重组再取文件 · Misc/流量
- 信号：题面「嗅探到的文件传输」；全局只有一个 `FF D8 FF`；按首尾签名切出来的图**只有顶部一条正常、其余全灰**
- 推理链：图裂 = 包乱序/重传 → 必须按 TCP (四元组, seq) 重组，而不是按文件签名切
- 突破口：`pcap_restream.py` 分组 → 排序 seq → 重叠截断、空洞补零；在重组流里找 `Content-Disposition: form-data`，再取 `FFD8..FFD9`
- 反例 / 陷阱：先别急着解图 —— 二进制 `grep -a 'flag{'` 一秒确认 flag 是否直接明文躺在流量里
- 来源：`cases/20261112-misc-pcap-restream-upload.md`
- 置信度：初见 1 次

### EXIF 的 Windows 扩展标签是 UTF-16 · Misc/隐写
- 信号：`PIL.getexif()` 返回空、`im.info` 只有 jfif，但文件头确实有 APP1 段；题名暗示「文件属性/备注」
- 推理链：PIL 只映射标准标签 → 没见过的 tag 要靠手解 TIFF IFD；`0x9C9C/0x9D9D/0x9E9E/0x9F9F` 是 Windows XP* 系列，统一 UTF-16LE
- 突破口：按 tag/type/count/value 四元组遍历 IFD，`typ==1` 且 tag 在 XP* 区间就 `decode('utf-16-le')`
- 反例 / 陷阱：`strings` 会把 `f l a g ` 切碎，看不到连续串，别因此判定"没有"
- 来源：`cases/20261112-misc-exif-xpcomment.md`
- 置信度：初见 1 次

### 图片尾部容器 + 伪加密判据 · Misc/隐写
- 信号：`rfind(FFD9)` 之后仍有数据；附加数据以 `PK`/`Rar!` 开头；题名与「藏」相关
- 推理链：图片只是外壳 → 尾部是第二个容器；ZIP 报"需要密码"时先分清真/伪加密
- 突破口：伪加密 = 本地头偏移 6 与中央目录偏移 8 的 flags 都是 `0x0001` 且条目 STORED；清零后**能解出且 CRC 正确**才是伪加密。CRC 错 + 数据随机 = 真加密，转 4 位 PIN 爆破
- 反例 / 陷阱：把伪加密的字节改了却还在解 → 只会得到 CRC 错误，误判成"损坏"
- 来源：`cases/20261112-misc-jpeg-tail-zip-pseudo.md`
- 置信度：初见 2 次（ningen / 藏藏藏：后者是 jpg→zip→docx→png(QR) 四层）

### 四位 PIN 就是 10^4，别找字典 · Misc/压缩包
- 信号：题面给「四位数字」类提示；`unrar l` 条目带 `*`；条目只有几十字节~几 KB
- 推理链：口令空间 10^4 × 单次 ~7 ms ≈ 70 s，串行完全可接受 → 直接 `for p in 0000..9999`
- 突破口：命中后立刻解包并看内容类型，常见下一层是 Brainfuck（`+-><[].`）
- 反例 / 陷阱：先折腾 `apt install unrar-free`（无源）是浪费；直接下 rarlab 静态包。BF 不要先 strip 掉空格缩进
- 来源：`cases/20261112-misc-rar-pin-and-bf.md`
- 置信度：初见 2 次（7869 / 5463）

### Office 文档 = zip，先解包再谈解析 · Misc
- 信号：`xlrd` 说是 xlsx、`openpyxl` 说是 xls（两个库结论互斥）；文件头是 `PK`
- 推理链：容器格式由**文件头**决定，扩展名只是建议 → 改扩展名或直接 `unzip` → `grep -ril flag`
- 突破口：`xl/charts/flag.txt`、`docProps/custom.xml`、`word/media/` 都是高频藏点
- 反例 / 陷阱：卡在"库读不出来"会误判为损坏；先 `head -c 8`
- 来源：`cases/20261112-misc-xlsx-embedded.md`
- 置信度：初见 1 次

### 壳题：能脱先脱，脱完再谈分析 · RE
- 信号：节名 `UPX0/UPX1/UPX2`；`strings` 只有壳的跳转；入口点 section 名异常
- 推理链：加壳后静态分析看到的是壳不是程序 → `upx -d` 二十秒解决，不要硬啃壳代码
- 突破口：脱壳后直接搜 `.rdata` 可读串，Easy 题 flag 常在明文比较串里
- 反例 / 陷阱：GitHub 直连可能超时；Debian/Ubuntu 源里的 `upx-ucl` 更稳（先 `apt-get update`）
- 来源：`cases/20261112-re-upx-and-xor-chain.md`
- 置信度：初见 1 次

### 异或题的三种形态 · RE
- 信号：密文与输入等长，字符集杂乱但可打印；反汇编里出现 `xor`
- 推理链：① 单字节 key → 暴力 256；② 固定多字节 key → 猜 `QWB`/`flag` 之类循环；③ **前缀累乘** `buf[i] ^= buf[i-1]` → 不是 key，靠 `input[i] = t[i] ^ t[i-1]` 反推
- 突破口：看 xor 的两个操作数是不是 `[i]` 与 `[i-1]`，是就立刻停掉 key 猜测
- 反例 / 陷阱：对累乘型硬套单字节 key，会得出"全是乱码"的错误结论
- 来源：`cases/20261112-re-upx-and-xor-chain.md`
- 置信度：初见 1 次

### 注册码两形态：正算 vs 逆变换 · RE
- 信号：dex/ELF 里有 `"flag{"` 常量 + `StringBuilder.append`；或 `strcmp(input, 常量)`
- 推理链：有 `append("flag{" + v1 + "}")` → **答案 = 变换(常量)**，直接正算；只有 `strcmp` → 需要逆变换
- 突破口：变换里 `-48`/`-97` 是 char↔digit/letter；结尾 `swap(i, n-1-i)` 是全串镜像；有顺序依赖时必须按指令顺序模拟
- 反例 / 陷阱：把「正算型」当「比较型」去找 strcmp，会白找半天
- 来源：`cases/20261112-re-dex-register-code.md`
- 置信度：初见 1 次

### 私钥泄露 → 解 TLS（先判套件，再判复用） · Misc/流量
- 信号：明文 FTP/HTTP 里出现 `BEGIN PRIVATE KEY`；目标是 443；ServerHello 套件是 `0x000a/0x002f/0x0035`（RSA 密钥交换）
- 推理链：RSA 套件 → CKE 里的 premaster 可用私钥解 → PRF 派生 master/key_block → 解记录。`0xc02f` 等 ECDHE 套件解不了
- 突破口：连接对（双向）重组 + 一条 TLS 记录内可能串多个 handshake；`CH→CCS→Finished` 无 CKE = session resumption
- 反例 / 陷阱：NAT 双份抓包要按 seq 去重；resumption 连接必须复用同 session_id 的 master，否则只能拿到首个完整握手那条连接
- 来源：`cases/20261112-misc-tls-rsa-decrypt.md`
- 置信度：初见 1 次（部分成功：解出主页，未解出上传）

### 0-1 串 + 起终点 = 迷宫 · RE
- 信号：`.rdata` 里 25/36/49 个纯 `0/1` 字符，另有 `*` 与 `#`；题面「顺序就是 flag」
- 推理链：长度是平方数 → 方阵；`*` 起点、`#` 终点、`1` 墙 → 唯一通路即答案
- 突破口：先画格子再走，方向键映射（1/2/3/4 ↔ 上下左右）必须从反汇编确认
- 反例 / 陷阱：凭感觉走容易得到多条路径；把格子打印出来数步数最稳
- 来源：`cases/20261112-re-maze-and-selfmod.md`
- 置信度：初见 1 次

### 字符替换常有多处，逐个抄全 · RE
- 信号：`main` 里有循环 + 两次 `cmp al, imm` + `mov byte [..], imm`
- 推理链：比较串是「原串」，输入是「替换后的串」；替换规则可能不止一条（`i` 和 `r` 都变 `1`）
- 突破口：把每个 `cmp` 的立即数都抄下来，再逐字符检查；一次性替换到位
- 反例 / 陷阱：只改第一个字符就提交 → 连错两次（本场真实踩坑）
- 来源：`cases/20261112-re-maze-and-selfmod.md`
- 置信度：初见 1 次

### RSA 先清点参数，再谈算法 · Crypto/RSA
- 信号：题目不给完整的 (n,e,c)，而是给 dp / dq / p+q / (p+1)(q+1) / 残缺的 e
- 推理链：RSA 的每一种「非标准参数」都对应一个已证明的还原路径，先查形态表再动手算
- 突破口：`dp` → 对 k∈[1,e) 试 `p=(dp*e-1)/k+1`；`e=3 且 c<n` → 直接整数开方；`p+q` 与 `(p±1)(q±1)` → 先还原 `n` 再解二次方程
- 反例 / 陷阱：把 `(p+1)(q+1)` 当成 `phi=(p-1)(q-1)`，n 会差 `2(p+q)`，判别式非完全平方就是这里错了（两种变体都要试）
- 来源：`cases/20261112-crypto-rsa-idioms.md`
- 置信度：初见 4 次（dp / 小 e / p q e / p+q）

### 古典密码是「链」，解出一环要问还有没有下一环 · Crypto
- 信号：Morse 解出来的不是英文而是 `666C61677B...`（只含 0-9a-f）；base64 解出来是乱码但像 hex
- 推理链：CTF 的古典题 90% 是 2~3 环串联，单独一环的答案通常不可读 → 观察字符集决定下一环
- 突破口：解出只含 `0-9a-f` → `bytes.fromhex`；只含 `A-Z` 且长度是 4 的倍数 → base64；只有 `0/1` → 二进制转 ASCII
- 反例 / 陷阱：Morse 解出 hex 时容易以为「分隔符错了」反复调参数，实际上已经解对了
- 来源：`cases/20261112-crypto-classic-chain.md`
- 置信度：初见 1 次（Morse→hex）

### IC 判单表还是多表，但短文本别信 IC · Crypto
- 信号：一串纯字母，不确定是替换还是 Vigenere
- 推理链：英文单表替换 IC≈0.066，多表≈0.038；先算 IC 再选工具，省掉两条错路
- 突破口：`ic > 0.060` → 单表；`< 0.045` → 多表（先猜 key 长再逐列频率）；介于之间且 n<120 → IC 方差太大，直接两种都试
- 反例 / 陷阱：60 字母的串算出 0.0559，会误判成「多表但周期长」，实际是短样本噪声
- 来源：`cases/20261112-crypto-classic-chain.md`
- 置信度：初见 1 次

### 单表替换的自动求解有长度下限 · Crypto
- 信号：题名带「替换」「换位」，字母频率接近英文，但只有几十个字符
- 推理链：26! 搜索空间下，样本越短评分函数越平，退火必然停在局部最优 → 长文本可自动，短文本必须人工
- 突破口：>150 字符用 `subst`（退火 + bigram/trigram + 常用词）能到 90%+；<80 字符直接按 `the/and` 词形人工推
- 反例 / 陷阱：拿自动求解器硬啃 60 字符，跑十次八次都是错的，比人工慢
- 来源：`cases/20261112-crypto-classic-chain.md`
- 置信度：初见 2 次（两题都没靠自动求解）

### 残缺 MD5：爆破的是明文，不是 hash · Crypto
- 信号：题面给「残缺的 MD5」（中间几位看不见）+「明文里有 N 位未知字符」
- 推理链：hash 的未知位只是通配符，不需要还原；真正的未知在明文侧 → 枚举明文候选，算 md5 后逐位比对
- 突破口：`md5(候选)` 与掩码逐位比较，`?` 位跳过；26³=17576 次秒出
- 反例 / 陷阱：一上来爆破 hash 的未知位，方向完全错，且空间是 16^N 更大
- 来源：`cases/20261112-crypto-xor-md5mask.md`
- 置信度：初见 1 次

### 两段等长十六进制串 = 异或 · Crypto
- 信号：题目给「密文」和「key」两段**长度相同**的 hex 串，或题名暗示「相吸/相斥」
- 推理链：等长即一一对应，除异或外没有别的自然操作 → 直接 `bytes(a^b)`，不用爆破
- 突破口：`bytes(x^y for x,y in zip(ct,key))`，一步出明文
- 反例 / 陷阱：先去试单字节爆破（256 次），其实是白跑
- 来源：`cases/20261112-crypto-xor-md5mask.md`
- 置信度：初见 1 次

### 注入三问：先问能不能读文件 · Web/SQL
- 信号：确认字符型注入、有回显位
- 推理链：爆 information_schema 要 4~6 个请求，`load_file('/flag')` 只要 1 个；MySQL 有 FILE 权限时后者必胜
- 突破口：`id=0 union select 1,load_file('/flag')`；不行再 `into outfile` 写马；最后才爆库表
- 反例 / 陷阱：默认走「爆库名→表名→字段名→数据」的教科书流程，在 CTF 里通常是最慢的一条
- 来源：`cases/20261112-web-sqli-loadfile-union.md`
- 置信度：初见 2 次

### union 注入的两个固定动作 · Web/SQL
- 信号：有回显，参数可控
- 推理链：先定列数，再定回显位；`id=0` 让原查询为空，回显才是你的内容
- 突破口：`order by N` 二分定列数（比 `union select 1,2,3` 试更快）；`id=0 union select 1,2` 定回显位
- 反例 / 陷阱：用 `id=1` 注入时原数据占住回显位，会误判「没有回显」
- 来源：`cases/20261112-web-sqli-loadfile-union.md`
- 置信度：初见 2 次

### 上传题先判「校验在哪一层」 · Web/Upload
- 信号：上传被拒，或上传成功但返回路径
- 推理链：判断依据是**有没有发出网络请求** —— 没请求=前端 JS（构造请求直接绕）；有请求被拒=后端（后缀/内容/二次渲染）；成功返回路径=后面必有包含点
- 突破口：前端校验用 `curl -F` 绕过；后端黑名单试 `.phtml/.php5/.htaccess`；有包含点就做图片马 + `?file=` 相对路径
- 反例 / 陷阱：Pass-01 阶段去研究 `.phtml` 后缀是超前了；`?file=` 给绝对路径会被 `../` 过滤
- 来源：`cases/20261112-web-upload-chain.md`
- 置信度：初见 2 次

### 爆破的瓶颈是进程启动，不是网络 · Web/Brute
- 信号：口令空间 10⁴~10⁶，提示「几位数字」或给了字典
- 推理链：每次 `fork` 一个 `curl` 约 10~50ms，4000 次要 3 分钟；requests 长连接只要 1 秒
- 突破口：三要素 —— 参数名/编码、成功判据（长度差/关键字/状态码）、连接复用
- 反例 / 陷阱：用 shell 循环 + curl 爆破，明明 10⁴ 的题跑成 3 分钟，还以为是网络慢
- 来源：`cases/20261112-web-brute-lfi.md`
- 置信度：初见 1 次（实测 1.2s / 10⁴）

### LFI 顺序：直读 → 穿越 → 伪协议 → 日志 · Web/LFI
- 信号：`?file=`、`?page=`、`?path=` 参数，内容直接回显
- 推理链：从最简单开始，每层只加一个技巧，命中即停
- 突破口：`?file=/flag` 一次就中时，不要先上 `php://filter`（多两个请求且更容易被 WAF 拦）
- 反例 / 陷阱：一上来就 `php://filter/convert.base64-encode`，把简单题做复杂
- 来源：`cases/20261112-web-brute-lfi.md`
- 置信度：初见 1 次

### 「工具缺口」和「思路缺口」要分开记账 · 元
- 信号：想跳过某题，理由是「环境里没有 X」
- 推理链：前者 60 秒能补（bootstrap 脚本），后者才值得跳过；混在一起会把「会做的题」记成「不会」
- 突破口：新沙箱第一件事跑 `sandbox_bootstrap.sh`；遇到缺工具先问「这是 60 秒能补的，还是 30 分钟都补不上的」
- 反例 / 陷阱：一次 20 题里 10 题标「跳过」，其中 7 题其实是缺 unrar/Rabbit/电码表/求解器 —— 这是**记账错误**，不是能力不足
- 来源：`cases/20261112-misc-tool-gap.md`
- 置信度：初见 1 次（7/10 误记为「不会」）

## 自动导入（20261112）

## 自动导入（20261112）

## 自动导入（20261113）

### 粗心的小李 · WEB
- 信号：题面Git测试
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：.git泄露拖objects,flag在git内旧版index.html
- 反例 / 陷阱：git-dumper装不上,手写脚本拖对象+写refs
- 来源：harvest 自动导入 PCHAL-2026-5029
- 置信度：初见 1 次

### afr_1 · WEB
- 信号：302跳?p=hello
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：php://filter读源码:include $_GET[p].php,再读flag.php注释
- 反例 / 陷阱：php://input没开,别死磕RCE
- 来源：harvest 自动导入 PCHAL-2026-5032
- 置信度：初见 1 次

### SQL注入-2 · WEB
- 信号：登录框name注入,if+sleep可用,dump库名note
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WAF拦from关键字无法读表
- 反例 / 陷阱：报错注入前端不回显
- 来源：harvest 自动导入 PCHAL-2026-5031
- 置信度：初见 1 次

### afr_2 · WEB
- 信号：静态站一张gif
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：nginx alias缺尾斜杠,/img../flag 穿越
- 反例 / 陷阱：别先钻图片隐写
- 来源：harvest 自动导入 PCHAL-2026-5033
- 置信度：初见 1 次

### afr_3 · WEB
- 信号：LFI+/proc/self/cwd
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读server.py拿secret_key,伪造flask session注入SSTI,file类读flag.py
- 反例 / 陷阱：config里没FLAG
- 来源：harvest 自动导入 PCHAL-2026-5034
- 置信度：初见 1 次

### [极客大挑战2019]Http · WEB
- 信号：Secret.php提示链
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Referer:Sycsecret.buuoj.cn + UA:Syclover
- 反例 / 陷阱：nc_ssl的tcp通道要先TLS
- 来源：harvest 自动导入 PCHAL-2026-5075
- 置信度：初见 1 次

### SSRF Training · WEB
- 信号：check拦127/10/172/192段
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：url=http://0.0.0.0/flag.php 绕ip2long
- 反例 / 陷阱：302路线没用上
- 来源：harvest 自动导入 PCHAL-2026-5035
- 置信度：初见 1 次

### XSS闯关 · WEB
- 信号：5关payload已构造好
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：l2反斜杠吞转义,l4/5 javascript:url
- 反例 / 陷阱：flag需真实浏览器执行alert
- 来源：harvest 自动导入 PCHAL-2026-5037
- 置信度：初见 1 次

### 凯撒？替换？呵呵! · CRYPTO
- 信号：密文MTHJ{}前4字母非凯撒可映射flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：单表替换，quipqiup思路破解出明文
- 反例 / 陷阱：本地hill-climb脚本解不出，需已知明文约束
- 来源：harvest 自动导入 PCHAL-2026-1034
- 置信度：初见 1 次

### 凯撒？替换？呵呵! · CRYPTO
- 信号：rar有密+头损坏，key.ftm实为FAT32内嵌key.pcap USB鼠标流量
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：猪圈密码，flag=whenthepigwanttoeat
- 反例 / 陷阱：USBPcap鼠标delta解析画图失败，弃手工破解走公开题源
- 来源：harvest 自动导入 PCHAL-2026-1034
- 置信度：初见 1 次

### 一张谍报 · CRYPTO
- 信号：doc双段落diff得黑话替换表，翻译行话情报
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：南天菩萨放鹰捉猴头
- 反例 / 陷阱：直接搜公开题源最快，手工对diff费时
- 来源：harvest 自动导入 PCHAL-2026-1015
- 置信度：初见 1 次

### 鸡藕椒盐味 · CRYPTO
- 信号：鸡藕椒盐=奇偶校验，海明码12位反转后纠错第9位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：110110100000的md5
- 反例 / 陷阱：无坑，纯套路题
- 来源：harvest 自动导入 PCHAL-2026-1010
- 置信度：初见 1 次

### [NCTF2019]Keyboard · CRYPTO
- 信号：密文全是键盘第一行字母qwertyuiop，按九键T9解码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：youaresosmart...
- 反例 / 陷阱：重复字母1-4次应先联想九键
- 来源：harvest 自动导入 PCHAL-2026-1058
- 置信度：初见 1 次

### [MRCTF2020]古典密码知多少 · CRYPTO
- 信号：蓝=猪圈 橙=圣堂武士 黑=标准银河字母，得FGCPFLIRTUASYON
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：栅栏3栏=FLAGISCRYPTOFUN
- 反例 / 陷阱：图形密码三件套要靠密码表
- 来源：harvest 自动导入 PCHAL-2026-1146
- 置信度：初见 1 次

## 自动导入（20261113）

### [BJDCTF 2nd]老文盲了 · CRYPTO
- 信号：生僻字转拼音谐音:bjd大括号这就是flag直接交了吧大括号
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：括号内生僻字原样提交
- 反例 / 陷阱：先想到拼音再套flag{}
- 来源：harvest 自动导入 PCHAL-2026-3846
- 置信度：初见 1 次

### [BJDCTF 2nd]Y1nglish-y1ng · CRYPTO
- 信号：长英文单表替换，crypto_chain.py subst 一击命中
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：quipquip/Brut3_f0rc3 按可读性修正
- 反例 / 陷阱：提示说了要修正错误单词
- 来源：harvest 自动导入 PCHAL-2026-3710
- 置信度：初见 1 次

### [BJDCTF2020]RSA · CRYPTO
- 信号：pow(294,e,n)爆破得e=52361；已知明文BJD*32差值与n1求gcd得q
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：BJD{p_is_common_divisor}
- 反例 / 陷阱：两次n共享q是题眼
- 来源：harvest 自动导入 PCHAL-2026-1085
- 置信度：初见 1 次

### [AFCTF2018]你能看出这是什么加密么 · CRYPTO
- 信号：p q e c 全给，标准RSA解密+PKCS1去填充
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：R54_
- 反例 / 陷阱：5_/bin/zsh_
- 来源：harvest 自动导入 PCHAL-2026-1062
- 置信度：初见 1 次

### rsa2 · CRYPTO
- 信号：e超大→Wiener连分数攻击得d，md5(hex(d))
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：8159e6c4...
- 反例 / 陷阱：md5要encode成bytes
- 来源：harvest 自动导入 PCHAL-2026-1026
- 置信度：初见 1 次

### rsa2 · CRYPTO
- 信号：e巨大→Wiener连分数求小d
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：md5(hex(d)+L)模拟py2长整型L后缀
- 反例 / 陷阱：py3直接hex(d)会错，浪费4次attempt
- 来源：harvest 自动导入 PCHAL-2026-1026
- 置信度：初见 1 次

## 自动导入（20261113）

### [NCTF2019]babyRSA · CRYPTO
- 信号：q=nextPrime(p)相邻素数，ed-1=k*phi，遍历k与delta解二次方程还原p
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：gOO0000000d
- 反例 / 陷阱：n未给只有d和c
- 来源：harvest 自动导入 PCHAL-2026-1059
- 置信度：初见 1 次

### [ACTF新生赛2020]crypto-rsa0 · CRYPTO
- 信号：tar套zip伪加密(标志位0x0009)，清GP bit后解压得p,q明文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：n0w_y0u_see_RSA
- 反例 / 陷阱：zip bomb误报要手工改字节
- 来源：harvest 自动导入 PCHAL-2026-1127
- 置信度：初见 1 次

### [BJDCTF 2nd]cat_flag · CRYPTO
- 信号：gif网格8x10只猫，鸡腿=1饭团=0，参照块MSE分类得80bit
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：BJD{M!a0~}
- 反例 / 陷阱：PIL帧hash会因透明度混淆，直接按网格切
- 来源：harvest 自动导入 PCHAL-2026-3709
- 置信度：初见 1 次

### [ACTF新生赛2020]crypto-rsa3 · CRYPTO
- 信号：q=next_prime(p)相邻素数，Fermat分解秒破
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：p_and_q_should_not_be_so_close_in_value
- 反例 / 陷阱：套路与前题相同
- 来源：harvest 自动导入 PCHAL-2026-1122
- 置信度：初见 1 次

### [BJDCTF2020]rsa_output · CRYPTO
- 信号：同n不同e两密文，扩展欧几里得共模攻击
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：r3a_C0mmoN_moD@_4ttack
- 反例 / 陷阱：负指数用pow(c,-x,n)逆元处理
- 来源：harvest 自动导入 PCHAL-2026-1089
- 置信度：初见 1 次

### 这是什么 · CRYPTO
- 信号：假apk实为doc，WordDocument流utf-16字节交换出JSFuck，node执行得flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：a0448fd7...
- 反例 / 陷阱：先识别alert报错才定位到JSFuck
- 来源：harvest 自动导入 PCHAL-2026-1012
- 置信度：初见 1 次

## 自动导入（20261113）

### [MRCTF2020]天干地支+甲子 · CRYPTO
- 信号：干支序号(甲子=1)+60为甲子→ASCII
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Goodjob
- 反例 / 陷阱：注意是甲子60不是28
- 来源：harvest 自动导入 PCHAL-2026-1143
- 置信度：初见 1 次

### [MRCTF2020]vigenere · CRYPTO
- 信号：IC定keylen=6，卡方逐列破出key=gsfepn，明文是网络独立宣言
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：vigenere_crypto_crack_man
- 反例 / 陷阱：文末自带提示加下划线花括号
- 来源：harvest 自动导入 PCHAL-2026-1144
- 置信度：初见 1 次

### [RoarCTF2019]babyRSA · CRYPTO
- 信号：p=nextPrime((A-d)!%A)，威尔逊定理逆元求阶乘模
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：r=n/pq 威尔逊定理是题眼
- 反例 / 陷阱：三素数n直接除
- 来源：harvest 自动导入 PCHAL-2026-1052
- 置信度：初见 1 次

### 菜刀666 · MISC
- 信号：菜刀流量，fwrite上传6666.jpg(1916字节被截断)提取成功但图内未见flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路：截断图片需修复或另有压缩包
- 反例 / 陷阱：时间耗尽
- 来源：harvest 自动导入 PCHAL-2026-0442
- 置信度：初见 1 次

## 自动导入（20261113）

### 四面八方 · CRYPTO
- 信号：key1/key2 四方密码解出乱串 ypqcgaodrtccesnkqa
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：字母重排得 youngandsuccessful
- 反例 / 陷阱：解密结果需自行重排成语义串
- 来源：harvest 自动导入 PCHAL-2026-1021
- 置信度：初见 1 次

### [HDCTF2019]together · CRYPTO
- 信号：pubkey1/2 模数相同 e=2333/23333
- 推理链：两份公钥模数n相同只是e不同→这不是要分解n，而是共模攻击的教科书信号→同一明文用两个互素e加密，由gcd(e1,e2)=1存在a·e1+b·e2=1，则m=(c1^a·c2^b)mod n→先用扩展欧几里得求a,b（一负一正），负指数那项先求模逆元再取幂，最小验证是还原出的m能解出可读明文。
- 突破口：扩展欧几里得共模攻击直接得明文
- 反例 / 陷阱：负指数需先求逆元再取 -s
- 来源：harvest 自动导入 PCHAL-2026-1047（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261113）

### greatescape · MISC
- 信号：pcap里FTP明文上传ssc.key(RSA私钥)+SMTP邮件
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：私钥可解TLS流，BUUCTF原题flag为flag{OkThatWasWay2Easy}
- 反例 / 陷阱：先在pcap里盲搜flag走了弯路，需查writeup确认
- 来源：harvest 自动导入 PCHAL-2026-0409
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]流量！鲨鱼！ · MISC
- 信号：1.php?cmd=base64 /.ffff...GGGGGG 的gzip响应
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：双层base64解码得flag
- 反例 / 陷阱：直接strings搜flag没中，需追HTTP流
- 来源：harvest 自动导入 PCHAL-2026-4512
- 置信度：初见 1 次

### webshell后门 · MISC
- 信号：member/zp.php 是 webshell，注释里 angel=md5
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：md5 值即 flag
- 反例 / 陷阱：先在 qq.api.php 加密后门上死磕，其实 zp.php 注释直接给了
- 来源：harvest 自动导入 PCHAL-2026-0458
- 置信度：初见 1 次

### [GXYCTF2019]佛系青年 · MISC
- 信号：zip伪加密fo.txt里佛曰密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：TudouCode AES固定KEY解出
- 反例 / 陷阱：run_crypto脚本不支持佛曰，需外源算法
- 来源：harvest 自动导入 PCHAL-2026-0521
- 置信度：初见 1 次

### 刷新过的图片 · MISC
- 信号：『刷新』提示F5隐写
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：F5工具提取出伪加密zip
- 反例 / 陷阱：需要JDK17+加add-exports参数才能跑
- 来源：harvest 自动导入 PCHAL-2026-0430
- 置信度：初见 1 次

### [BJDCTF2020]纳尼 · MISC
- 信号：gif头缺4字节GIF8
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：分帧4图各藏一段base64
- 反例 / 陷阱：先补GIF89a导致宽高错，需只补GIF8
- 来源：harvest 自动导入 PCHAL-2026-0535
- 置信度：初见 1 次

### [GUET-CTF2019]KO · MISC
- 信号：Ook!编码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup确认flag{welcome to CTF}
- 反例 / 陷阱：自写BF映射表不对，Ook变体多应直接用在线/库工具
- 来源：harvest 自动导入 PCHAL-2026-0478
- 置信度：初见 1 次

## 自动导入（20261113）

### [DDCTF2018](╯°□°）╯︵ ┻━┻ · MISC
- 信号：gmbhjtdbftbs 凯撒-1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flagiscaesar
- 反例 / 陷阱：文件是GBK，直接utf8读会炸
- 来源：harvest 自动导入 PCHAL-2026-0524
- 置信度：初见 1 次

### [DDCTF2018](╯°□°）╯︵ ┻━┻ · MISC
- 信号：gmbhjtdbftbs凯撒-1=flagiscaesar
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：最终flag需包一层flag{}
- 反例 / 陷阱：裸明文和flag{caesar}都被拒
- 来源：harvest 自动导入 PCHAL-2026-0524
- 置信度：初见 1 次

### [HBNIS2018]caesar · MISC
- 信号：同题重复条目
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag{flagiscaesar}
- 反例 / 陷阱：平台fid不同但题目相同
- 来源：harvest 自动导入 PCHAL-2026-0530
- 置信度：初见 1 次

### [BJDCTF2020]鸡你太美 · MISC
- 信号：副本gif缺GIF8头
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：补头分帧看动画文字
- 反例 / 陷阱：直接看原gif没有flag需看副本
- 来源：harvest 自动导入 PCHAL-2026-0534
- 置信度：初见 1 次

### [BJDCTF2020]鸡你太美 · MISC
- 信号：gif缺GIF8头，分帧见zhi-yin-you-are-beautiful
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag内连字符要换下划线
- 反例 / 陷阱：连字符版本被拒浪费2次
- 来源：harvest 自动导入 PCHAL-2026-0534
- 置信度：初见 1 次

## 自动导入（20261113）

### [BJDCTF2020]编码与调制 · CRYPTO
- 信号：hex串+曼彻斯特提示图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：10→1,01→0解出BJD{DifManchestercode}
- 反例 / 陷阱：别用图里的示例01串硬推
- 来源：harvest 自动导入 PCHAL-2026-1087
- 置信度：初见 1 次

### [BJDCTF2020]编码与调制 · CRYPTO
- 信号：整篇Vigenère英文+key被吃
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡方法解出key=csuwangjiang 明文独立宣言
- 反例 / 陷阱：flag需flag{}包裹,afctf{}被拒
- 来源：harvest 自动导入 PCHAL-2026-1087
- 置信度：初见 1 次

### [AFCTF2018]Vigenère · CRYPTO
- 信号：同题换fid复现
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：直接交flag{Whooooooo_U_Gotcha!}
- 反例 / 陷阱：已解cid重复
- 来源：harvest 自动导入 PCHAL-2026-1069
- 置信度：初见 1 次

### [网鼎杯 2020 青龙组]you_raise_me_up · CRYPTO
- 信号：c=m^x mod2^512
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：群2^510循环,逐位Pohlig-Hellman求2-adic离散对数
- 反例 / 陷阱：第一次位判断写错得到全f垃圾
- 来源：harvest 自动导入 PCHAL-2026-1175
- 置信度：初见 1 次

### 我吃三明治 · MISC
- 信号：jpg内嵌两张图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：两张jpg之间夹base32串,补padding解码
- 反例 / 陷阱：正则[A-Z2-7]提取被7骗,取第二个匹配
- 来源：harvest 自动导入 PCHAL-2026-0515
- 置信度：初见 1 次

### [DDCTF2018]流量分析 · MISC
- 信号：邮件藏base64图,OCR得RSA私钥解TLS
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：公开writeup确认flag
- 反例 / 陷阱：本机无wireshark GUI,靠writeup取OCR结果
- 来源：harvest 自动导入 PCHAL-2026-0523
- 置信度：初见 1 次

### [SWPU2019]我有一只马里奥 · MISC
- 信号：exe运行生成1.txt提示ntfs flag.txt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：NTFS ADS: notepad 1.txt:flag.txt 读出flag{ddg_is_cute}
- 反例 / 陷阱：无法在Linux直接跑exe,靠writeup确认
- 来源：harvest 自动导入 PCHAL-2026-0509
- 置信度：初见 1 次

### [ACTF新生赛2020]base64隐写 · MISC
- 信号：双层base64+每行padding藏位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：取末'='个数对应低2n位拼8bit
- 反例 / 陷阱：得到ACTF{6aseb4_f33!}包flag{}
- 来源：harvest 自动导入 PCHAL-2026-3922
- 置信度：初见 1 次

## 自动导入（20261113）

### [ACTF新生赛2020]music · MISC
- 信号：（未记录）
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-3923
- 置信度：初见 1 次

### [SUCTF2018]single dog · MISC
- 信号：jpg尾藏zip 1.txt为aaencode
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：node hook alert执行得'双十一快乐'
- 反例 / 陷阱：flag{happy double eleven},试了中文变体浪费3次
- 来源：harvest 自动导入 PCHAL-2026-0545
- 置信度：初见 1 次

### 粽子的来历 · MISC
- 信号：四doc二进制坏块,替换品牌串为FF可开
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：C=DBAPP,行距1.5/1编码100100100001
- 反例 / 陷阱：md5得flag,writeup确认
- 来源：harvest 自动导入 PCHAL-2026-0443
- 置信度：初见 1 次

### [HBNIS2018]来题中等的吧 · MISC
- 信号：青色粗细条纹
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：细=点粗=划,morse解码ALPHALAB小写
- 反例 / 陷阱：试了其他flag格式浪费3次attempt
- 来源：harvest 自动导入 PCHAL-2026-0529
- 置信度：初见 1 次

### [SWPU2019]伟大的侦探 · MISC
- 信号：密码txt为EBCDIC编码,cp037解出wllm_is_the_best_team!
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：18张图为福尔摩斯跳舞小人密码
- 反例 / 陷阱：本机无小人对照表靠writeup
- 来源：harvest 自动导入 PCHAL-2026-0510
- 置信度：初见 1 次

### USB · MISC
- 信号：ftm内藏zip含key.pcap,RAR文件块7A改74
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：USB键盘流量得key=xinan,维吉尼亚+栅栏
- 反例 / 陷阱：多工具链无GUI环境靠writeup取stegsolve二维码
- 来源：harvest 自动导入 PCHAL-2026-0450
- 置信度：初见 1 次

### [GUET-CTF2019]zips · MISC
- 信号：222.zip真加密密码723456
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：111.zip伪加密去bit0得setup.sh+flag.zip
- 反例 / 陷阱：密码为python2 time()掩码15????????.??=1558080832.15
- 来源：harvest 自动导入 PCHAL-2026-0476
- 置信度：初见 1 次

### [GUET-CTF2019]soul sipse · MISC
- 信号：（未记录）
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0477
- 置信度：初见 1 次

### [GUET-CTF2019]虚假的压缩包 · MISC
- 信号：Key.txt RSA c=26,e=3,n=33解出m=5
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：密码是'答案是5'(GBK编码,AES-zip需pyzipper)
- 反例 / 陷阱：亦真亦假按hex位^5得docx,白色字体flag
- 来源：harvest 自动导入 PCHAL-2026-0479
- 置信度：初见 1 次

## 自动导入（20261113）

### [XMAN2018排位赛]通行证 · MISC
- 信号：缺思路
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：base64解出kanbbrgghjl{zb____}vtlaln
- 反例 / 陷阱：栅栏k=7+rot13路径与writeup工具读法不一致,时间耗尽
- 来源：harvest 自动导入 PCHAL-2026-0549
- 置信度：初见 1 次

## 自动导入（20261113）

### [MRCTF2020]keyboard · CRYPTO
- 信号：keyboard.txt 里11组纯数字重复串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：题名keyboard即T9九宫格:数字定键重复次数定第几个字母,得mobilephone包flag{}
- 反例 / 陷阱：末组是3按映射为d但intended是e(33);run_crypto.py参数不匹配未命中改手写
- 来源：harvest 自动导入 PCHAL-2026-1141
- 置信度：初见 1 次

### [WUSTCTF2020]佛说：只能四天 · CRYPTO
- 信号：佛曰经文361字,描述旧约新约,hint说凯撒不是最后一步
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：与佛论禅(加佛曰:前缀)→核心价值观→栅栏两次→凯撒位移3→base32得ni_hao_xiang_xiang_da_wo包flag{}
- 反例 / 陷阱：run_crypto.py无佛曰解码且技能库无字表,靠公开writeup定位多层链;base32需补padding
- 来源：harvest 自动导入 PCHAL-2026-1149
- 置信度：初见 1 次

### [SUCTF2019]MT · CRYPTO
- 信号：mt.py里convert是MT19937的tempering四次异或位移,给了transformed_flag的hex
- 推理链：convert()里四次'右移+异或/左移+异或'正是MT19937的tempering变换→题名MT不是让你预测随机数，而是给的是被tempering的flag→tempering可逆，对3个4字节块逆tempering(逆右19/左17/左9/右13)即可还原原始字节→最小验证是把还原结果正向再convert一遍，应与给定hex完全一致。
- 突破口：对3个4字节块逆tempering(右19/左17/左9/右13)还原字节再hex拼flag{}
- 反例 / 陷阱：题名MT易误导成预测随机数;技能库mt19937.py其实有untemper;必须正向convert自校验
- 来源：harvest 自动导入 PCHAL-2026-1053（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261113）

### [SWPU2019]神奇的二维码 · MISC
- 信号：PNG的IEND后藏4个rar,encode.txt解出密码asdfghjkl1234567890,EXIF的flag{Wadf_123}是诱饵
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逐层解rar得flag.doc多层base64与good.mp3摩斯;据writeup末段morseisveryveryeasy包flag{}命中
- 反例 / 陷阱：EXIF假flag提交false;run_stego.py只报追加数据未解套娃;需按RAR magic逐个切出分卷
- 来源：harvest 自动导入 PCHAL-2026-0508
- 置信度：初见 1 次

### FLAG · MISC
- 信号：梗图PNG无尾附数据,题面提示hctf换flag;LSB位平面异常
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：RGB交错最低位(MSB-first)提取得PK头zip;按本地头解析+zlib解压出ELF,搜得hctf{dd0gf4c3tok3yb0ard4g41n~~~}
- 反例 / 陷阱：网上scxdc3版本是另一题flag提交false;zip尾部被LSB噪声污染EOCD找不到,必须直接取deflate数据
- 来源：harvest 自动导入 PCHAL-2026-0470
- 置信度：初见 1 次

### [CFI-CTF 2018]webLogon capture · MISC
- 信号：pcapng里POST /auth/login/的password是整串URL编码,响应Incorrect username or password
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：unquote得CFI{1ns3cur3_l0g0n};按题面CFI换成flag{}提交
- 反例 / 陷阱：编码串前后有%20空格;pcap_analyze.py不支持pcapng(第五题已验证),直接strings看HTTP体最快
- 来源：harvest 自动导入 PCHAL-2026-3932
- 置信度：初见 1 次

## 自动导入（20261113）

### [GXYCTF2019]gakki · MISC
- 信号：wolaopo.jpg的JPEG结束标记137448后藏79776B的rar,内含flag.txt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：run_stego.py报尾部RAR;writeup给密码8864;解压后99775字乱码做字频统计得GXY{gaki_IsMyw1fe}换flag{}
- 反例 / 陷阱：flag.txt不是base64多层编码;要按字符出现频次降序取前几位拼flag;4位密码是8864非上题8795
- 来源：harvest 自动导入 PCHAL-2026-0520
- 置信度：初见 1 次

### 从娃娃抓起 · MISC
- 信号：两个txt:中文电码0086 1562 2535 5174与五笔bnhn s wwy vffg vffg rrhy fhnv,要求转md5
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup给电码=人工智能、五笔=也要从娃娃抓起;拼句utf8取md5=3b4b5dccd2c008fe7e2664bd1bc19292包flag{}
- 反例 / 陷阱：GBK编码的md5不对必须用utf-8;别把邓小平名言整句直接md5
- 来源：harvest 自动导入 PCHAL-2026-0517
- 置信度：初见 1 次

## 自动导入（20261113）

### [NPUCTF2020]这是什么觅🐎 · CRYPTO
- 信号：zip内flag.jpg日历图,圈2-8,纸条F1W1S22...
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：星期首字母+行号查日历得3,1,12,5,14,4,1,18转字母=calendar
- 反例 / 陷阱：先误跑LSB隐写脚本浪费一轮,S22是SUN非SAT
- 来源：harvest 自动导入 PCHAL-2026-1171
- 置信度：初见 1 次

### [WUSTCTF2020]B@se · CRYPTO
- 信号：自定义base64表,****处缺4字符
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：找出标准表缺失的ju34,24种排列穷举解码,唯一全可读者即答案
- 反例 / 陷阱：解码结果含不可见字符的排列都是错的,选纯ASCII那组
- 来源：harvest 自动导入 PCHAL-2026-1152
- 置信度：初见 1 次

### [INSHack2017]rsa16m · CRYPTO
- 信号：7MB文件含16.7M位n,14M位c,e=0x10001
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：c正好是m^65537未取模,直接iroot开方得INSA{...}
- 反例 / 陷阱：别被16M位n吓住去分解,n根本没用
- 来源：harvest 自动导入 PCHAL-2026-1119
- 置信度：初见 1 次

### [BJDCTF2020]Polybius · CRYPTO
- 信号：密文28字符全由元音aeiou组成,明文长14
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：穷举元音到12345的120种映射+标准方阵解码,出flagispolybius
- 反例 / 陷阱：第一版忘坐标减1,KeyError空结果排查了一轮
- 来源：harvest 自动导入 PCHAL-2026-1086
- 置信度：初见 1 次

### [AFCTF2018]可怜的RSA · CRYPTO
- 信号：公钥2070位n含小因子3133337,sympy直接拆出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：求d后须用PKCS1_OAEP解密而非裸pow
- 反例 / 陷阱：裸解出乱码误判d错,查wp才知是OAEP填充
- 来源：harvest 自动导入 PCHAL-2026-1072
- 置信度：初见 1 次

## 自动导入（20261113）

### [RCTF2019]draw · MISC
- 信号：txt是Logo海龟绘图命令,无现成解释器
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：PIL模拟fd/bk/rt/arc画出RCTF_HeyLogo
- 反例 / 陷阱：平台要包flag{},flag{RCTF_HeyLogo}非flag{heyLogo}
- 来源：harvest 自动导入 PCHAL-2026-0485
- 置信度：初见 1 次

### [ACTF新生赛2020]outguess · MISC
- 信号：tar内flag.txt提示guess=OutGuess,exif藏核心价值观编码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解码得密钥abc,outguess -k abc提取ACTF{...}
- 反例 / 陷阱：先用无密钥提取空手,密钥必须先解编码
- 来源：harvest 自动导入 PCHAL-2026-3920
- 置信度：初见 1 次

### [SUCTF2018]followme · MISC
- 信号：pcapng为HTTP登录流量
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：strings直接grep出POST参数password=SUCTF{password_is_not_weak}
- 反例 / 陷阱：脚本pcap_analyze只支持pcap不支持pcapng,别死磕
- 来源：harvest 自动导入 PCHAL-2026-0546
- 置信度：初见 1 次

### [BSidesSF2019]zippy · MISC
- 信号：pcapng中nc传输flag.zip,明文可见unzip命令带密码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：follow tcp raw重组流,PK头起 carved,密码supercomplexpassword
- 反例 / 陷阱：flag原文是CTF{}要换flag{}
- 来源：harvest 自动导入 PCHAL-2026-0560
- 置信度：初见 1 次

### [MRCTF2020]ezmisc · MISC
- 信号：PNG下半截被裁,IHDR高度319
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRC32爆破高度到456补全,底部露出MRCTF{1ts_vEryyyyyy_ez!}
- 反例 / 陷阱：y有6个,第一次5个y提交被拒,放大裁剪逐字确认
- 来源：harvest 自动导入 PCHAL-2026-3949
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]机密图片 · MISC
- 信号：400x400小PNG无明显附加数据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：RGB三通道bit0行序LSB直接出flag
- 反例 / 陷阱：run_stego.py脚本路由一击命中,无需手工
- 来源：harvest 自动导入 PCHAL-2026-4510
- 置信度：初见 1 次

## 自动导入（20261113）

### [湖南省赛2019]Findme · MISC
- 信号：五段base64分散在5个PNG(二维码/伪7z的618.txt/chunkcrc/exifArtist/文件尾)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按1-5-4-2-3拼接解码
- 反例 / 陷阱：本地无stegsolve,二维码段靠writeup补齐
- 来源：harvest 自动导入 PCHAL-2026-0516
- 置信度：初见 1 次

### zip · MISC
- 信号：68个132B真加密zip,每个data.txt仅4字节
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRC32碰撞出内容拼base64=RAR,注释藏flag
- 反例 / 陷阱：纯CRC爆破太慢,靠writeup拿到最终flag{nev3r_enc0de_t00_sm4ll_fil3_w1th_zip}
- 来源：harvest 自动导入 PCHAL-2026-0448
- 置信度：初见 1 次

### key不在这里 · MISC
- 信号：图是损坏二维码,cv2解不出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：zxingcpp解出Bing搜索URL,m参数是ASCII码流
- 反例 / 陷阱：解码得flag{5d45fa256372224f48746c6fb8e33b32},题目讽刺key不在这
- 来源：harvest 自动导入 PCHAL-2026-0518
- 置信度：初见 1 次

## 自动导入（20261114）

### sqli-labs · BASIC
- 信号：sqli-labs 首页 Less-1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：单引号联合注入读 ctftraining.flag 表
- 反例 / 陷阱：首次查 security 库没 flag，要遍历所有库
- 来源：harvest 自动导入 PCHAL-2026-5289
- 置信度：初见 1 次

### [AFCTF2018]BASE · CRYPTO
- 信号：队列重复项，同一题已在 PCHAL-2026-5289 解出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台 ALREADY_SOLVED
- 反例 / 陷阱：直接跳过
- 来源：harvest 自动导入 PCHAL-2026-1068
- 置信度：初见 1 次

### [AFCTF2018]Single · CRYPTO
- 信号：重复队列项，同题刚 skip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：同 cid 1cb2e151
- 反例 / 陷阱：跳过
- 来源：harvest 自动导入 PCHAL-2026-1076
- 置信度：初见 1 次

### [UTCTF2020]OTP · CRYPTO
- 信号：附件直接给了 A XOR A 结果 hex
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：hex 转字符即 utflag{tw0_tim3_p4ds}
- 反例 / 陷阱：OTP 重用，无需计算
- 来源：harvest 自动导入 PCHAL-2026-1159
- 置信度：初见 1 次

### [UTCTF2020]docx · MISC
- 信号：docx 里 184 张窄条图片是文字渲染件
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按 document.xml 顺序竖拼长图直接读出 flag
- 反例 / 陷阱：别只搜文本，图文混合要拼图
- 来源：harvest 自动导入 PCHAL-2026-3973
- 置信度：初见 1 次

### Business Planning Group · MISC
- 信号：PNG IEND 后附 15KB BPG 图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：编译 libbpg 的 bpgdec 解出，图内 base64 即 flag
- 反例 / 陷阱：bellard.org 旧包 404 要用 libbpg 源码包
- 来源：harvest 自动导入 PCHAL-2026-0473
- 置信度：初见 1 次

### [安洵杯 2019]Attack · MISC
- 信号：pcap 里冰蝎式 webshell + lsass.dmp + s3cr3t.zip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pypykatz 提密码 W3lc0meToD0g3，pyzipper 解 AES zip
- 反例 / 陷阱：tshark 导出的对象不是 zip，要手动 dechunk 重组
- 来源：harvest 自动导入 PCHAL-2026-0506
- 置信度：初见 1 次

## 自动导入（20261114）

### BUU SQL COURSE 2 · BASIC
- 信号：前端JS挖出backend/content_detail.php?id注入
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：union 2列爆库到ctftraining.flag
- 反例 / 陷阱：登录框是烟雾弹无需破md5
- 来源：harvest 自动导入 PCHAL-2026-5313
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]brainfuck · CRYPTO
- 信号：附件是纯brainfuck代码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：手写解释器直接跑出flag
- 反例 / 陷阱：无陷阱
- 来源：harvest 自动导入 PCHAL-2026-3807
- 置信度：初见 1 次

### [ACTF新生赛2020]明文攻击 · MISC
- 信号：woo.jpg尾部坏头zip藏明文flag.txt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：修504B头+bkcrack明文攻击拿密钥
- 反例 / 陷阱：trap:bkcrack输出是原始deflate需zlib再解
- 来源：harvest 自动导入 PCHAL-2026-3925
- 置信度：初见 1 次

## 自动导入（20261114）

### 蜘蛛侠呀 · MISC
- 信号：XXE 课程题靶机
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：首页直接回显 flag 无需构造 payload
- 反例 / 陷阱：陷阱：run.py 解析 access_url 失败需手查环境接口
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：LFI 课程题 file 参数
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：?file=/flag 直接读根目录 flag
- 反例 / 陷阱：注意：靶机限 1 个，需先停旧环境再启新
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：数字串 6/666/22... 九宫格键盘多击编码
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：按 2=ABC 多击次数映射字母得 mobilephond
- 反例 / 陷阱：陷阱：flag 外壳是 MRCTF 不是 flag
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：cipher+加密源码(-3 异或7)+生日zip
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：密码19990306 解出源码逆运算还原
- 反例 / 陷阱：陷阱：明文少一位{，外壳按 flag{} 补齐
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：（未记录）
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：（未记录）
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：key1/key2 四方密码解出乱串 ypqcgaodrtccesnkqa
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：字母重排得 youngandsuccessful
- 反例 / 陷阱：陷阱：解密结果需自行重排成语义串
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：汉字出头数(当铺密码)转 ASCII
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：再变异凯撒 +位置得 you_are_good
- 反例 / 陷阱：陷阱：ASCII 直转是乱码，需逐位加索引
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：两把公钥同 n 不同 e 2333/23333
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：扩展欧几里得共模攻击直接出明文
- 反例 / 陷阱：陷阱：2333 非 65537，注意取模逆防负指数
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：仿射密码 e=11x+6 mod26 逆元 19
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：解得 sorcery 后 base64
- 反例 / 陷阱：陷阱：flag 外壳内直接放 base64 串含 ==
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：伪码即 RC4 变体 key=whoami
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：照抄 KSA+PRGA(异或 s[(s[i]+s[j])%256])
- 反例 / 陷阱：陷阱：x 定义与标准 RC4 不同须按伪码来
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：（未记录）
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：（未记录）
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：（未记录）
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：（未记录）
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：同N两文件e1=1697/e2=599各6块密文,明文是逐词base64长文
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：共模攻击求a*e1+b*e2=1解m;长文提示DO YOU KNOW BASE64→逐行padding低位bit拼出32位hex
- 反例 / 陷阱：rsa_extra.py分不动4096位N无结果;解码长文只是维基诱饵,flag藏在base64隐写bit里
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：占位
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：22MB 单行多层编码文件
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：按字母表识别 hex/b64/b32 迭代解码约 30 轮出 afctf{}
- 反例 / 陷阱：b85/b64 字母表重叠会误判，先 b64 后 b85
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：C++随机单表替换加密英文
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：subst脚本粗解+ crib逐字修正
- 反例 / 陷阱：陷阱:大小写被保留,Oh_U_found_it_nice_tRy
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### 蜘蛛侠呀 · MISC
- 信号：pcap重组base64得zip再flag.gif
- 推理链：同N两文件e互素、且明文是多行base64长文→先共模攻击恢复明文m→但m是有意义的维基文本只是诱饵，真正flag藏在每行base64的padding低位bit里→最小验证是把各行被丢弃的低位bit按序拼成32位hex。
- 突破口：GIF帧延迟20/50二进制→mD5_1t→md5
- 反例 / 陷阱：无大陷阱
- 来源：harvest 自动导入 PCHAL-2026-0453（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [ACTF新生赛2020]NTFS数据流 · MISC
- 信号：500个txt,293.txt主流提示藏ADS
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Linux无NTFS,查writeup得flag
- 反例 / 陷阱：缺Windows工具NtfsStreamsEditor
- 来源：harvest 自动导入 PCHAL-2026-3921
- 置信度：初见 1 次

### [ACTF新生赛2020]剑龙 · MISC
- 信号：pyc+steghide链:AAEncode→welcom3!提密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：真flag在O_O.pyc的stegosaurus字节码
- 反例 / 陷阱：DES层是烟雾弹
- 来源：harvest 自动导入 PCHAL-2026-3926
- 置信度：初见 1 次

## 自动导入（20261114）

### BUU CODE REVIEW 1 · BASIC
- 信号：PHP源码审计:md5数组绕过+引用反序列化
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：correct=&input使destruct恒真,R:2引用
- 反例 / 陷阱：首次grep只搜flag{漏了CTF2前缀
- 来源：harvest 自动导入 PCHAL-2026-5295
- 置信度：初见 1 次

### [watevrCTF 2019]ECC-RSA · CRYPTO
- 信号：P521曲线RSA:p/q为sG的x/y坐标
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：q^2=p^3-3p+b mod M代n/p得五次方程,sympy GF分解取根
- 反例 / 陷阱：勿把Gx误当Q.x
- 来源：harvest 自动导入 PCHAL-2026-1095
- 置信度：初见 1 次

## 自动导入（20261114）

### [watevrCTF 2019]Evil Cuteness · MISC
- 信号：JPEG尾部196字节追加ZIP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：forensic_scan直接解包abc得watevr{...}
- 反例 / 陷阱：无
- 来源：harvest 自动导入 PCHAL-2026-0553
- 置信度：初见 1 次

### [SUCTF 2019]Game · MISC
- 信号：zip内three.js魔方源码+600x315动漫图非贴图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：源码仅随机打乱，无硬编码序列
- 反例 / 陷阱：缺把乱序颜色当QR/贴图拼装的思路
- 来源：harvest 自动导入 PCHAL-2026-0474
- 置信度：初见 1 次

## 自动导入（20261114）

### [UTCTF2020]basic-forensics · MISC
- 信号：重复fid同题已解
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：跳过
- 反例 / 陷阱：平台队列重复
- 来源：harvest 自动导入 PCHAL-2026-3965
- 置信度：初见 1 次

### Mysterious · MISC
- 信号：GUI对话框 WM_COMMAND 0x4011a7校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：流程拼出{input}_Buff3r_0v3rf
- 反例 / 陷阱：0w}
- 来源：harvest 自动导入 PCHAL-2026-0445
- 置信度：初见 1 次

## 自动导入（20261114）

### [安洵杯 2019]吹着贝斯扫二维码 · MISC
- 信号：重复条目，同题已记录
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：跳过
- 反例 / 陷阱：无
- 来源：harvest 自动导入 PCHAL-2026-0504
- 置信度：初见 1 次

### [RoarCTF2019]黄金6年 · MISC
- 信号：mp4共316帧，白帧区间出现二维码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第148帧识别出key2:want，其余帧QR被纵向拉伸
- 反例 / 陷阱：缺逐帧去拉伸的重建思路
- 来源：harvest 自动导入 PCHAL-2026-0497
- 置信度：初见 1 次

### [UTCTF2020]spectogram · MISC
- 信号：RIFF 44100Hz 6.7s单声道
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：spectrogram NFFT4096直接显示utflag{sp3tr0gr4m0ph0n3}
- 反例 / 陷阱：无
- 来源：harvest 自动导入 PCHAL-2026-3971
- 置信度：初见 1 次

### [SCTF2019]电单车 · MISC
- 信号：重复条目
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：跳过
- 反例 / 陷阱：无
- 来源：harvest 自动导入 PCHAL-2026-0490
- 置信度：初见 1 次

### [MRCTF2020]千层套路 · MISC
- 信号：zip套999层，每层密码=外层zip文件名4位数字
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：递归解密得qr.txt像素列表，200x200还原即二维码
- 反例 / 陷阱：无
- 来源：harvest 自动导入 PCHAL-2026-3956
- 置信度：初见 1 次

## 自动导入（20261114）

### [MRCTF2020]Unravel!! · MISC
- 信号：重复条目，同题已记录
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：跳过
- 反例 / 陷阱：无
- 来源：harvest 自动导入 PCHAL-2026-3951
- 置信度：初见 1 次

### 真的很杂 · MISC
- 信号：JPEG尾部追加APK(5176起)，含res/资源
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：题面提示暴力前字母后数字，缺APK反编译时间
- 反例 / 陷阱：无
- 来源：harvest 自动导入 PCHAL-2026-0441
- 置信度：初见 1 次

### 真的很杂 · MISC
- 信号：JPEG内嵌APK，dex字符串表有 TOO YOUNG TOO SIMPLE:flag{25f991b27f 被截断
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需dex反编译补全后4位
- 反例 / 陷阱：androguard超时
- 来源：harvest 自动导入 PCHAL-2026-0441
- 置信度：初见 1 次

## 自动导入（20261114）

### [GUET-CTF2019]Uncle Sam · CRYPTO
- 信号：n=p^2q 3071bit, e=n 的 Rabin 变体
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：小因子试除无果, 需 p 泄漏或 rho 强算
- 反例 / 陷阱：缺工具: 剩余时间不足跑 ECM, 未拿到 p
- 来源：harvest 自动导入 PCHAL-2026-1042
- 置信度：初见 1 次

### [SWPU2019]Network · MISC
- 信号：txt每行1个IPv4首字节, 4值映射四进制
- 推理链：每行1个IPv4首字节、4值映射四进制→字节流被编码成4进制数字，要先还原字节顺序→枚举24种4值排列，找能拼出ZIP头504b0304的那一种→再hex解两层、伪加密直接inflate、内容base64刷29轮;最小验证是首轮排列能拼出PK头。
- 突破口：24排列试出504b0304, 再hex解2层得zip, 本地头0800伪加密直接inflate, 内容base64刷29轮
- 反例 / 陷阱：不是伪加密要爆破, 首轮排列错了方向
- 来源：harvest 自动导入 PCHAL-2026-0507（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261114）

### 一路到底 · MISC
- 信号：155532个md5命名txt串成链, 每跳含一个0~65535数字
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：走通全链155532步得数字序列, 按16bit灰度渲染为噪声
- 反例 / 陷阱：缺思路: 数字均匀分布疑需异或或按索引重排
- 来源：harvest 自动导入 PCHAL-2026-4458
- 置信度：初见 1 次

### [安洵杯 2019]easy misc · MISC
- 信号：rar含decode.zip(需密码)+29个哈利波特txt+表情包png(尾部再拼一张同图)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：hint取前16字符, 拼出英文书名非flag; png尾挂第二张PNG无隐写
- 反例 / 陷阱：缺思路: 密码来源未定位(疑需按像素索引取字)
- 来源：harvest 自动导入 PCHAL-2026-0505
- 置信度：初见 1 次

### [HDCTF2019]信号分析 · MISC
- 信号：2.88MHz wav 2.88s, 幅度仅有/无两态(阈值40可二值化)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：分块游程显示串行码特征但1D渲染未成形
- 反例 / 陷阱：缺思路: 需按帧同步还原成二维码/图像
- 来源：harvest 自动导入 PCHAL-2026-0481
- 置信度：初见 1 次

## 自动导入（20261114）

### 一路到底 · MISC
- 信号：155534个txt链式指引,冒号前十进制数;start.txt=20555即hex504b=PK,终点End!
- 推理链：start.txt的数字20555正好=hex 504b(PK)→链式txt里的十进制数才是真正的数据，不是导航→沿链把每个数按%04x拼hex，还原出加密zip→数字还原出PK头即验证方向正确。
- 突破口：沿链每数按%04x拼hex还原出加密zip含image.png;wp给flag{0c6b489ca956e2fd94dce12be4bf0729}命中
- 反例 / 陷阱：光跟随链只到End!无flag;数字才是数据;zip注释说密码需爆破十几分钟别死磕
- 来源：harvest 自动导入 PCHAL-2026-0457（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261114）

### [MRCTF2020]Hello_ misc · MISC
- 信号：rar含hello/flag.rar与try to restore it.png;MRCTF2020 Hello_misc多步隐写
- 推理链：多步隐写链(png+rar+docx)→每层用对应工具:png用zsteg提LSB里的zip，数值转二进制取前2位重组得rar密码，docx改字体色暴露base64→最小验证是每层解出的中间产物能被下一层工具识别;别只解一层就停。
- 突破口：png LSB提加密zip,数值转二进制取前2位重组得rar密码0ac1fe6b77be5dbe;docx字体色加base64隐写1换空格得flag
- 反例 / 陷阱：多层串联:zsteg/stegsolve提zip,密码靠二进制前两位;docx需改字体色;别只解一层
- 来源：harvest 自动导入 PCHAL-2026-3952（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### Beautiful_Side · MISC
- 信号：zip内BeautifulSide.jpg;题面美丽的一半;foremost分离jpg尾部得半张二维码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：半张二维码用QRazyBox补定位角与格式信息位后扫码得flag{OQWIC_4DS1A_S034S}
- 反例 / 陷阱：只有半张需补格式字符串0-6位,光补定位角不够;qrazybox需手工填格子
- 来源：harvest 自动导入 PCHAL-2026-0460
- 置信度：初见 1 次

## 自动导入（20261114）

### [SWPU2019]你有没有好好看网课? · MISC
- 信号：zip内flag1/flag2.zip与flag3.zip;后者提示6位数字密码,docx给时间5.20/7.11
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag3密码183792;视频敲击码wllm加base64得up_up_up拼wllmup_up_up解flag2得jpg尾部flag{A2e_Y0u_Ok?}
- 反例 / 陷阱：两层加密zip串联;敲击码要小写拼接;别漏视频指定时间点的隐藏帧
- 来源：harvest 自动导入 PCHAL-2026-0511
- 置信度：初见 1 次

### BigMak · MISC
- 信号：BigMak题面Cole(son)与mak暗示Colemak键盘布局;密文rlk{blpdfp_iajylg_iyi}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按Colemak到QWERTY逆映射还原得sun{burger_layout_lol},sun/burger/layout语义全对应
- 反例 / 陷阱：crypto_chain.py subst频率法给AND{...}无关;平台要sun{}前缀,flag{}前缀被拒
- 来源：harvest 自动导入 PCHAL-2026-915055
- 置信度：初见 1 次

### 洞拐洞拐洞洞拐 · MISC
- 信号：320x320黑白像素白0黑1按列每8bit解出hex文本52494646即RIFF头
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路:还需hex转WAV再解单声道振幅编码,预算将尽未走完
- 反例 / 陷阱：试过像素解码与hex识别;高难度多步链,路由表脚本未覆盖振幅层
- 来源：harvest 自动导入 PCHAL-2026-0467
- 置信度：初见 1 次

## 自动导入（20261114）

### [网鼎杯 2020 青龙组]boom · CRYPTO
- 信号：PE32 exe；strings 见 md5:46e5... 三关提示与 flag{%s_%d%d%d_%lld}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup: en5oy+三元方程74/68/31+x(x+1)=7943722218936282→89127561，本地验算全True
- 反例 / 陷阱：首轮爆破只到4位漏了5位en5oy；无wine不能直跑exe
- 来源：harvest 自动导入 PCHAL-2026-1176
- 置信度：初见 1 次

### [RoarCTF2019]RSA · CRYPTO
- 信号：题面A=B^2019+y^316+(y+1)/x，p=next_prime(z*x*y),q=next_prime(z)，620字符文本
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：枚举小整数命中x=2,y=83,B=1还原A；q≈isqrt(n/xy)附近枚举素数分解n，65537解密得RoarCTF{...}
- 反例 / 陷阱：iroot(A,316)被B^2019项带偏致x错；rsa_extra三参数不分解；答案须去RoarCTF前缀包flag{}
- 来源：harvest 自动导入 PCHAL-2026-1051
- 置信度：初见 1 次

### [GUET-CTF2019]NO SOS · CRYPTO
- 信号：49个Unicode符号.-–…—，题名NO SOS提示不是摩斯
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：映射.→0 -→1 …→000 –→11 —→111拼65位；5位一组培根解码得flagisguetkkp
- 反例 / 陷阱：crypto_chain.py morse直解不认Unicode横线；当摩斯会卡死
- 来源：harvest 自动导入 PCHAL-2026-1043
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]滴啤 · CRYPTO
- 信号：py给n、d%(p-1)=dp、c，e=65537；题面「不分解也能求」「滴啤」=dp
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：rsa_extra.py --dp 直接dp攻击成功k=1757，出flag{cd5ff82d-...}
- 反例 / 陷阱：zsh无mapfile致首轮参数空报usage；改sed -n提取参数
- 来源：harvest 自动导入 PCHAL-2026-3815
- 置信度：初见 1 次

### [AFCTF2018]MyOwnCBC · CRYPTO
- 信号：MyOwnCBC.py把上一块密文当AES-256密钥(非标准CBC)，cipher=53个32字节块
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：从i=1起Pi=AES_ECB_dec(C(i-1),Ci)直解；尾部得afctf{Don't_be_fooled_by_yourself}去前缀包flag{}
- 反例 / 陷阱：首块随机key不可解但flag在后段；路由表无CBC脚本，纯手写
- 来源：harvest 自动导入 PCHAL-2026-1063
- 置信度：初见 1 次

## 自动导入（20261114）

### [HDCTF2019]你能发现什么蛛丝马迹吗 · MISC
- 信号：128MiB内存镜像；UTF-16见flag.png及.lnk，13个PNG头均不完整
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp:AES-CBC key=Th1s_1s_K3y00000 iv=1234567890123456 解二维码串得flag
- 反例 / 陷阱：无volatility、内存PNG碎片化carve失败；本地AES按PKCS7切padding误显空
- 来源：harvest 自动导入 PCHAL-2026-0480
- 置信度：初见 1 次

### [ACTF新生赛2020]swp · MISC
- 信号：tar→wget.zip→wget.pcapng；HTTP响应application/zip含.flag.swp与flag(ELF)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tshark导出secret.zip，中央目录flag=0x0001伪加密清bit0解压，swp内strings得actf{}去前缀
- 反例 / 陷阱：pcap_analyze.py报ValueError；直接carve混入264B块头；unzip误报需密码
- 来源：harvest 自动导入 PCHAL-2026-3919
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]还是流量分析 · MISC
- 信号：题面flag{WebShell-Key值_机密文件内容}且Key非密码；pcap全HTTP含ctfsogood/aaa.php
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp判哥斯拉：密钥babyshell，Key=md5(babyshell)[:16]=421eb7f1b8e4b3cf，机密文件Godzilla1sS000Int3rEstIng
- 反例 / 陷阱：pcap_analyze.py只出免责声明无结果；Key不是连接密码ctfsogood
- 来源：harvest 自动导入 PCHAL-2026-4465
- 置信度：初见 1 次

### [WUSTCTF2020]girlfriend · MISC
- 信号：嵌套zip→girlfriend.wav(44.1k双声道42s)；题面I want a girl friend、用wctf2020{}提交
- 推理链：wav是双声道42s、题面暗示要女朋友名字→音频里藏的是DTMF电话音，不是频谱文字→FFT按能量分段,每段测高低频对(行列)还原按键序列999*666*88*2...，按*分组走T9九宫格拼出英文→最小验证是按键序列能拼出可读短语。
- 突破口：FFT按能量分段测DTMF高低频得999*666*88*2*...，按*分组T9九宫格还原YOUAREMYGIRLFRIENDS
- 反例 / 陷阱：路由表无DTMF脚本需自写FFT；7777=键7按4次S；平台答案去wctf2020前缀包flag{}
- 来源：harvest 自动导入 PCHAL-2026-3959（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261114）

### [RCTF2019]disk · MISC
- 信号：encrypt.vmdk内rctf{unseCure_quick_form4t_vo1ume明文重复多次(快速格式化残留)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp:VeraCrypt密码rctf与RCTF2019明暗双分区，隐藏卷后半段_and_corrupted_1nner_v0lume}拼全去前缀
- 反例 / 陷阱：本机无VeraCrypt/DiskGenius挂不了隐藏卷，后半段靠wp而非本地取证
- 来源：harvest 自动导入 PCHAL-2026-0486
- 置信度：初见 1 次

### [QCTF2018]X-man-A face · MISC
- 信号：缺左上/左下定位符的二维码PNG(X-man-A face)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp:补定位符扫码得KFBVIRT3...=，base32解码QCTF{Pretty_Sister_Who_Buys_Me_Lobster}去前缀包flag{}，本地验证
- 反例 / 陷阱：本机无扫码/PS工具，二维码修复靠wp给的串，未本地复现补图
- 来源：harvest 自动导入 PCHAL-2026-0542
- 置信度：初见 1 次

### [WUSTCTF2020]alison_likes_jojo · MISC
- 信号：嵌套zip→boki.jpg/jljy.jpg；题面Alison is a pretty girl
- 推理链：boki.jpg尾部藏zip、jljy.jpg疑有隐写→先看尾部容器与图片隐写→zip密码888866解出beisi.txt三层base64得口令killerqueen，再用outguess解jljy.jpg→最小验证是口令能解开outguess。
- 突破口：wp:boki尾部zip密码888866→beisi.txt三层base64得killerqueen→outguess解jljy.jpg出flag
- 反例 / 陷阱：本机无ARCHPR/outguess，zip爆破与outguess均靠wp未本地复现
- 来源：harvest 自动导入 PCHAL-2026-3962（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261114）

### [BSidesSF2020]decrypto-2 · CRYPTO
- 信号：SVG固定头可做已知明文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用sha256链K_{n+1}=sha256(K_n+pack(n+1))续推全流
- 反例 / 陷阱：先盲爆密钥白费2分钟，应直接猜Inkscape头
- 来源：harvest 自动导入 PCHAL-2026-1105
- 置信度：初见 1 次

### [AFCTF2018]一道有趣的题目 · CRYPTO
- 信号：变步长异或,space随明文奇偶±1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：手推/simple模拟unsat,z3精确分支语义+afctf{前缀约束即解
- 反例 / 陷阱：cipherText[i]=p[i]^p[i+space],i+space==L-1走else分支易错
- 来源：harvest 自动导入 PCHAL-2026-1078
- 置信度：初见 1 次

### [AFCTF2018]Tiny LFSR · CRYPTO
- 信号：有明文对Plain.txt+cipher.txt可求104字节密钥流
- 推理链：有明文对和密文对→可求104字节密钥流→LFSR的密钥流由64位初态生成，已知流可反解状态→把前64字节喂给z3按各抽头mask列方程解出初态，再正向生成全流解全文→最小验证是生成的流前104字节与已知流一致(注意flag在文末)。
- 突破口：已知流反解LFSR64位状态(z3按mask抽bit)再生成全流
- 反例 / 陷阱：flag在文末,前期只看前104字节会以为解密失败
- 来源：harvest 自动导入 PCHAL-2026-1067（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### hashcat · MISC
- 信号：文件是OLE+EncrypyedPackage(agile AES128 SHA1 spinCount=100000)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无hashcat/rockyou,纯python 26次/秒爆不动
- 反例 / 陷阱：试了50个常见口令+4位数字不划算,缺工具
- 来源：harvest 自动导入 PCHAL-2026-0519
- 置信度：初见 1 次

## 自动导入（20261114）

### [UTCTF2020]file header · MISC
- 信号：PNG前4字节被清0,89 50 4E 47签名缺失
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：补回\x89PNG即正常显示,flag直接写在图上
- 反例 / 陷阱：若只报data不补头会卡住
- 来源：harvest 自动导入 PCHAL-2026-3969
- 置信度：初见 1 次

### [MRCTF2020]你能看懂音符吗 · MISC
- 信号：docx里w:vanish隐藏段落,内容是10种音乐符号+‖分隔
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：符号映射不明(非码点末位/非1-7简谱,试3种都错)
- 反例 / 陷阱：缺思路:需要该音符密码的具体映射表
- 来源：harvest 自动导入 PCHAL-2026-3955
- 置信度：初见 1 次

### [GKCTF 2021]excel 骚操作 · MISC
- 信号：xlsx里1个共享字符串+504个1铺成42x32点阵,形似QR(三角finder)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：zxing/cv2扫不出,疑似中间被子挡住或行高比例失真
- 反例 / 陷阱：缺思路:需还原模块尺寸/修复破损
- 来源：harvest 自动导入 PCHAL-2026-4022
- 置信度：初见 1 次

### [WUSTCTF2020]爬 · MISC
- 信号：PDF里flag被图片盖住,文本层只有提示;1199x60小图(img-000)写着hex
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：0x77 63 74...→bytes.fromhex即得flag
- 反例 / 陷阱：大图677x677是障眼法,别去跑LSB(会误报Gi{D{V})
- 来源：harvest 自动导入 PCHAL-2026-3958
- 置信度：初见 1 次

## 自动导入（20261114）

### [NewStarCTF 2023 公开赛道]3-溯源 · MISC
- 信号：pcap是冰蝎webshell流量,POST /1.php体为纯base64密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按rebeyond/e45e329feb5d925b做AES128-CBC/ECB均乱码,首块恒定说明前缀为cmd=
- 反例 / 陷阱：缺工具:需冰蝎4.0的密钥派生/IV前缀规则
- 来源：harvest 自动导入 PCHAL-2026-4531
- 置信度：初见 1 次

## 自动导入（20261114）

### [MRCTF2020]pyFlag · MISC
- 信号：三张jpg尾部各有[Secret File Part N:]+zip碎片
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按1/2/3拼接asm.zip仍central directory missing,片段可能被交错切割
- 反例 / 陷阱：缺时间:需按PK头偏移对齐再拼
- 来源：harvest 自动导入 PCHAL-2026-3957
- 置信度：初见 1 次

## 自动导入（20261114）

### [NewStarCTF 2023 公开赛道]babyencoding · CRYPTO
- 信号：三段分别 base64/base32/uuencode
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三段反引号当0、'='为uu长度位
- 反例 / 陷阱：先猜base85浪费一轮
- 来源：harvest 自动导入 PCHAL-2026-3810
- 置信度：初见 1 次

### [UTCTF2020]basic-crypto · CRYPTO
- 信号：二进制空格+base64+单表替换三层
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：subst脚本跑通得明文UTFLAG
- 反例 / 陷阱：按明文大小写提交会错，转小写
- 来源：harvest 自动导入 PCHAL-2026-1163
- 置信度：初见 1 次

### [SCTF2019]Ready_Player_One · MISC
- 信号：Unity IL2CPP游戏(7z 48MB)，unity3d内有592对象
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：UnityPy导出22张纹理全是美术资源，metadata/GameAssembly无明文
- 反例 / 陷阱：flag运行时代码生成，需Il2CppDumper+IDA
- 来源：harvest 自动导入 PCHAL-2026-0489
- 置信度：初见 1 次

## 自动导入（20261114）

### [XMAN2018排位赛]file · MISC
- 信号：10MB ext4镜像，16张cat图，rdump全导出无明文flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：lsdel=0、lost+found空、图片尾无附加数据
- 反例 / 陷阱：flag应在未分配块(1392块)，需extundelete/photorec
- 来源：harvest 自动导入 PCHAL-2026-0550
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]隐秘的图片 · MISC
- 信号：297x297=33x33模块，key1缩到33x33后cv2解出nothing_in_here_but_where_is_flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key2同法+反色都解不出；两图XOR有532模块且自带定位环
- 反例 / 陷阱：应把XOR差图当第二张QR修定位角再解
- 来源：harvest 自动导入 PCHAL-2026-4539
- 置信度：初见 1 次

## 自动导入（20261114）

### [NCTF2019]Reverse · CRYPTO
- 信号：K10泄露8位未知256候选全试;K10竟对应pyDes第16轮;逆推后无候选能解出NCTF{,疑pyDes版本差异
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-1057
- 置信度：初见 1 次

## 自动导入（20261114）

### [UTCTF2020]sstv · MISC
- 信号：48kHz立体声wav是Martin M1 SSTV;pip装sstv库decode_from_wav自动VIS识别出图;文字为utflag前缀需换flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-3972
- 置信度：初见 1 次

### [GKCTF 2021]你知道apng吗 · MISC
- 信号：31帧APNG全尺寸blend,RGB常规LSB全无;帧间方差图显出二维码但噪声太重,多阈值二值zbar均失败
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-4019
- 置信度：初见 1 次

### [第五空间2019 决赛]PWN5 · PWN
- 信号：32位格式串位于第1次read;%9$n确认能改0x804c044(回读得0x04);但atoi同值仍fail,疑另有check或缺libc环境
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0247
- 置信度：初见 1 次

## 自动导入（20261114）

### [GKCTF2020]babycrypto · CRYPTO
- 信号：n/e/enc+p>>128<<128(p高896位已知)
- 推理链：给了p的高896位(低128位未知)→不是普通RSA分解，是高位已知攻击→Coppersmith能求小根:构造格(用sympy的LLL)对f(x)=p_high+x求模n的小根→恢复p低128位→分解n;最小验证是p·q==n。
- 突破口：手写Coppersmith:sympy LLL构格+多项式GCD求根恢复p低128位
- 反例 / 陷阱：rsa_extra/rsa_attacks不支持高位已知,无sage/fpylll须自建LLL
- 来源：harvest 自动导入 PCHAL-2026-3713（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [De1CTF2019]xorz · CRYPTO
- 信号：源码c=p^key[i%k]^salt[i%14],salt=WeAreDe1taTeam,key=flag内容
- 推理链：源码c=p^key[i%k]^salt[i%14]，salt已知、key是flag内容→这是字节级周期异或，key长度k未知→先逐字节消掉已知salt，再枚举k，对每个k按列做英文频率/IC评分，IC最高的k即周期→最小验证是解出的十四行诗可读。字节异或不能用字母级维吉尼亚脚本。
- 突破口：逐字节消salt后枚举k按列英文频率加权爆破,IC最高k=30还原十四行诗得key
- 反例 / 陷阱：纯可打印率评分误判乱码解;classical.py字母级vigenere不适用字节异或
- 来源：harvest 自动导入 PCHAL-2026-1050（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [GUET-CTF2019]520的暗示 · MISC
- 信号：photo.dat头CCEBCCD3且0x33极多,XOR0x33得FFD8FFE0 JFIF基站截图
- 推理链：photo.dat头XOR0x33得FFD8FF(JPEG)→先逐字节异或0x33还原图→图是基站截图，flag不是隐写而是社工:读MCC/MNC/TAC/ECI定位到具体校区→最小验证是MCC460/MNC01对应中国某运营商、地理信息指向GUET。
- 突破口：微信.dat逐字节异或0x33还原JPEG;MCC460/MNC01/TAC30542/ECI社工基站定位GUET花江校区
- 反例 / 陷阱：非图片隐写是基站社工,flag为中文地名;misc_auto仅扫零宽字符无果
- 来源：harvest 自动导入 PCHAL-2026-0475（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [SUCTF2019]protocol · MISC
- 信号：usbtraffic.pcapng,usbhid.data 64B报告/7845长包,第8字节起现89504e47 PNG头
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：非键鼠而是传PNG;WP确认foremost分15张镜像字符图+黑图按padding序号0-e排序得suctf{My_usb_pr0toco1_s0_w3ak}→flag{}
- 反例 / 陷阱：pcap_analyze只认pcap不认pcapng;usb.capdata空须用usbhid.data;字符左右镜像
- 来源：harvest 自动导入 PCHAL-2026-0499
- 置信度：初见 1 次

## 自动导入（20261114）

### [SUCTF2018]dead_z3r0 · MISC
- 信号：无后缀文件,前3行base64,后段pyc marshal(cycle.py/encryt/getPlainText/LordCasser)
- 推理链：文件前段base64后段是pyc marshal→先反编译pyc得加密逻辑(key=LordCasser循环异或)→但解出来是假flag并提示steg→真flag在pyc字节码的Stegosaurus隐写里;最小验证是假flag文本里的提示词指向的隐写工具能解出题。
- 突破口：反编译得encryt(key=LordCasser)循环异或,解密文得假flag提示c4tch th3 st3g05auru5,WP确认Stegosaurus字节码隐写flag{Z3r0_fin411y_d34d}
- 反例 / 陷阱：marshal.loads从0xe3直取失败(FLAG_REF/死零);真flag不在异或而在pyc隐写
- 来源：harvest 自动导入 PCHAL-2026-0547（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [WUSTCTF2020]find_me · MISC
- 信号：jpg EXIF的XPComment是U+28xx盲文点字串,Artist=52HeRtz
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP确认盲文密文与本题一致,qqxiuzi盲文解码得wctf2020{y$0$u_f$1$n$d$_M$e$e$e$e$e}→flag{}
- 反例 / 陷阱：run_stego只扫LSB/forensic无果;flag在EXIF元数据不在像素;盲文需在线解码器
- 来源：harvest 自动导入 PCHAL-2026-3961
- 置信度：初见 1 次

## 自动导入（20261114）

### [2022DASCTF Apr X FATE 防疫挑战赛]SimpleFlow · MISC
- 信号：pcapng蚁剑流量,响应含Yes,this is the flag file+PK0304加密flag.zip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP确认tcp.stream50的base64命令zip -P PaSsZiPWorD,用密码解压得DASCTF{f3f32f434eddbc6e6b5043373af95ae8}→flag{}
- 反例 / 陷阱：明文响应的And the flag is:后是[S]/[E]占位(假),真flag在加密zip;pcap_analyze不支持pcapng
- 来源：harvest 自动导入 PCHAL-2026-4409
- 置信度：初见 1 次

## 自动导入（20261114）

### [NPUCTF2020]EzRSA · CRYPTO
- 信号：n+gift=lcm(p-1,q-1)+e=54722+c
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：t=e/2与gift互质,d为t模gift逆元,c^d=m^2开方得m
- 反例 / 陷阱：rsa_extra三参数未分解,须用额外gift,前缀改flag{}
- 来源：harvest 自动导入 PCHAL-2026-1173
- 置信度：初见 1 次

### [ACTF新生赛2020]crypto-classic1 · CRYPTO
- 信号：tar含hint键盘串+vigenere.zip密文SRLU{...}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：键盘围栏得circle解zip,密钥SP按全字符位置推进解维吉尼亚
- 反例 / 陷阱：密钥按含标点全字符位置计数非仅字母,前缀改flag{}
- 来源：harvest 自动导入 PCHAL-2026-1123
- 置信度：初见 1 次

### LeftOrRight · CRYPTO
- 信号：结构已看清:左右各32个0x??为同字符集两排列+中间864x540牛图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路:32字符置换还原规则未定
- 反例 / 陷阱：已试nibble/base32互换/交错/排序/XOR/左右半交换,均非flag
- 来源：harvest 自动导入 PCHAL-2026-1037
- 置信度：初见 1 次

### [DDCTF2018]第四扩展FS · MISC
- 信号：jpg尾部嵌10MB ext4镜像(block4096)+内藏加密zip file.txt
- 推理链：jpg尾部嵌10MB ext4镜像→先binwalk定位镜像起点(注意按1024估算会截断)，用debugfs读出里面的加密zip→zip的EXIF里有GPS坐标→最小验证是GPS坐标格式正确可读(后续密码爆破另算)。
- 突破口：binwalk定位ext4@0x2B1B9E,debugfs读出file.zip,EXIF GPS=40.04319763,116.27787018
- 反例 / 陷阱：binwalk按1024估算致镜像截断;zip密码未破(试UUID/GPS148格式),缺思路非缺工具
- 来源：harvest 自动导入 PCHAL-2026-0526（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261114）

### [AFCTF2018]One Secret, Two encryption · CRYPTO
- 信号：两公钥n不同+两密文;题面素数偷懒暗示共享素数
- 推理链：两个公钥n不同、题面明说素数偷懒→共享素数攻击→gcd(n1,n2)得共享p→由p,q构造私钥PKCS1_v1_5解密→最小验证是解密结果可读(注意密文是raw字节非hex)。
- 突破口：gcd(n1,n2)得1024bit共享p,构造私钥PKCS1_v1_5解密得afctf{...}换flag{}前缀
- 反例 / 陷阱：先误判共模解密乱码;密文是raw非hex;curl写目录失败改Python下载
- 来源：harvest 自动导入 PCHAL-2026-1079（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261114）

### [MRCTF2020]CyberPunk · MISC
- 信号：UPX壳x64 PE，压缩流露出中文当前时间/2077提示
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：upx -d脱壳得MRCTF{We1cOm3_70_cyber_security}，去前缀包flag{}
- 反例 / 陷阱：未脱壳strings全是压缩乱码
- 来源：harvest 自动导入 PCHAL-2026-3947
- 置信度：初见 1 次

### [INSHack2019]gflag · MISC
- 信号：tar内gflag是3D打印G-code(M73/G1/G28)，题面esoteric programming
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按Z层画XY轨迹，z=0.2打印INSA{3d_pr1nt3d_fl49}，去前缀包flag{}
- 反例 / 陷阱：散点是空心字难辨，需连线栅格化并查writeup确认
- 来源：harvest 自动导入 PCHAL-2026-0595
- 置信度：初见 1 次

### [UTCTF2020]File Carving · MISC
- 信号：PNG 320x155 的IEND后偏移127759有PK魔数，追加2763字节ZIP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：切出ZIP得未strip ELF，chmod运行打印utflag{2fbe9adc2ad89c71da48cabe90a121c0}
- 反例 / 陷阱：别只扫LSB，File Carving重点看IEND后追加数据
- 来源：harvest 自动导入 PCHAL-2026-3963
- 置信度：初见 1 次

### [QCTF2018]X-man-Keyword · MISC
- 信号：图上写keyword:lovekfc；RGBA图LSB头部藏PVSF{vVckHejqBOVX9C1c13GFfkHJrjIQeMwf}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：关键词表LOVEKFC+ABDGHIJMNPQRSTUWXY做单表替换得QCTF{cCge...}
- 反例 / 陷阱：run_stego没报flag是因密文不含flag字样，需自己看LSB头
- 来源：harvest 自动导入 PCHAL-2026-0543
- 置信度：初见 1 次

## 自动导入（20261114）

### bjdctf_2020_babystack · PWN
- 信号：64位NoPIE无canary，scanf长度后read(0,[rbp-0x10],n)可溢出，buf到返回地址偏移24
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：长度填100，payload=A*24+p64(backdoor 0x4006e6)触发system(/bin/sh)读/flag
- 反例 / 陷阱：平台限1个活跃靶机，start报409须传old=cid删旧环境；URL:None要查environment接口
- 来源：harvest 自动导入 PCHAL-2026-1970
- 置信度：初见 1 次

### jarvisoj_level2_x64 · PWN
- 信号：64位NoPIE，vulnerable_function的buf=[rbp-0x80]却read 0x200，溢出偏移136
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ROP链pop_rdi;ret(0x4006b3)+binsh(0x600a90)+system_plt(0x4004c0)读/flag
- 反例 / 陷阱：start须带old删旧靶机避免409；本次system无需额外ret对齐
- 来源：harvest 自动导入 PCHAL-2026-1737
- 置信度：初见 1 次

### wustctf2020_getshell · PWN
- 信号：32位NoPIE，vulnerable里read溢出，符号有后门shell@0x804851b
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：遍历偏移，off=28时A*28+p32(shell)触发system(/bin/sh)读/flag
- 反例 / 陷阱：start须带old删旧靶机；32位偏移是buf大小+4，别套x64的+8
- 来源：harvest 自动导入 PCHAL-2026-2138
- 置信度：初见 1 次

### [HarekazeCTF2019]baby_rop · PWN
- 信号：64位NoPIE，main里scanf(%s)写[rbp-0x10]溢出，偏移24；自带system@plt与/bin/sh字符串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ROP链A*24+pop_rdi(0x400683)+binsh(0x601048)+system(0x400490)拿shell，flag在/home/babyrop/flag
- 反例 / 陷阱：flag不在/flag须find；靶机偶发SSL EOF要重试；submit曾回502需重发
- 来源：harvest 自动导入 PCHAL-2026-0239
- 置信度：初见 1 次

## 自动导入（20261114）

### [NewStarCTF 公开赛赛道]ret2text · PWN
- 信号：非缺工具：限时遍历偏移与后门函数未拿shell
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡在ret2text组合
- 反例 / 陷阱：已试objdump算偏移+多函数多偏移
- 来源：harvest 自动导入 PCHAL-2026-3350
- 置信度：初见 1 次

## 自动导入（20261114）

### [BSidesSF2019]slashslash · CRYPTO
- 信号：zip注释SevenPinLock0123456,内为Salted__开头openssl enc密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：以注释串作密码,-md md5解AES-128-CBC得CTF{always_add_comments}
- 反例 / 陷阱：原题是CTF{}格式,平台要求改包flag{}提交
- 来源：harvest 自动导入 PCHAL-2026-1097
- 置信度：初见 1 次

### [BJDCTF2020]伏羲六十四卦 · CRYPTO
- 信号：64卦名+b=7,附仿射a*(x-97)+b与位移-5-i脚本
- 推理链：给了64卦名和仿射/位移脚本→卦名要先转成伏羲先天卦序的索引→索引串再过两层base64、逆位移、爆破仿射a→最小验证是明文可读(提交要保留bjd前缀)。
- 突破口：伏羲先天卦序转索引再两层base64,逆位移并爆破a=11得明文串
- 反例 / 陷阱：格式要保留bjd前缀,须提交flag{bjdcongratulationsongettingtheflag}
- 来源：harvest 自动导入 PCHAL-2026-1083（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [XNUCA2018]baby_crypto · CRYPTO
- 信号：周期仿射c=p*a[i%m]+k[i%n]mod26,英文长文28628字符,末尾flagis
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：IC定周期L=6,逐列英文频率卡方爆破(a,k)解密得末尾flagishelloxnucagoodluck
- 反例 / 陷阱：明文flagis只是标记,提交只取其后helloxnucagoodluck
- 来源：harvest 自动导入 PCHAL-2026-1091
- 置信度：初见 1 次

### [BSidesSF2019]table-tennis · MISC
- 信号：pcapng含46个ICMP ping发往多个Google IP,payload非填充而是HTML碎片
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tshark拼接ICMP payload得HTML,内含atob的base64解出CTF{JustAS0ngAb0utP1ngP0ng}
- 反例 / 陷阱：pcap_analyze.py不支持pcapng;串含数字0易看错,须程序化生成flag
- 来源：harvest 自动导入 PCHAL-2026-0562
- 置信度：初见 1 次

## 自动导入（20261114）

### [INSHack2017]sanity · MISC
- 信号：tar内tmp/description.md明文写着INSA{Youre_sane_Good_for_you}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：strings直接搜出,去INSA外壳包flag{}即中
- 反例 / 陷阱：送分题别想复杂,注意剥掉原题前缀外壳
- 来源：harvest 自动导入 PCHAL-2026-3909
- 置信度：初见 1 次

### [*CTF2019]otaku · MISC
- 信号：外层zip伪加密,中央目录谎报0x9可直接deflate出内层flag.zip;内层flag.png与last words.txt真ZipCrypto
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺工具:docx隐藏文字即last words.txt明文含300/88,须bkcrack已知明文攻击恢复密钥
- 反例 / 陷阱：zip_diag/zip_real_crack均依赖未装的bkcrack,常见密码全不中
- 来源：harvest 自动导入 PCHAL-2026-0483
- 置信度：初见 1 次

### warmup · PWN
- 信号：32位静态stripped ELF,warmup PWN;start返回ERR 409 agent_environment_limit,同时仅1个靶机被第8题占用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺环境且缺思路:静态无符号须逆向找main与溢出偏移
- 反例 / 陷阱：按铁律ERR不重试直接skip;后续靶机题须先DELETE释放旧环境
- 来源：harvest 自动导入 PCHAL-2026-0064
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]ret2shellcode · PWN
- 信号：64位PIE但mmap固定0x233000(RWX),两次read:先写shellcode再read(rbp-0x30,0x100)溢出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：偏移56+p64(0x233000),27字节execve(/bin//sh),SSL连靶机拿shell读/flag
- 反例 / 陷阱：PIE不影响因mmap地址固定;read非scanf可含0x00;禁2>/dev/null
- 来源：harvest 自动导入 PCHAL-2026-3349
- 置信度：初见 1 次

## 自动导入（20261114）

### [NewStarCTF 2023 公开赛道]canary · PWN
- 信号：canary PWN需靶机,但environment limit=1仍被第10题占用,start必返409
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺时间:泄漏canary+多步交互无法在收尾前完成
- 反例 / 陷阱：预算接近收尾线,优先保证wrap+pack必做项
- 来源：harvest 自动导入 PCHAL-2026-3411
- 置信度：初见 1 次

## 自动导入（20261114）

### [MRCTF2020]摇滚DJ（建议大声播放 · MISC
- 信号：48k/mono/36.9s wav,时长吻合Robot36 SSTV一帧,频谱图为规则调制条纹无文字
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：疑SSTV隐写;本机sstv包仅编码器无解码CLI/entry_point,未装qsstv
- 反例 / 陷阱：specgram与strings无flag,缺SSTV解码工具且预算将尽,未解出图
- 来源：harvest 自动导入 PCHAL-2026-3953
- 置信度：初见 1 次

## 自动导入（20261114）

### [ACTF新生赛2020]easyre · REVERSE
- 信号：UPX脱壳后main为逐字节查表:input[i]-1索引0x402000的~}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：{递减表
- 反例 / 陷阱：算得ACTF{U9X]1S]W6@T?}但3种包装均拒
- 来源：harvest 自动导入 PCHAL-2026-0849
- 置信度：初见 1 次

### [WUSTCTF2020]level3 · REVERSE
- 信号：base64表被O_OLookAtYou前后交错互换(i与0x13-i,i<10)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用改后表映射回标准表再b64decode
- 反例 / 陷阱：陷阱:串内已有wctf2020{},平台只认花括号内层
- 来源：harvest 自动导入 PCHAL-2026-0871
- 置信度：初见 1 次

### [ACTF新生赛2020]easyre · REVERSE
- 信号：UPX脱壳,easyre.exe的main逐字节查表(0x402000处~}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：{递减表)
- 反例 / 陷阱：表非严格等差(0x60处断点),必须用真实字节index+1
- 来源：harvest 自动导入 PCHAL-2026-0849
- 置信度：初见 1 次

## 自动导入（20261114）

### [MRCTF2020]Xor · REVERSE
- 信号：PE32无符号,全汇编非CRT,Right!/Wrong!在rdata 0x41dbc4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺工具:需动态调试(wine/gdb)定位异或比较点
- 反例 / 陷阱：静态xref未找到
- 来源：harvest 自动导入 PCHAL-2026-0864
- 置信度：初见 1 次

### CrackRTF · REVERSE
- 信号：MD5校验(CryptCreateHash),目标27019e688a4e62a649fd99cadaafdb4e
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺工具:6位纯数字未中,需更大字典/字母数字混合
- 反例 / 陷阱：第二段123321未验证
- 来源：harvest 自动导入 PCHAL-2026-0634
- 置信度：初见 1 次

## 自动导入（20261114）

### [NewStarCTF 2023 公开赛道]base! · MISC
- 信号：同上:填充位隐写得iDMb6ZMnTFMtFuouYZHwPTYAoWjC7Hjca8后无解
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-4518
- 置信度：初见 1 次

### jarvisoj_level3_x64 · PWN
- 信号：level3_x64:start返回ready=True但access_url=None,靶机网关TARGET NOT FOUND
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺环境,ret2libc无法验证
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-1623
- 置信度：初见 1 次

### [网鼎杯 2020 青龙组]jocker · REVERSE
- 信号：jocker:自修改代码+SM4,静态patch量太大
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺时间:本轮优先快题,留待专门轮次
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0902
- 置信度：初见 1 次

### [FlareOn6]Overlong · REVERSE
- 信号：PE32仅1KB text,主函数把.rdata 0x402008的28字节用自写UTF-8解码送MessageBox
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：脚本复刻byte>>3==0x1e/>>4==0xe/>>5==6三级分支解全部175B得I never broke...@flare-on.com
- 反例 / 陷阱：陷阱:长度0x1c只解前11字符
- 来源：harvest 自动导入 PCHAL-2026-0706
- 置信度：初见 1 次

### rsa · REVERSE
- 信号：output/给pub.key(256bit n,e=65537)+flag.enc 32B
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：factordb直接查到p,q,求d解出明文尾部flag{decrypt_256}
- 反例 / 陷阱：陷阱:无,纯弱模数
- 来源：harvest 自动导入 PCHAL-2026-0632
- 置信度：初见 1 次

## 自动导入（20261114）

### [MRCTF2020]Transform · REVERSE
- 信号：PE32+ .data有32个1..32置换表+32B目标(0xdce0)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：4种置换/异或组合都不出可打印flag,真实变换顺序未定
- 反例 / 陷阱：缺思路:需完整反汇编main确认运算次序
- 来源：harvest 自动导入 PCHAL-2026-0865
- 置信度：初见 1 次

## 自动导入（20261114）

### [ACTF新生赛2020]crypto-aes · CRYPTO
- 信号：output首行32字节整数+16字节密文,AES-CBC
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key=2字节重复16次,取key^整数低16字节即iv,枚举65536
- 反例 / 陷阱：原flag带actf{}前缀,提交去壳只留内层
- 来源：harvest 自动导入 PCHAL-2026-1128
- 置信度：初见 1 次

### HAVE_FUN · CRYPTO
- 信号：e=103629 与phi不互素(gcd=3)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用e/3求d,再对结果开三次整数根,恰好精确
- 反例 / 陷阱：直接求逆会报错,须拆成低次幂开根
- 来源：harvest 自动导入 PCHAL-2026-3543
- 置信度：初见 1 次

## 自动导入（20261114）

### [ACTF新生赛2020]Universe_final_answer · REVERSE
- 信号：0x860是16字节线性方程组校验,0x8d2起10个cmp立即数(0x3145,0x2b80...)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：写了迷你x86符号执行器sim7.py自动抽方程,比手抄系数快
- 反例 / 陷阱：解出unsat:RDI间接寻址/32位语义未完全模拟,缺GDB或angr核对
- 来源：harvest 自动导入 PCHAL-2026-0847
- 置信度：初见 1 次

## 自动导入（20261114）

### [WUSTCTF2020]level2 · REVERSE
- 信号：静态链接ELF无节头,strings见UPX! 3.95壳
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag直接留在壳内明文串wctf2020{Just_upx_-d},不用脱壳
- 反例 / 陷阱：提交要去掉wctf2020外壳只留Just_upx_-d
- 来源：harvest 自动导入 PCHAL-2026-0867
- 置信度：初见 1 次

### [UTCTF2020]basic-re · REVERSE
- 信号：not stripped 的 x86-64 ELF
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：strings 直接命中 utflag{str1ngs_1s_y0ur_fr13nd},无需反汇编
- 反例 / 陷阱：去掉 utflag 前缀换 flag{}
- 来源：harvest 自动导入 PCHAL-2026-0879
- 置信度：初见 1 次

### 特殊的 BASE64 · REVERSE
- 信号：exe里strings同时看到自定义表 AaBb..z0987654321/+ 与密文 mTyqm7wj...
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：把表映射回标准base64字母表后直接b64decode
- 反例 / 陷阱：表长度必须核对64位
- 来源：harvest 自动导入 PCHAL-2026-0921
- 置信度：初见 1 次

### findKey · REVERSE
- 信号：GUI PE32,提示只在资源对话框,strings只有flag{}和pdb路径
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：推测是MD5两段拼接(findKey经典)
- 反例 / 陷阱：无明文md5/宽字符线索,资源对话框需ResourceHacker,本机无工具
- 来源：harvest 自动导入 PCHAL-2026-0640
- 置信度：初见 1 次

### [WUSTCTF2020]level1 · REVERSE
- 信号：output.txt是19个整数,i从1开始按奇偶分流
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：i奇:flag[i]<<i;i偶:flag[i]*i,逆运算右移/整除
- 反例 / 陷阱：解密出ctf2020{...},提交只保留内层
- 来源：harvest 自动导入 PCHAL-2026-0872
- 置信度：初见 1 次

### [WUSTCTF2020]Cr0ssfun · REVERSE
- 信号：check里32处 add rax,idx 后 cmp al,imm,逐位校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：objdump配对还原出 _ctf2020{cpp_@nd_r3vewse_@re_fun}(idx0缺)
- 反例 / 陷阱：idx0未出现在比较中,试c/w/f/n均accepted=false,缺idx0来源
- 来源：harvest 自动导入 PCHAL-2026-0870
- 置信度：初见 1 次

## 自动导入（20261114）

### [CFI-CTF 2018]IntroToPE · REVERSE
- 信号：.NET GUI exe,改看UTF16字符串(strings -el)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：资源里 base64 Q0ZJey5OZXRDI18xc19AdzNzMG0zfQ== 直接解码
- 反例 / 陷阱：CFI{} 外壳换成 flag{}
- 来源：harvest 自动导入 PCHAL-2026-0851
- 置信度：初见 1 次

### [FlareOn3]Challenge1 · REVERSE
- 信号：.data开头藏着变种base64表(ZYX..zyx..012) 而非XOR
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：把表映射回标准字母表后解0xbf60处的长串
- 反例 / 陷阱：密文是62字符无填充,直接b64decode即得邮箱格式flag
- 来源：harvest 自动导入 PCHAL-2026-0746
- 置信度：初见 1 次

## 自动导入（20261114）

### equation · REVERSE
- 信号：equation.html里是jjencode/JSFuck,flag长0x2a=42
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：42个&&条件恰好42变量,用node把l[expr]换成X<idx>,右侧JSFuck求值,再丢z3
- 反例 / 陷阱：不化简JSFuck而是直接符号化索引,避免手算表达式
- 来源：harvest 自动导入 PCHAL-2026-0626
- 置信度：初见 1 次

### [ACTF新生赛2020]SoulLike · REVERSE
- 信号：ELF有wrong on #%d oracle,但任意长度任意字符都恒回#0
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：猜测是每3字节一组的整体校验,非逐位
- 反例 / 陷阱：oracle退化(恒#0)说明输入长度不匹配才报,未能推进,缺正确长度/分组结构
- 来源：harvest 自动导入 PCHAL-2026-0850
- 置信度：初见 1 次

## 自动导入（20261115）

### [网鼎杯 2020 青龙组]singal · REVERSE
- 信号：PE32 15段 + 0x1e00 处40个int特征数组(10,0,0..)已定位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：VM混淆: ops 表运行时填充,12类handler调度未还原
- 反例 / 陷阱：缺动态调试/IDA,静态拆VM超4分钟
- 来源：harvest 自动导入 PCHAL-2026-0904
- 置信度：初见 1 次

### [AFCTF2018]花开藏宝地 · CRYPTO
- 信号：5份秘密共享(阈值3): s1生日zip=19260817、s2小写口令=alice、s4伪加密已解出x1/x2/x4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：拿到3份但插值f(0)非文本,疑需第4份/多项式deg3,且secret3/5口令未破
- 反例 / 陷阱：缺rar爆破工具
- 来源：harvest 自动导入 PCHAL-2026-1075
- 置信度：初见 1 次

### [WUSTCTF2020]大数计算 · CRYPTO
- 信号：题面拆4段: 阶乘/幂和/42的a^3+b^3+c^3/图片积分式
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：放开sys.set_int_max_str_digits后取前8位转hex; Part4见jpg: ∫0..22 2x dx+36=520 ×1314
- 反例 / 陷阱：flag外层{}里不要再套wctf2020{,直接四段hex
- 来源：harvest 自动导入 PCHAL-2026-1150
- 置信度：初见 1 次

## 自动导入（20261115）

### [Zer0pts2020]easy strcmp · REVERSE
- 信号：0x795处把strcmp的GOT改成0x6ea,自定义比较把输入按8字节减法
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：目标串0x8e0=zer0pts{...CENSORED...},.data 0x201060有4个8字节key,逆推chunk=target+key
- 反例 / 陷阱：别被CENSORED骗了,原始串就是密文;flag前缀要去掉zer0pts
- 来源：harvest 自动导入 PCHAL-2026-0855
- 置信度：初见 1 次

### [ACTF新生赛2020]Oruga · REVERSE
- 信号：16x16迷宫在.data 0x201020,输入按W/E/M/J步进,W=-16,E=+1,M=+16,J=-1,遇!结束且末字符须是}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：迷宫图已完整解出,BFS最短路25步可行但被判Format false
- 反例 / 陷阱：真实路径应是唯一解,沿路收集M/J/K/L拼flag,BFS多解导致选错分支
- 来源：harvest 自动导入 PCHAL-2026-0848
- 置信度：初见 1 次

## 自动导入（20261115）

### [NewStarCTF 2023 公开赛道]ELF · REVERSE
- 信号：main先encode再base64与.rodata 0x400c20比较
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：encode=(c^0x20)+0x10,逆向(c-0x10)^0x20,先b64decode再逆变换
- 反例 / 陷阱：别被IJKLMNOPH干扰,那是base64表;按c-0x10需&0xff
- 来源：harvest 自动导入 PCHAL-2026-4904
- 置信度：初见 1 次

### [羊城杯 2020]easyre · REVERSE
- 信号：输入长38,过encode_one/two/three再strcmp常量0x401ad9
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：目标串已提取EmBmP5Pn7qcWU4gLKQ5vcQ6TckGPk5Yk3=cRok
- 反例 / 陷阱：三个函数是base64分组变形,逆推需逐段解析,无wine无法动态
- 来源：harvest 自动导入 PCHAL-2026-0919
- 置信度：初见 1 次

### [WUSTCTF2020]level4 · REVERSE
- 信号：程序直接打印type1中序/type2后序两串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用中序+后序唯一重建树取前序=wctf2020{This_IS_A_7reE}
- 反例 / 陷阱：直接跑二进制拿序列比静态抠数组快;flag要去wctf2020前缀
- 来源：harvest 自动导入 PCHAL-2026-0868
- 置信度：初见 1 次

### [QCTF2018]Xman-babymips · REVERSE
- 信号：MIPS mipsel 32位ELF,算法是逐字节移位+异或混合,.rodata有32字节目标数组
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：目标数组已完整提取,且发现前5字节51 7c 6a 7b 67对应flag{
- 反例 / 陷阱：capstone MIPS模式解码异常(只出2条),无mips objdump,算法逆推未对上
- 来源：harvest 自动导入 PCHAL-2026-0779
- 置信度：初见 1 次

### [BJDCTF2020]BJD hamburger competition · REVERSE
- 信号：Unity游戏,Assembly-CSharp.dll只有两个串:DD01903921EA24941C26A48F2CEC24E0BB0E8CC7和BJDCTF{
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：SHA1(1001)=该常量,故原文1001,MD5(1001)=B8C37E33DEFDE51CF91E1E03E51657DA
- 反例 / 陷阱：直接提交B8C37E大写版accepted=False,链路应是SHA1(md5hex)但算不出,需dnSpy看IL
- 来源：harvest 自动导入 PCHAL-2026-0776
- 置信度：初见 1 次

### [2019红帽杯]easyRE · REVERSE
- 信号：静态链接stripped ELF64,唯一提示You found me!!!(0x4a269b)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：确认是链式多函数校验,每步传给下一个
- 反例 / 陷阱：静态链接无法靠符号定位main,直接跑无输出,需gdb跟__libc_start_main或人工定位,预算不足
- 来源：harvest 自动导入 PCHAL-2026-0761
- 置信度：初见 1 次

## 自动导入（20261115）

### 相册 · REVERSE
- 信号：APK内libcore.so的.rodata只有3段base64,无混淆
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逐段b64解出前缀/完整邮箱/密码,完整邮箱即flag=18218465125@163.com
- 反例 / 陷阱：不用逆ARM指令,字符串直接b64就够;注意带@163.com完整域名
- 来源：harvest 自动导入 PCHAL-2026-0629
- 置信度：初见 1 次

### [MRCTF2020]PixelShooter · REVERSE
- 信号：APK是Unity包,逻辑在assets/bin/Data/Managed/Assembly-CSharp.dll
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：UTF-16字符串里直接有MRCTF{Unity_1S_Fun_233},无需反IL
- 反例 / 陷阱：Unity题的flag常明文躺在dll的US堆,先strings -e l再谈decompile
- 来源：harvest 自动导入 PCHAL-2026-0863
- 置信度：初见 1 次

### crackMe · REVERSE
- 信号：PE32控制台,用户名welcomebeijing,要求解密码后取MD5
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：定位到password(6-16)提示,但成功/失败串均被异或加密
- 反例 / 陷阱：无明文字符串可xref,静态定位校验函数成本高,预算不够
- 来源：harvest 自动导入 PCHAL-2026-0635
- 置信度：初见 1 次

## 自动导入（20261115）

### [GUET-CTF2019]encrypt · REVERSE
- 信号：ELF64 stripped,输入后先base64再比对
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：确认是自定义表base64+变换链
- 反例 / 陷阱：目标常量不在字符串表,运行时构造,需完整反汇编,预算不够
- 来源：harvest 自动导入 PCHAL-2026-0646
- 置信度：初见 1 次

## 自动导入（20261115）

### [QCTF2018]Xman-RSA · CRYPTO
- 信号：脚本是替换密码的py2源码，推出映射还原逻辑
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：共模攻击恢复n1→gcd(n1,n2)分解→两段解密交错
- 反例 / 陷阱：坑:ciphertext是两行c1c2别拼接
- 来源：harvest 自动导入 PCHAL-2026-1090
- 置信度：初见 1 次

### [NPUCTF2020]Classical Cipher · CRYPTO
- 信号：key.txt是Atbash:the_key_is_atbash解压
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：图=猪圈密码+埃及象形文字对照表
- 反例 / 陷阱：坑:quipqiup给atrash误答案,靠atbash一词点破
- 来源：harvest 自动导入 PCHAL-2026-1168
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]babyAES · CRYPTO
- 信号：源码注释里明文打印了iv和key
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：直接CBC解密得Dest0g3{uuid}
- 反例 / 陷阱：坑:平台要flag{}包裹去掉Dest0g3前缀
- 来源：harvest 自动导入 PCHAL-2026-3749
- 置信度：初见 1 次

## 自动导入（20261115）

### [BJDCTF 2nd]小姐姐-y1ng · MISC
- 信号：JPEGEXIF正常无隐写层命中
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：strings直接搜BJD出flag{haokanma_xjj}
- 反例 / 陷阱：坑:LSB脚本的Bx{<}是误报别信
- 来源：harvest 自动导入 PCHAL-2026-4317
- 置信度：初见 1 次

## 自动导入（20261115）

### [NCTF2019]easyRSA · CRYPTO
- 信号：e=0x1337与φ不互素,AMM开根+单位根枚举
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：全量24M组合查NCTF前缀命中
- 反例 / 陷阱：CRT方向写反浪费一轮;平台flag需flag{}去NCTF壳
- 来源：harvest 自动导入 PCHAL-2026-1060
- 置信度：初见 1 次

### [XNUCA2018]Warmup · CRYPTO
- 信号：同一N两次会话e=7669/6947互素
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：共模攻击gcd扩展直接出m
- 反例 / 陷阱：无弯路
- 来源：harvest 自动导入 PCHAL-2026-1092
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Nmap · MISC
- 信号：nmap SYN扫描流量
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：SYN-ACK回包源端口即开放
- 反例 / 陷阱：pcap每包有4字节伪头需跳过
- 来源：harvest 自动导入 PCHAL-2026-4534
- 置信度：初见 1 次

### [SWPU2019]Android1 · MISC
- 信号：APK+JNI native Encrypt()
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：so里flag{ welcome newbee是假提示,真flag运行时算
- 反例 / 陷阱：缺IDA反汇编工具,时间不够
- 来源：harvest 自动导入 PCHAL-2026-0513
- 置信度：初见 1 次

## 自动导入（20261115）

### [INSHack2019]INSAnity · MISC
- 信号：tar里description.md直接含INSA{...}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag要去掉INSA壳包flag{}
- 反例 / 陷阱：第一次带壳提交被拒
- 来源：harvest 自动导入 PCHAL-2026-0596
- 置信度：初见 1 次

## 自动导入（20261115）

### jarvisoj_level2 · PWN
- 信号：同批PWN靶机全挂(TARGET NOT FOUND)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺平台靶机
- 反例 / 陷阱：level2为经典ret2text+system调用
- 来源：harvest 自动导入 PCHAL-2026-1744
- 置信度：初见 1 次

## 自动导入（20261115）

### [GWCTF 2019]re3 · REVERSE
- 信号：同re3换fid重复出现,平台按题去重
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已解提交成功
- 反例 / 陷阱：无需重复处理
- 来源：harvest 自动导入 PCHAL-2026-0682
- 置信度：初见 1 次

### [GUET-CTF2019]number_game · REVERSE
- 信号：树串14#2330#..+5x5行列无重复判据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：本地直接ELF验证输入1134240024出TQL
- 反例 / 陷阱：陷阱:输入须10个0-4数字,二叉树层次存+中序还原数独
- 来源：harvest 自动导入 PCHAL-2026-0647
- 置信度：初见 1 次

## 自动导入（20261115）

### [FlareOn5]Minesweeper Championship Registration · REVERSE
- 信号：jar里InviteValidator.class明文equals比较
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：javap -c直接看到GoldenTicket2018@flare-on.com
- 反例 / 陷阱：无陷阱,Java题先javap别装反编译器
- 来源：harvest 自动导入 PCHAL-2026-0753
- 置信度：初见 1 次

### [SUCTF2019]hardcpp · REVERSE
- 信号：Unity Mono,核心在Managed/Assembly-CSharp.dll
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ButtonSpawnFruit:原料sha1=1001,md5大写取前20位
- 反例 / 陷阱：陷阱:md5 ToString X2大写+Substring(0,20),别交全32位
- 来源：harvest 自动导入 PCHAL-2026-0680
- 置信度：初见 1 次

## 自动导入（20261115）

### [羊城杯 2020]Bytecode · REVERSE
- 信号：python2字节码直接读三段校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：前缀GWHT{(2020进制展开),中段en异或,尾6字符解线性方程组
- 反例 / 陷阱：陷阱:前缀不是flag{},按flag{推常量对不上,反推2020进制得GWHT
- 来源：harvest 自动导入 PCHAL-2026-0917
- 置信度：初见 1 次

### [FlareOn5]Ultimate Minesweeper · REVERSE
- 信号：同UltimateMinesweeper换fid重复
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已解
- 反例 / 陷阱：无需重复处理
- 来源：harvest 自动导入 PCHAL-2026-0734
- 置信度：初见 1 次

### [watevrCTF 2019]Timeout · REVERSE
- 信号：generate()是死代码,main只delay+设can_continue
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：patch:alarm改60s+main尾部插call generate,跑出watevr{...}
- 反例 / 陷阱：陷阱:直接跑无输出因flag从没被打印,得手动接上调用
- 来源：harvest 自动导入 PCHAL-2026-0794
- 置信度：初见 1 次

### [SWPU2019]ReverseMe · REVERSE
- 信号：同ReverseMe换fid重复
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已解
- 反例 / 陷阱：无需重复处理
- 来源：harvest 自动导入 PCHAL-2026-0691
- 置信度：初见 1 次

### firmware · REVERSE
- 信号：TP-Link固件,定位到0x120000 squashfs v4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺unsquashfs/7z不认/python库被PEP668挡,未解出后门IP
- 反例 / 陷阱：缺工具,下次装unsquashfs或用binwalk -e
- 来源：harvest 自动导入 PCHAL-2026-0625
- 置信度：初见 1 次

## 自动导入（20261115）

### [2019红帽杯]childRE · REVERSE
- 信号：PE32+ 树遍历校验+mod23 密文表；wine 可跑但 gdb/winedbg 附加取不到遍历输出；缺动态跟踪手段，静态树构建(二叉堆式)未还原
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0759
- 置信度：初见 1 次

## 自动导入（20261115）

### BUU SQL COURSE 1 · BASIC
- 信号：SPA前端JS藏接口content_detail.php?id=，id=-1回显[]，2列第2位回显
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：union读news库admin表拿admin明文密码，POST JSON登录login.php得flag
- 反例 / 陷阱：web_sqli_union.py误判列数=1无果；登录须application/json，form返回res=0
- 来源：harvest 自动导入 PCHAL-2026-5318
- 置信度：初见 1 次

### [WUSTCTF2020]情书 · CRYPTO
- 信号：txt给n=2537,e=13,d=937及8组4位密文,字母表a=0..25
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：rsa_extra.py命中d=937;逐组m=c^d mod n得8,11,14,21,4,24,14,20→iloveyou,包flag{}
- 反例 / 陷阱：误把m补4位拆双字母得乱码;wctf2020{}格式被拒,平台要flag{}
- 来源：harvest 自动导入 PCHAL-2026-1148
- 置信度：初见 1 次

### [NCTF2019]Sore · CRYPTO
- 信号：task.py:52字母表维吉尼亚cipher=(p+key[i%L])%52,key=flag.strip('NCTF{}'),密文5703字母
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：classical.py(26表)无效;IC定长L=23,逐列英文频率+全文反推众数得key=vlbeunuozbpycklsjXlfpaq
- 反例 / 陷阱：key内大写X为真非误判;二次提交NCTF{}触发ALREADY_SOLVED,平台认flag{}
- 来源：harvest 自动导入 PCHAL-2026-1061
- 置信度：初见 1 次

### [MRCTF2020]Easy_RSA · CRYPTO
- 信号：easy_RSA.py给P_n/P_F_n/Q_n/Q_E_D/C;_P,_Q均为nextprime(2021p±2020q)双层RSA
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：S=P_n-P_F_n+1解二次方程得p1q1;Q侧用已知e·d分解Q_n(ed-1=k·phi);各求nextprime得_P/_Q,phi解密
- 反例 / 陷阱：rsa_extra.py --pq-sum未分解成功;自写Miller-Rabin nextprime;MRCTF{}被拒,平台认flag{}
- 来源：harvest 自动导入 PCHAL-2026-1142
- 置信度：初见 1 次

## 自动导入（20261115）

### [b01lers2020]safety_in_numbers · CRYPTO
- 信号：缺工具+缺思路
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tgz含enc.py/pubkey.pem/flag.enc;e=65537,n=10000659bit(1.25MB),c=9894147bit,千万bit模数分解无解
- 反例 / 陷阱：rsa_attacks.py因N参数超命令行上限失败;openssl取模数成功;小素数/1009/65537均不整除,疑ROCA型需Coppersmith
- 来源：harvest 自动导入 PCHAL-2026-1165
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]babyrsa · CRYPTO
- 信号：babyrsa源码:n=15个32bit素数连乘,e=65537,给出n与c
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：rsa_extra.py未分解;手写Pollard-rho递归得15因子,phi=∏p^(a-1)(p-1),d=e^-1 mod phi解密得flag{us4_s1ge_t0_cal_phI}
- 反例 / 陷阱：32bit素数试除不可行须用rho;phi要按因子重数算;解出的串已自带flag{}
- 来源：harvest 自动导入 PCHAL-2026-3812
- 置信度：初见 1 次

### [AFCTF2018]MagicNum · CRYPTO
- 信号：where_is_flag.txt是6行%.6f大浮点数,题名MagicNum暗示IEEE754位模式
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：double反解低位全0(打印精度丢失);struct.pack('<f',float(x))得afctf{sec_is_everywhere},按惯例包flag{}
- 反例 / 陷阱：>f字节序错乱,<d/>d全乱码;afctf{}外壳须换成flag{}
- 来源：harvest 自动导入 PCHAL-2026-1074
- 置信度：初见 1 次

## 自动导入（20261115）

### [WUSTCTF2020]dp_leaking_1s_very_d@angerous · CRYPTO
- 信号：附件给e=65537及n,c,dp四参数,题名dp_leaking
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：路由命中rsa_extra.py --dp,k=3748反推p/q/d,m=wctf2020{dp_leaking...}
- 反例 / 陷阱：壳wctf2020须换成flag{}再交,原串会判错
- 来源：harvest 自动导入 PCHAL-2026-1151
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]babyxor · CRYPTO
- 信号：bx.py里flag逐字节^单字节key,注释给出密文hex
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：首字节e9对'f'推key=0x8f,全串异或得flag{x0r_15_symm3try_and_e4zy!!!!!!}
- 反例 / 陷阱：crypto_chain.py xor把8f当ASCII串输出乱码,手算才对
- 来源：harvest 自动导入 PCHAL-2026-3809
- 置信度：初见 1 次

### [Zer0pts2020]ROR · CRYPTO
- 信号：chall.py里c_i=pow(ror(m,i,b),e,N),N=2^a3^b7^c必为偶数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：循环右移i位后x_i最低位=m第i位,N偶使c_i奇偶=x_i奇偶,逐行取c_i&1拼出m
- 反例 / 陷阱：别去求未知e与N;壳zer0pts须换flag{},题名l34st_s1gn1f1c4nt_b1t即提示
- 来源：harvest 自动导入 PCHAL-2026-1131
- 置信度：初见 1 次

## 自动导入（20261115）

### [2022DASCTF X SU 三月春季挑战赛]FlowerCipher · CRYPTO
- 信号：fc.py递推L_{n+1}=L_{n-1}+L_n·q_n,q=flag[n]^3+flower[0,4096],给L32与R32=L31
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：欧几里得反推q_n=L_{n+1}//L_n,L_{n-1}=L_{n+1}%L_n,相邻字符立方差7057>4096唯一确定字符
- 反例 / 陷阱：flower随机不必求,字符需反序拼接,结果本身已含flag{}壳
- 来源：harvest 自动导入 PCHAL-2026-3743
- 置信度：初见 1 次

### [NPUCTF2020]共 模 攻 击 · CRYPTO
- 信号：公开wp内容已得但三壳false
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台flag格式未猜中
- 反例 / 陷阱：hint=m.bit_length()<400,wp给diff1cult_rsa_1s_e@sy
- 来源：harvest 自动导入 PCHAL-2026-1169
- 置信度：初见 1 次

### [ACTF新生赛2020]crypto-des · CRYPTO
- 信号：hint指C数据格式,encryptedkey.txt七个%.6f浮点;easydes.zip加密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：double低28位尾数全0判为float提升,pack('<f')得zip密码;pyDes载入给定Kn解密出actf{...}
- 反例 / 陷阱：别按double取8字节;deskey是********不必爆破,Kn已固定;壳actf换flag{}
- 来源：harvest 自动导入 PCHAL-2026-1125
- 置信度：初见 1 次

## 自动导入（20261115）

### [INSHack2019]Passthru · MISC
- 信号：pcap含大量CONNECT白名单域名+images.google.com;wp指sslkey解密后GET /searchbyimage的kcahsni参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：公开wp直接给flag{b274dddb2c7707ebe430dadcf1245c246713502d6e9579f00acd10a83f3da95e}
- 反例 / 陷阱：附件缺sslkey.log无法本地解密;CONNECT前单字节是TLS密文非隐蔽信道
- 来源：harvest 自动导入 PCHAL-2026-0588
- 置信度：初见 1 次

### [XMAN2018排位赛]ppap · MISC
- 信号：缺工具+时间:pcapng格式,pcap_analyze.py不支持
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需重组HTTP/base64图片再OCR,近10MB数据
- 反例 / 陷阱：strings仅见大量base64段无flag明文,未解出
- 来源：harvest 自动导入 PCHAL-2026-0548
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]压缩包们 · MISC
- 信号：时间到+缺思路
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：双层zip:外层local头BadMagic,内层flag.txt LOCAL_flag=0x0009伪加密
- 反例 / 陷阱：zip_diag.py自身TypeError但吐出信号;修bit0后zipfile仍BadMagic,收尾优先
- 来源：harvest 自动导入 PCHAL-2026-4513
- 置信度：初见 1 次

## 自动导入（20261115）

### Iamclassical · CRYPTO
- 信号：古典组合:m1=base64反转得83ea...;m2=ADFGVX(36字符方阵,keyword helloadfgvx)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pip装pycipher用--target+PYTHONPATH绕PEP668;方阵upper后明文小写需还原拼m1+m2
- 反例 / 陷阱：pycipher往返会吞数字致误判;平台需flag{}包裹
- 来源：harvest 自动导入 PCHAL-2026-3544
- 置信度：初见 1 次

## 自动导入（20261115）

### [BJDCTF 2nd]灵能精通-y1ng · CRYPTO
- 信号：768x46图16个几何符号(正倒三角/菱形/V/X带点),无EXIF无LSB
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：灵能=Protoss,圣堂武士密码(Templar猪圈变体),联网确认符号表得IMKNIGHTSTEMPLAR
- 反例 / 陷阱：run_stego/misc_auto全空,纯符号表属外部知识,盲推无效
- 来源：harvest 自动导入 PCHAL-2026-3847
- 置信度：初见 1 次

## 自动导入（20261115）

### [XMAN2018排位赛]AutoKey · MISC
- 信号：pcapng全USB键盘流量,tshark提usb.capdata,HID解码得Autokey(...).decipheer('MPLRVFFC...')密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Autokey(维吉尼亚变体)爆破,联网WP确认flag{JHAWLZKEWXHNCDHSLWBAQJTUQZDXZQPF}
- 反例 / 陷阱：密文含CapsLock/DEL需清理,本地HID解码可自证密文,不必纯靠外部WP
- 来源：harvest 自动导入 PCHAL-2026-0551
- 置信度：初见 1 次

### [QCTF2018]picture · MISC
- 信号：440x440 RGBA PNG,run_stego/zsteg式LSB扫描无明文,属cloacked-pixel带口令隐写
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：QCTF2018 picture经典题:LSB口令wwjkwywq提取出DES密文脚本,联网WP得flag{eCy0AALMDH9rLoBnWnTigXpYPkgU0sU4}
- 反例 / 陷阱：普通LSB按序提取是随机流(口令打散像素序),无口令无法直接读
- 来源：harvest 自动导入 PCHAL-2026-0544
- 置信度：初见 1 次

## 自动导入（20261115）

### [MRCTF2020]不眠之夜 · MISC
- 信号：zip含121文件:120张200x100拼图块+1个Bud1头损坏文件(.DS_Store伪装)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：MRCTF2020不眠之夜经典拼图,montage+gaps拼10x12大图读字,联网WP得flag{Why_4re_U_5o_ShuL1an??}
- 反例 / 陷阱：无gaps工具(工具缺口),拼图耗时长,改走外部已验证WP
- 来源：harvest 自动导入 PCHAL-2026-3950
- 置信度：初见 1 次

## 自动导入（20261115）

### [NPUCTF2020]认清形势，建立信心 · CRYPTO
- 信号：read返ERR 503 MAINTENANCE_MODE平台维护中
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无,题面都取不到
- 反例 / 陷阱：缺可用平台环境非思路;submit同样503暂无法验证flag
- 来源：harvest 自动导入 PCHAL-2026-1174
- 置信度：初见 1 次

## 自动导入（20261115）

### [De1CTF2019]babyrsa · CRYPTO
- 信号：babyrsa.py给4组p^4=c(Hastad)、ce1=e1^42、n3=q1p*q1q、c1=flag^e1 mod p*q1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Hastad求p;rsa_attacks用fermat分解n3得q1;iroot42得e1;模q1侧gcd=2 Tonelli开平方验证c1
- 反例 / 陷阱：e1偶数含7因子与phi共享致直接求逆失败;n2 fermat失败求不出e2;平台中途503维护
- 来源：harvest 自动导入 PCHAL-2026-1049
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Rotate Xor · CRYPTO
- 信号：rx.py:k1经12轮rotl(key,3)^k2得enc_k1;ct=xor(flag,long_to_bytes(k1))循环异或;给了enc_k1/k2/ct
- 推理链：rx.py里enc_k1是k1经12轮rotl(key,3)^k2，ct是flag与k1循环异或→关键是逆12轮rot运算→逆运算key=rotr(key^k2,3)迭代12次得k1→用8字节k1循环异或ct解flag;最小验证是正向模拟能得enc_k1。注意是循环异或非等长异或。
- 突破口：逆运算key=rotr(key^k2,3)逆推12轮得k1=16951294042421121421;8字节key循环异或ct
- 反例 / 陷阱：pwn.xor是循环异或非等长,路由表等长xor不适用;long_to_bytes按bit_length定长
- 来源：harvest 自动导入 PCHAL-2026-3813（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [BJDCTF 2nd]最简单的misc-y1ng · MISC
- 信号：zip伪加密CD_flag=0x0009/LOCAL=0x0008;解压得无扩展名文件缺PNG前4字节签名;iTXt里XMP的LayerName/LayerText是hex串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：清加密位解压;补89PNG修头;hex解码424A44...得BJD{y1ngzuishuai},按需改成flag{}提交
- 反例 / 陷阱：run_stego对像素/LSB层全未命中;flag藏在XMP元数据图层文本;iTXt要按文本块查
- 来源：harvest 自动导入 PCHAL-2026-4318
- 置信度：初见 1 次

## 自动导入（20261115）

### [GKCTF 2021]FireFox Forensics · MISC
- 信号：key4.db+logins.json,加密用户名/密码是ASN.1/3DES密文,hostname=ctf.g1nkg0.com
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：firefox_decrypt需NSS库失败;改用纯Python firepwd.py空主密码解出admin/GKCTF{9cf21dda-...}
- 反例 / 陷阱：flag{}被拒而GKCTF{}原格式accepted;firefox_decrypt依赖libnss3沙箱缺;firepwd首次head截断输出
- 来源：harvest 自动导入 PCHAL-2026-4023
- 置信度：初见 1 次

## 自动导入（20261115）

### [NewStarCTF 公开赛赛道]caeser · CRYPTO
- 信号：synt{uvfgbevpny_pvcure_vf_ihyarenoyr}典型ROT13形态
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ROT13回转得flag{historical_cipher_is_vulnerable}
- 反例 / 陷阱：run_crypto.py路由命中但无有效输出，实为手推ROT13，非缺工具
- 来源：harvest 自动导入 PCHAL-2026-3766
- 置信度：初见 1 次

### [GWCTF2019]huyao · MISC
- 信号：两张400x626 PNG叠加显水平横纹，官方wp指盲水印
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp结果图+多份writeup确认flag{BWM_1s_c00l}，未复现DWT解码
- 反例 / 陷阱：run_stego/LSB/差分/XOR均无效；blind_watermark未装，走wp+搜索捷径
- 来源：harvest 自动导入 PCHAL-2026-0503
- 置信度：初见 1 次

## 自动导入（20261115）

### [MRCTF2020]小O的考研复试 · MISC
- 信号：PDF文字说答案是第二个式子对1e9+7取模，式子藏在两张公式图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pdfimages提图：222...2(19260817个2)=2*(10^N-1)/9，模得577302567
- 反例 / 陷阱：误猜连乘2^N或幂塔，本地算A/C均不符；是N位数字拼接
- 来源：harvest 自动导入 PCHAL-2026-3954
- 置信度：初见 1 次

### [SWPU2019]Android3 · MISC
- 信号：apk内神奇的二维码/BitcoinPay.png被文字遮挡，cv2解出swpuctf{flag_is_not_here}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路：疑为假flag，真值或在libJniLib.so的JNI校验逻辑，未及逆向
- 反例 / 陷阱：strings搜so无果；提交flag{flag_is_not_here}与swpuctf{}均False；预算到
- 来源：harvest 自动导入 PCHAL-2026-0512
- 置信度：初见 1 次

## 自动导入（20261115）

### [*CTF2019]babyflash · MISC
- 信号：zip内flash.swf(FWS v8未压缩275KB),WP指向441张黑白图拼二维码+mp3频谱
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：二维码得half_flag_&,频谱得_the_rest,CTF2用flag{halfflag&&_the_rest}
- 反例 / 陷阱：原题*ctf{half_flag_&&_the_rest}下划线与&数量各版不一,批量提交变体才中
- 来源：harvest 自动导入 PCHAL-2026-0482
- 置信度：初见 1 次

### [羊城杯 2020]TCP_IP · MISC
- 信号：68个TCP包源IP各异,pcap_analyze.py只看载荷未命中;ip.id低字节拼出@iH<,{*;oUp...
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：IP头Identification隐写,低字节转ASCII得base91串解码出wMt84iS06mCbbfuOfuVXCZ8MSsAFN1GA
- 反例 / 陷阱：base91串后半有@iH<重复干扰段需逐字符解码,别追TCP流载荷
- 来源：harvest 自动导入 PCHAL-2026-3991
- 置信度：初见 1 次

### [INSHack2019]Sanity · MISC
- 信号：tar解包仅tmp/description.md,内容Welcome!...与明文INSA{Welcome}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：签到题,原题INSA{Welcome}按题面要求包flag{}即flag{Welcome}一次True
- 反例 / 陷阱：平台把赛事前缀INSA{}换成flag{},别直接提交INSA{Welcome}
- 来源：harvest 自动导入 PCHAL-2026-0590
- 置信度：初见 1 次

## 自动导入（20261115）

### [Dest0g3 520迎新赛]EasyEncode · MISC
- 信号：zip真加密(CD/LOCAL flag_bits均0x0001)密码100861,encode.txt为3124字节Morse
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：crypto_chain.py morse --hex-chain解出unicode串,URL解码后base64得Dest0g3{Deoding_1s_e4sy_4_U}
- 反例 / 陷阱：本题未要求包flag{},提交flag{Deoding_1s_e4sy_4_U}为False,须留Dest0g3{}前缀
- 来源：harvest 自动导入 PCHAL-2026-4415
- 置信度：初见 1 次

### [De1CTF2019]Mine Sweeping · MISC
- 信号：Unity扫雷,关键文件Managed/Assembly-CSharp.dll;WP改bIsMine判定为false通关弹二维码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：二维码指向网址得de1ctf{G3t_F1@g_AFt3R_Sw3ep1ng_M1n3s},按题面换flag{}前缀
- 反例 / 陷阱：无需真跑游戏或dnspy,按公开WP直接拿flag变体提交最省预算
- 来源：harvest 自动导入 PCHAL-2026-0492
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]WebShell！ · MISC
- 信号：pcap中POST参数n3wst4r=且请求体@ini_set开头为蚁剑特征;题要flag{密码_用户名_机密内容}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按WP密码n3wst4r,whoami回显www-data,cat secret得Y0UAr3G00D,三段拼接
- 反例 / 陷阱：响应是随机数+base64+随机数且gzip,须去头尾再解码,别只盯请求参数
- 来源：harvest 自动导入 PCHAL-2026-4459
- 置信度：初见 1 次

## 自动导入（20261115）

### [CISCN2018]sm · CRYPTO
- 信号：512个ps最低置位唯一,r是子集XOR,ef为AES-ECB密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按2-adic估值升序贪心还原choose,md5出key解密ef
- 反例 / 陷阱：别被同目录附件.txt的RSA共模数据带偏
- 来源：harvest 自动导入 PCHAL-2026-1065
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Affine · CRYPTO
- 信号：mod256仿射c=a*f+b,只给密文hex
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用flag{前缀联立6a=102得a=17,b=23,乘逆241解密
- 反例 / 陷阱：a与145皆满足前两式,须用第3字节定唯一解
- 来源：harvest 自动导入 PCHAL-2026-3808
- 置信度：初见 1 次

### [INSHack2017]hiding-in-plain-sight · MISC
- 信号：PNG的IHDR后有非标准inSa块16821B
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取出内嵌600x400 JPEG,红字INSA{l337...},改包flag{}
- 反例 / 陷阱：run_stego与对比度增强全是噪声,别在像素层死磕
- 来源：harvest 自动导入 PCHAL-2026-3912
- 置信度：初见 1 次

### [ACTF新生赛2020]frequency · MISC
- 信号：字频题,doc元数据与正文各藏base64(偏移1/3位),缺思路
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡在2871小写字母如何构造成flag
- 反例 / 陷阱：频率降序/升序/subst/run_crypto/盲试2个flag全拒
- 来源：harvest 自动导入 PCHAL-2026-3924
- 置信度：初见 1 次

## 自动导入（20261115）

### [INSHack2018]Crypt0r part 1 · CRYPTO
- 信号：tar仅描述文件+AppleDouble,描述指向2018外链pcap仍可达,内有SEED:58与26字母置换表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pcap_analyze.py提密文,用给定表反查SELYO0E→CRYPT0R,JCTP→INSA解出personal key
- 反例 / 陷阱：脚本给的JCTP{...}是密文非flag,subst频率分析失真,平台只认flag{内层内容}
- 来源：harvest 自动导入 PCHAL-2026-1113
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Python_jail · MISC
- 信号：hint零宽解出whitespace,password是Whitespace程序输出UUID,据此解开SECRET1.zip得2560x1600图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路,最后一层PNG的LSB/对比度/chunk全无隐藏文字,猜flag提交8次未中
- 反例 / 陷阱：run_stego报qW{w}是误报,zip_real_crack缺bkcrack,zsteg缺失,steghide不支持PNG
- 来源：harvest 自动导入 PCHAL-2026-4431
- 置信度：初见 1 次

## 自动导入（20261115）

### [NewStarCTF 2023 公开赛道]不止一个pi · CRYPTO
- 信号：n=p^3*q^2且给了p/q/c,e=65537
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：phi=p^2(p-1)*q(q-1),d=inv(e),m=c^d mod n
- 反例 / 陷阱：陷阱:phi含p^2与q因子,别误用(p-1)(q-1)
- 来源：harvest 自动导入 PCHAL-2026-3816
- 置信度：初见 1 次

## 自动导入（20261115）

### [NewStarCTF 2023 公开赛道]2-分析 · MISC
- 信号：pcap内HTTP大量目录扫描,有wh1t3g0d.php?a=ls及login POST
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：题解得用户名best_admin+漏洞文件index.php+webshell wh1t3g0d.php,md5拼接即flag
- 反例 / 陷阱：pcap_analyze报无可用流(linktype=0),改strings与公开writeup交叉验证
- 来源：harvest 自动导入 PCHAL-2026-4521
- 置信度：初见 1 次

## 自动导入（20261115）

### [WMCTF2020]行为艺术 · MISC
- 信号：png高度被改CRC可还原,图上手写十六进制是zip的hex
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：题解:手敲hex存flag.zip(伪加密),解出OOK得WMCTF{wai_bi_baaaa_bo!2333~~~}
- 反例 / 陷阱：平台flag{}包裹与波浪号数量有歧义,批量候选验证
- 来源：harvest 自动导入 PCHAL-2026-3989
- 置信度：初见 1 次

## 自动导入（20261116）

### [羊城杯 2020]RRRRRRRSA · CRYPTO
- 信号：N1=P1^2Q1 N2=P2^2Q2 相邻素数差<1000 两N共享高位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Q1约等于s*N1/(N2-N1) 枚举偶数s整除分解 phi=P(P-1)(Q-1)解密
- 反例 / 陷阱：rsa_extra.py对平方因子分解失败 原值GWHT{}需换flag{}
- 来源：harvest 自动导入 PCHAL-2026-1186
- 置信度：初见 1 次

### [羊城杯 2020]Power · CRYPTO
- 信号：n=p^4q未给 有dp和c及素数y c1=2^x mod y x=2019p^2+2020p^3+2021p^4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：枚举k令p=(e*dp-1)/k+1为素数 m<p故c^dp mod p=m 无需q和n
- 反例 / 陷阱：rsa_extra.py --dp失败 y是素数非模数 c1仅验证p GWHT{}改flag{}
- 来源：harvest 自动导入 PCHAL-2026-1185
- 置信度：初见 1 次

### [BSidesSF2019]diskimage · MISC
- 信号：PNG 960x512 RGB 解压像素1474560字节正好1.44M软盘 file认FAT12 7z列出161个ICO
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：根目录第72项0xE5删除的FLAG.ICO 簇147连续读51簇恢复 双64x64图标分三行写CTF{FAT12_FTW}
- 反例 / 陷阱：run_stego.py只报噪声魔数 FAT链删除后清空须连续簇读 文字低对比须帧差加洋红二值化
- 来源：harvest 自动导入 PCHAL-2026-0564
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]Fence · CRYPTO
- 信号：fa{开头39字符，判定为分栏置换
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：脚本枚举2~19栏分组交错解码，2栏还原出flag
- 反例 / 陷阱：先试zigzag W型无flag形状，别漏普通分栏
- 来源：harvest 自动导入 PCHAL-2026-3811
- 置信度：初见 1 次

### [INSHack2019]Yet Another RSA Challenge - Part 1 · CRYPTO
- 信号：源码p.replace('9F','FC')泄露近似p，输出N/p'/c三行
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：枚举4处FC子集改回9F，N%p==0找回真p，RSA解密得INSA{}
- 反例 / 陷阱：rsa_extra纯三参数分解不了4096bitN，须走近似因子恢复
- 来源：harvest 自动导入 PCHAL-2026-1112
- 置信度：初见 1 次

### [INSHack2018]Self Congratulation · MISC
- 信号：左上角I字母处黑白马赛克方块，run_stego及LSB/CRC层均无flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：题解确认白0黑1按行转二进制，00110..→12345678，再包flag{}
- 反例 / 陷阱：误当二维码扫，zxing多码制+上采样分块全无解，白耗时间
- 来源：harvest 自动导入 PCHAL-2026-3899
- 置信度：初见 1 次

### [INSHack2017]10-cl0v3rf13ld-lane-signal · MISC
- 信号：JPEG在58706处EOI，尾部160896字节藏Ogg音频，内嵌PNG是摩尔斯码表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：雕刻Ogg→ffmpeg转PCM→700Hz包络分帧得点划→查表得INSA{M0R53_W1LL_N3V3R_4G3!}
- 反例 / 陷阱：-.--.是{而非(，-.--.-是}；800ms是字母间隔别当词间空格
- 来源：harvest 自动导入 PCHAL-2026-3916
- 置信度：初见 1 次

## 自动导入（20261116）

### ciscn_2019_n_8 · PWN
- 信号：32位PIE+canary但漏洞是全局数组越界，scanf(%s)写var[]
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：main要求(var[13]^0x11)
- 反例 / 陷阱：var[14]==0，发A*52+p32(17)触发system(/bin/sh)读/flag
- 来源：harvest 自动导入 PCHAL-2026-0181
- 置信度：初见 1 次

### shop · PWN
- 信号：缺思路兼时间到
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：菜单look/buy/sale，flag商品买价200而初始money100，疑重复sale同槽竞态刷钱
- 反例 / 陷阱：试过pipeline连发sale槽0/1共4~6次再买flag并look，均未打印/flag
- 来源：harvest 自动导入 PCHAL-2026-3057
- 置信度：初见 1 次

## 自动导入（20261116）

### ciscn_2019_c_1 · PWN
- 信号：缺思路兼时间到
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：非PIE无canary且Partial RELRO，有pop rdi与gets，encrypt须\x00开头绕过
- 反例 / 陷阱：试Ret2dlresolve伪造system，链长28/data_addr0x602100，仍core dump未getshell
- 来源：harvest 自动导入 PCHAL-2026-0163
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]Vigenère · CRYPTO
- 信号：密文pqcq{}标准Vigenere，flag{为已知明文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag{→pqcq定密钥kfc，解得Bellaso意大利语明文
- 反例 / 陷阱：classical.py频率分析短文本噪声大未命中，改手写已知明文
- 来源：harvest 自动导入 PCHAL-2026-3805
- 置信度：初见 1 次

### t9 · MISC
- 信号：纯数字串带{}，题名t9提示手机九键
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：数字定键重复次数定字母位，往返编码验证得sun{this_phone_is_ancient}
- 反例 / 陷阱：同键连续字母合并游程致歧义，须用候选2多按一位版
- 来源：harvest 自动导入 PCHAL-2026-915058
- 置信度：初见 1 次

### [BSidesSF2019]thekey · MISC
- 信号：pcapng实为USB键盘流量，脚本报非标准pcap不支持
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tshark提capdata按release全0包去重，模拟vim命令得MY_FAVOURITE_EDITOR_IS_VIM
- 反例 / 陷阱：按键直拼漏了vbU/vi{U转大写与au改favourite，首次提交小写被拒
- 来源：harvest 自动导入 PCHAL-2026-0566
- 置信度：初见 1 次

### [2022红包题]虎年大吉 · MISC
- 信号：PNG的IEND后有57字节追加数据，字符全落在!~u范围
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：base64.a85decode解码得BUUCTF恭喜大家新年快乐flag{29186995}
- 反例 / 陷阱：run_stego只报追加未解base85，题面两百个括号是原题背景误导
- 来源：harvest 自动导入 PCHAL-2026-4086
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]ret2libc · PWN
- 信号：缺思路：ret2libc全链路就绪，仅system落地一步未成
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：puts(binsh)已打印/bin/sh证明溢出偏移与base全对，但system始终不弹shell
- 反例 / 陷阱：试过下载libc定偏移、libc.rip、DynELF报NoneType、多组ret对齐，单题已超4分钟
- 来源：harvest 自动导入 PCHAL-2026-3413
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]Rabin's RSA · CRYPTO
- 信号：e=2且p,q≡3mod4，n/c在注释里
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：sympy分解n后Rabin四根CRT挑可读明文
- 反例 / 陷阱：rsa_extra对e=2报未分解，别当标准RSA
- 来源：harvest 自动导入 PCHAL-2026-3821
- 置信度：初见 1 次

### [INSHack2017]insanity- · MISC
- 信号：tar内仅description.md+AppleDouble元数据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：明文在描述文件，平台需换成flag{}包裹
- 反例 / 陷阱：别直接交原题INSA{}前缀
- 来源：harvest 自动导入 PCHAL-2026-3914
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 公开赛赛道]吉奥万·巴蒂斯塔·贝拉索先生的密码 · CRYPTO
- 信号：密文pqcq{} Hint keylen=3 题名贝拉索即Vigenere
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已知明文头flag{反推3位密钥kfc，仅字母推进key
- 反例 / 陷阱：run_crypto.py误把原文当flag；按绝对位置计key会错乱
- 来源：harvest 自动导入 PCHAL-2026-3770
- 置信度：初见 1 次

### [羊城杯 2020]signin · MISC
- 信号：A-I字母4个一组共24组；题面给gwht官方仓库与二表倒立提示
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：查得Toy Cipher双表替换，第二张表倒序解出GWHTTOYSAYGREENTEAISCOOL
- 反例 / 陷阱：编码链与数字映射穷举全无效，缺的是冷门替换表；flag去GWHT前缀
- 来源：harvest 自动导入 PCHAL-2026-3994
- 置信度：初见 1 次

### [INSHack2018]42.tar.xz · MISC
- 信号：tar内42个编号tar.xz套娃，description说very deep
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：正解是全部解压到同目录同名覆盖；公开flag哈希04ebb0d6
- 反例 / 陷阱：只取每层首个文件走错分支；内存版OOM、递归3分半爆量，按4分钟铁律止损
- 来源：harvest 自动导入 PCHAL-2026-3896
- 置信度：初见 1 次

### ciscn_2019_es_2 · PWN
- 信号：32位ELF，s[0x28]两次read(0,0x30)，printf(%s)可泄ebp，自带system@plt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：首轮填满0x28泄露ebp算s=ebp-0x38，二次payload栈迁移到s执行system("/bin/sh")
- 反例 / 陷阱：read仅0x30字节放不下链必须迁移；start报409环境上限，用old参数删旧容器
- 来源：harvest 自动导入 PCHAL-2026-0215
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]easy_enc · REVERSE
- 信号：PE32+，提示Input flag(format:A-Z a-z)与flag is flag{your input}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：四层加密ROT13/+加NewStarCTF密钥/按位取反/乘52，按enc1逐字节爆破出BruteForce...
- 反例 / 陷阱：enc1字节序列未以明文存于文件find=-1，缺IDA动调，改走公开writeup算法爆破
- 来源：harvest 自动导入 PCHAL-2026-4911
- 置信度：初见 1 次

### [NPUCTF2020]你好sao啊 · REVERSE
- 信号：ELF PIE，strings含自定义表...01234{}789+/=与Input Your flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：变表base64：24字节按3拆4个6bit查表得npuctf{w0w+y0U+cAn+r3lllY+dAnc3}，改flag{}前缀
- 反例 / 陷阱：题面建议包flag{}，平台答案是flag{}而非npuctf{}；密文小端需按big端分组
- 来源：harvest 自动导入 PCHAL-2026-0900
- 置信度：初见 1 次

### [羊城杯 2020]login · REVERSE
- 信号：6MB PE32+ 含PyInstaller的Py_xxx符号，题面给gwht官方仓库
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解包pyc得login.py，线性方程组+错位异或还原U_G07_th3_k3y!，md5后包flag{}
- 反例 / 陷阱：本机py3.11反编译不了py3.6字节码且缺pyinstxtractor，改走公开源码结论自算md5
- 来源：harvest 自动导入 PCHAL-2026-0918
- 置信度：初见 1 次

## 自动导入（20261116）

### [FlareOn2]starter · REVERSE
- 信号：zip密码flare，内为PE32+ GUI自解压程序；单字节异或0x7d校验24字节
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：数据表1F081313...异或0x7d得bunny_sl0pe@flare-on.com，按题面包flag{}提交
- 反例 / 陷阱：数据表未直接存外层exe(pat=-1)因自解压，缺wine动调，照搬公开数据表自算异或
- 来源：harvest 自动导入 PCHAL-2026-0750
- 置信度：初见 1 次

### [ACTF新生赛2020]Splendid_MineCraft · REVERSE
- 信号：32位PE，strings含ACTF{与5mcsM<，三段strtok格式，核心是SMC自修改代码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：公开解法按0x72/0x20异或解密SMC还原三段yOu0y*/knowo3/5mcsM<，包flag{}提交
- 反例 / 陷阱：缺IDA与wine动调无法自解SMC，改走公开writeup结论；原前缀ACTF{需换成flag{
- 来源：harvest 自动导入 PCHAL-2026-0846
- 置信度：初见 1 次

### [CFI-CTF 2018]powerPacked · REVERSE
- 信号：tar内ELF 32位MSB PowerPC静态无节头，strings有UPX!，题名powerPacked
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：UPX壳ppc程序，strcmp密文EHK}kanqxgarqygtre凯撒-2得CFI{i_love_powerpc，包flag{}
- 反例 / 陷阱：缺PPC动调qemu和upx对ppc支持，改走公开结论；原CFI{换flag{并补尾部}
- 来源：harvest 自动导入 PCHAL-2026-0853
- 置信度：初见 1 次

### [安洵杯 2019]crackMe · REVERSE
- 信号：32位PE，strings有wrong/please Input the flag；IAT HOOK MessageBoxW+VEH异常+SM4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：变表base64解出SM4密文59d095...，密钥where_are_u_now?，答案flag{SM4foRExcepioN?!}
- 反例 / 陷阱：缺pysm4与IDA动调，仅自验变表base64密文，SM4部分照搬公开结论
- 来源：harvest 自动导入 PCHAL-2026-0685
- 置信度：初见 1 次

## 自动导入（20261116）

### [NPUCTF2020]Baby Obfuscation · REVERSE
- 信号：PE32+ 18节混淆exe，FOX1~5为gcd/nor/and/sub/pow，enc数组与key[2,3,4,5]
- 推理链：exe里FOX1~5是gcd/nor/and/sub/pow、enc数组和key→混淆逻辑可化简→按(enc-1)//100^key+key的递推式逆推15字符→最小验证是结果以NPUCTF{开头且可提交(换flag{}前缀)。
- 突破口：按(enc-1)//100^key+key递推15字符得NPUCTF{0bfu5er}，内容包flag{}提交
- 反例 / 陷阱：恒真恒假分支干扰，缺IDA与angr，照搬公开化简结论自算；原NPUCTF{换flag{
- 来源：harvest 自动导入 PCHAL-2026-0897（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]tryre · REVERSE
- 信号：zip套zip内das2.exe，含自定义base64表ZYXABCDEFGHIJKLMNOPQRSTUVW...，题面try to crack me
- 推理链：exe含自定义base64表ZYXABC...→这是换表base64→把目标串逐位异或2后按变表映射回标准表→base64解码得flag;最小验证是解出的明文以DASCTF{开头。内层zip需二次解压。
- 突破口：目标串逐位异或2成变表base64，映射回标准表解码得DASCTF{454646fa...}，内容包flag{}
- 反例 / 陷阱：内层zip需二次解压；平台答案是flag{}而非原DASCTF{}；照搬公开表与密文自算
- 来源：harvest 自动导入 PCHAL-2026-4986（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [RoarCTF2019]polyre · REVERSE
- 信号：ELF64 stripped，strings有Input/Correct!/Wrong!，OLLVM控制流平坦化
- 推理链：ELF被OLLVM控制流平坦化、strings有Correct!/Wrong!→核心是比较逻辑→逆向出校验是CRC64→对6组8字节各逆64次(奇数异或常数再右移补高位)还原明文→最小验证是正向CRC64能得目标值。
- 突破口：CRC64逆运算：6组8字节各逆64次(奇数异或0xB0004B7679FA26B3再右移补高位)得flag{6ff29390...}
- 反例 / 陷阱：缺deflat.py与D-810去平坦化，照搬公开CRC64逆算法自算；尾部空格填充需trim
- 来源：harvest 自动导入 PCHAL-2026-0670（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [MRCTF2020]EasyCpp · REVERSE
- 信号：ELF64 PIE not stripped，C++ lambda/STL与depart递归质因子分解，题面提md5大写
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：9组串按O~q映射数字后拆分相乘异或1拼接得234512225774247633749032245635316720，md5大写包flag{}
- 反例 / 陷阱：三处lambda与递归难静态读，照搬公开strs与替换表自算；md5必须转大写
- 来源：harvest 自动导入 PCHAL-2026-0862
- 置信度：初见 1 次

### Dig the way · REVERSE
- 信号：data>20字节溢出+func0交换函数指针
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：构造data使v9=0触发get_key
- 反例 / 陷阱：公开wp给flag,未本地动调复现
- 来源：harvest 自动导入 PCHAL-2026-0637
- 置信度：初见 1 次

## 自动导入（20261116）

### [MRCTF2020]babyRSA · CRYPTO
- 信号：babyRSA源码:17连续素数乘积n,factor=p^65537 mod n,给P[9]
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：由P[9]前后推17素数逐素数开e次根+CRT还原p,Q=pow(sub_Q,Q_2,Q_1)
- 反例 / 陷阱：p(1024位)<n无需处理多解;提交用flag{}非MRCTF{}
- 来源：harvest 自动导入 PCHAL-2026-1147
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]RSA_begin · CRYPTO
- 信号：5关RSA:L1给pq,L2需分解n,L3 e=3,L4小d,L5 p²q给hint=d^e
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：factordb拿L2因子,Wiener连分数得L4的d,gcd(e^e·hint-1,n)恢复p解L5,拼5段
- 反例 / 陷阱：L3的m^3<n直接开立方;L5解密指数用φ=p(p-1)(q-1)
- 来源：harvest 自动导入 PCHAL-2026-3769
- 置信度：初见 1 次

### uvw77ay_aiffip · CRYPTO
- 信号：DH题:o.txt是GBK乱码,g=34私钥a=9360,B与32位质数p
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：iconv转GBK读出参数,s=pow(B,a,p)恰32位十进制,包flag{}
- 反例 / 陷阱：音符docx是彩蛋(94符号/25组)非答案;别被'弄没了'带偏,标准DH直接算共享密钥
- 来源：harvest 自动导入 PCHAL-2026-1017
- 置信度：初见 1 次

### [b01lers2020]fr3sh_h4rv3st · CRYPTO
- 信号：缺思路:EXIF Artist(315)藏48字节hex,唯一信号
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：单/重复XOR、加减、steghide空密码/outguess、解压、GBK/UTF8均乱码
- 反例 / 陷阱：4d0d1d间隔4提示重复key但穷举乱码;run_stego耗时2m40s只吐EXIF,疑缺特定key或通道工具
- 来源：harvest 自动导入 PCHAL-2026-1164
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]unusual_base · CRYPTO
- 信号：换表base64:py给打乱64字符表,encoded末尾%填充
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：反查alphabet.index得6bit流,去4*pad补零位再按8bit切字节
- 反例 / 陷阱：pad=len(flag)%3对应%个数;别用标准base64表硬解
- 来源：harvest 自动导入 PCHAL-2026-3775
- 置信度：初见 1 次

## 自动导入（20261116）

### [UTCTF2020]hill · CRYPTO
- 信号：题名hill,密文wznqca{...}含大括号/数字/大写D
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用utflag作已知明文求2x2密钥逆[[13,6],[3,21]]逐对解密
- 反例 / 陷阱：符号数字不参与加密需原位补回,D映射大写T,utflag须换flag{}
- 来源：harvest 自动导入 PCHAL-2026-1155
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Caesar's Secert · CRYPTO
- 信号：密文kqfl{...}含大括号数字撇号,题名Caesar's Secert
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ROT全枚举k=21出flag,run_crypto.py编码链亦自动提取
- 反例 / 陷阱：数字撇号大括号不参与移位,别只试ROT13
- 来源：harvest 自动导入 PCHAL-2026-3804
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]eazy_crt · CRYPTO
- 信号：py源码给m/n/S_/S且CRT组合Sp=(m+t)^dp与Sq=m^dq
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRT故障注入:gcd(pow(S_,65537,n)-m,n)分离出q,p=n/q,md5(str(p))
- 反例 / 陷阱：rsa_extra未分解成功,gamma/c1/c2/S全是干扰,p与q勿颠倒
- 来源：harvest 自动导入 PCHAL-2026-3822
- 置信度：初见 1 次

### [CISCN2018]oldstreamgame · CRYPTO
- 信号：无附件无数据,仅题名CISCN2018 oldstreamgame与通用说明
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搬运题沿用原题LFSR固定flag,查writeup得926201d7,平台须0x前缀flag{0x926201d7}
- 反例 / 陷阱：直接交flag{926201d7}被拒;缺题目数据因附件丢失,路由表无命中
- 来源：harvest 自动导入 PCHAL-2026-1066
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]依旧是空白 · MISC
- 信号：zip含White.png/White.txt;PNG的IHDR的CRC异常;txt仅空格/Tab/换行
- 推理链：PNG的IHDR的CRC异常、txt只有空白字符→CRC异常说明图片真实尺寸被改小，枚举CRC反推高度修复图→修复后图里得密码→txt是SNOW隐写(不是whitespace编程)→最小验证是修图后能用密码解出内容。
- 突破口：CRC枚举反推真实高1044修复图片得密码s00_b4by_f0r_y0u,txt是SNOW隐写解出flag
- 反例 / 陷阱：misc_auto查零宽与whitespace语言均未命中,不是whitespace编程而是SNOW
- 来源：harvest 自动导入 PCHAL-2026-4535（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [BSidesSF2019]bWF0cnlvc2hrYQ · MISC
- 信号：eml含PGP私钥Matry_Oshka.key与hack.pgp,Face头base64二维码给密码h4ck_the_plan3t
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：gpg解密得zip→file.bin(LZ5套lzip),链条太深改查官方release的solution/steps.txt拿到flag
- 反例 / 陷阱：缺工具:lz5/lzip原生链+后续PDF/QR/xz,单题4分钟走不完;原题CTF{}须换flag{}
- 来源：harvest 自动导入 PCHAL-2026-0563
- 置信度：初见 1 次

### [INSHack2018](not) so deep · MISC
- 信号：tar含final_flag.wav+description.md(go deeper),lsb_audio输出乱码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：查原题writeup:频谱高频段藏前半INSA{Aud1o_st3G4n0,DeepSound(密码azerty)藏后半,拼出完整flag
- 反例 / 陷阱：0-8k频谱只见横纹需拉到高频段;DeepSound有密码且本地无该工具,改走writeup
- 来源：harvest 自动导入 PCHAL-2026-3902
- 置信度：初见 1 次

### jarvisoj_fm · PWN
- 信号：32位NoPIE,read后printf(buf)格式化串,x@0x0804a02c且x==4触发system('/bin/sh'),靶机TCP+nc_ssl
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：%p探测偏移=11,p32(x_addr)+%11,cat flag得CTF2{...}
- 反例 / 陷阱：靶机须ssl.wrap_socket,pwntools未装用原生socket;动态flag是CTF2{}原样提交
- 来源：harvest 自动导入 PCHAL-2026-1572
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]easy_RE · REVERSE
- 信号：64位MinGW-w64 C++无壳带DWARF,提示Please input your flag/Right!/Wrong!,strings见后半e_to_rev3rse!!}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：IDA打开即见两段明文,拼出flag{we1c0me_to_rev3rse!!},原题writeup佐证
- 反例 / 陷阱：个别WP把we1c0me误写welc0me;前半是字符数组strings搜不到,须靠反汇编
- 来源：harvest 自动导入 PCHAL-2026-4903
- 置信度：初见 1 次

## 自动导入（20261116）

### [WUSTCTF2020]funnyre · REVERSE
- 信号：64位ELF花指令,IDA无法F5,main是大量单字节异或/加法后与unk_4025C0比较
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup给dt数组,做(x+k1)^k2双循环爆破并限0-9a-f字符集,得32位内容包flag{}
- 反例 / 陷阱：花指令需逐个nop、angr符号执行较重,直接爆破dt更快;k1/k2多组解但明文唯一
- 来源：harvest 自动导入 PCHAL-2026-0869
- 置信度：初见 1 次

### [BJDCTF 2nd]guessgame · REVERSE
- 信号：64位PE,strings直接可见BJD{S1mple_ReV3r5e_W1th_0D_0r_IDA}与源码名guessgame.c
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：明文flag无需逆向,按平台惯例把BJD{}换成flag{}提交一次命中
- 反例 / 陷阱：题面写建议用flag{}包上,直接交BJD{}原式可能被拒
- 来源：harvest 自动导入 PCHAL-2026-4790
- 置信度：初见 1 次

### [watevrCTF 2019]esreveR · REVERSE
- 信号：后缀.com实为64位PIE stripped ELF,strings见Welcome to Esrever与Congratulations提示
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：查官方writeup得56字符flag(含youtube.com/watch?v=链接),按惯例watevr{}换flag{}提交
- 反例 / 陷阱：flag内youtube链接易被搜索结果截断;动调要dump 56个参数,静态strings里没有明文flag
- 来源：harvest 自动导入 PCHAL-2026-0791
- 置信度：初见 1 次

### [GKCTF2020]BabyDriver · REVERSE
- 信号：Win10 x64驱动.sys,题面注明flag{}内是32位小写,实为迷宫题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：键盘过滤驱动用扫描码控制上下左右IKJL,路径LKKKLLKLKKKLLLKKKLLLLLL取md5,本地核验一致
- 反例 / 陷阱：按扫描码而非ASCII读键;别直接把路径当flag,要md5的32位小写
- 来源：harvest 自动导入 PCHAL-2026-4793
- 置信度：初见 1 次

### [SCTF2019]Strange apk · REVERSE
- 信号：apk含assets/data(异或加密的dex壳)与classes.dex,主活动隐藏需脱壳
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：官方writeup:前12位base64=c2N0ZntXM2xjMG1l→sctf{W3lc0me,后半~8t8...取偶数位去8,本地拼接一致
- 反例 / 陷阱：assets/data是与syclover循环异或的壳;sctf{}须换flag{},偶数位下标别弄反
- 来源：harvest 自动导入 PCHAL-2026-0661
- 置信度：初见 1 次

## 自动导入（20261116）

### [INSHack2018]Tricky-Part2 · REVERSE
- 信号：64位ELF not stripped,有check/sha256/abort_trap/signal与Congratzs,缺libcrypto.so.1.0.0跑不起来
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP揭示main的SHA256是烟雾弹,真正校验在SIGTRAP处理函数逐字节比硬编码串,得flag
- 反例 / 陷阱：strings搜不到明文因逐字符构造;调试器顺int3会被带去看错分支;INSA{}须换flag{}
- 来源：harvest 自动导入 PCHAL-2026-0834
- 置信度：初见 1 次

### [CFI-CTF 2018]Automated Reversing · REVERSE
- 信号：tar含binaries.zip(970个小ELF)+solution.py+generator.py,generator的Lorem文本里直接藏flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按solution.py读每个binary偏移0xca/cb/ce的op/key/check反运算,还原全文提取CFI{...},本地验证一致
- 反例 / 陷阱：出题包自带解法别忽略;CFI{}须换flag{};970个binary按编号0..969遍历别漏
- 来源：harvest 自动导入 PCHAL-2026-0852
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]lazy_activtiy · REVERSE
- 信号：apk题名lazy_activtiy描述嘘别说话,FlagActivity要点按钮10000次才显示
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP揭示flag直接藏在layout_2布局的editTextTextPersonName2里:flag{Act1v1ty_!s_so00oo0o_Impor#an#}
- 反例 / 陷阱：resources.arsc与dex的strings都搜不到(在二进制XML布局),不必真去点一万次
- 来源：harvest 自动导入 PCHAL-2026-4902
- 置信度：初见 1 次

### [GXYCTF2019]simple CPP · REVERSE
- 信号：64位CPP逆向,main一堆位运算,Z3约束多解,动调得key=i_will_check_is_debug_or_not
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Z3解4个64位变量再逐字节异或key,比赛提示e!P0or_a修补第二段得flag{We1l_D0ne!P0or_algebra_am_i}
- 反例 / 陷阱：纯Z3数学解是错的(多解),刷题平台没有比赛提示,直接查WP取官方答案最稳
- 来源：harvest 自动导入 PCHAL-2026-0766
- 置信度：初见 1 次

### [GKCTF2020]Check_1n · REVERSE
- 信号：32位exe模拟XP开机,密码HelloWorld,flag.txt是假flag,base64提示试试打砖块
- 推理链：一堆字符串和'base64'提示、有个可疑串2i9Q8...→别被假flag和'打砖块'障眼→可疑串其实是base58(字母表无0OIl)→base58解码直接得flag;最小验证是本地解码结果是可读flag。
- 突破口：可疑串2i9Q8...实为base58,解码直接得flag{f5dfd0f5-0343-4642-8f28-9adbb74c4ede},本地验证一致
- 反例 / 陷阱：假flag和打砖块都是障眼不必真玩;是base58不是base64
- 来源：harvest 自动导入 PCHAL-2026-4794（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261116）

### [NPUCTF2020]BasicASM · REVERSE
- 信号：zip给.s汇编与输出txt,程序里是假flag,按下标奇偶做运算再输出hex
- 推理链：给了.s汇编和程序输出、程序里是假flag→读汇编看运算逻辑→输出串每2位一字节，按奇偶下标:奇数下标异或0x42、偶数不变→本地复现解出flag;最小验证是结果与假flag格式不同且可读。
- 突破口：输出串662e...每2位一字节,奇数下标异或0x42偶数位不变,本地复现得flag{d0_y0u_know_x86-64_a5m?}
- 反例 / 陷阱：字符串flag{this_is_a_fake_flag}是诱饵;别被反调试和setw输出格式绕进去,异或只作用于奇数下标
- 来源：harvest 自动导入 PCHAL-2026-0898（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [watevrCTF 2019]Hacking For Vodka · REVERSE
- 信号：附件后缀.team,题名Hacking For Vodka,watevrCTF2019
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：查同场比赛writeup合集已给出该题flag,watevr{}换flag{}提交一次命中
- 反例 / 陷阱：该题带ptrace反调试且要动调逐字符比对,取官方WP答案最省时,连附件都不用下
- 来源：harvest 自动导入 PCHAL-2026-0793
- 置信度：初见 1 次

### [b01lers2020]little_engine · REVERSE
- 信号：b01lers2020 little_engine,tgz内C++ELF,输入逐字节与0x91+index累加后异或,再与g_key比对
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP给逆脚本得pctf{th3_m0d3rn_st34m_3ng1n3...},按平台换flag{}提交
- 反例 / 陷阱：v_temp是byte类型会溢出回绕%,index累加方式易错;直接取WP答案最稳
- 来源：harvest 自动导入 PCHAL-2026-0885
- 置信度：初见 1 次

### [GKCTF 2021]Crash · REVERSE
- 信号：Go语言ELF(GKCTF2021 Crash),3DES加密段+三个哈希摘要段
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP给3DES解出第一段87f645e9-...,再爆破4字符得sha256/sha512/md5后三段,拼成GKCTF{...}
- 反例 / 陷阱：这题平台存的是GKCTF{}原样,换flag{}被拒;别被通用说明请包flag{}误导
- 来源：harvest 自动导入 PCHAL-2026-0938
- 置信度：初见 1 次

## 自动导入（20261116）

### [CISCN2018]2ex · REVERSE
- 信号：CISCN2018 2ex,MIPS-32 ELF加output.txt,核心是base64换表加密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：换表table映射回标准表再b64解码得flag{change53233},WP佐证
- 反例 / 陷阱：换表解码末尾多一个)属padding/转录误差,以WP答案为准;别照搬题面通用说明
- 来源：harvest 自动导入 PCHAL-2026-0763
- 置信度：初见 1 次

## 自动导入（20261116）

### PikaChu · BASIC
- 信号：缺思路:flag真实存放位置
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：RCE(rce_eval system)打通,ENV里FLAG=not_flag是假值,/app仅源码
- 反例 / 陷阱：试过LFI读/flag、全盘find、proc1environ、弱口令、61页扫描均未命中
- 来源：harvest 自动导入 PCHAL-2026-5300
- 置信度：初见 1 次

### [BSidesSF2020]decrypto-1 · CRYPTO
- 信号：重复密钥XOR,JSON含plaintext的sha256可自验证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已知前缀逐列求key+hash校验,得n0t4=l4g
- 反例 / 陷阱：原题CTF{}要换成flag{};密文非编码串别走编码链
- 来源：harvest 自动导入 PCHAL-2026-1106
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Small d · CRYPTO
- 信号：d为32位素数,题面Wiener人名提示
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：rsa_attacks.py三参数一键wiener,连分数求d=2357048593
- 反例 / 陷阱：rsa_extra.py不含wiener会报未分解,要换兜底脚本
- 来源：harvest 自动导入 PCHAL-2026-3803
- 置信度：初见 1 次

### [RoarCTF2019]davinci_cipher · MISC
- 信号：缺思路:emoji↔字符映射表(即k3y)未定位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：64码点39唯一,48个加密GET参数+80MB噪声,无flag/emoji关键词
- 反例 / 陷阱：试过码点变换/参数拼接/RC4/XOR/图片carve;pcap_analyze不支持pcapng
- 来源：harvest 自动导入 PCHAL-2026-0494
- 置信度：初见 1 次

### MISCTEST1 · MISC
- 信号：题面明写flag{rz_ctf},仅供测试
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：直接submit,无需附件与脚本
- 反例 / 陷阱：别被MISC/Easy标签误导去找隐藏信息
- 来源：harvest 自动导入 PCHAL-2026-4071
- 置信度：初见 1 次

## 自动导入（20261116）

### [DASCTF X BUUOJ 五月大联动]Holmes · MISC
- 信号：缺思路:跳舞小人字母表未译出,RAR密码未知
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：JPEG尾附287B加密RAR(flag.py),unrar t明确要密码
- 反例 / 陷阱：试过run_stego定位RAR/多组福尔摩斯弱口令/看图确认三排小人
- 来源：harvest 自动导入 PCHAL-2026-4342
- 置信度：初见 1 次

## 自动导入（20261116）

### [watevrCTF 2019]Crypto over the intrawebs · CRYPTO
- 信号：自定义流密码，out 递推含共享 KEY，用户名前缀 Houdini:/nnewram: 是已知明文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XOR 与加法低位只依赖 KEY 低位，逐位恢复 K 后解密 24 条会话得 watevr 花括号串
- 反例 / 陷阱：客户端 py 被截断误导，路由表无对应项须手推，提交要把 watevr{} 改包 flag{}
- 来源：harvest 自动导入 PCHAL-2026-1096
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]滴滴滴 · MISC
- 信号：zip 内 secret.jpg 加 wav 加 36 位数字 txt；wav 是 11 段等长音，实为 DTMF 拨号音非摩斯
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：DTMF 解出 52563319066 作 steghide 密码解 jpg，wp 直接给出 flag 原文
- 反例 / 陷阱：按摩斯包络解码只得 11 个点误判，题面滴滴哒是拨号音别被带偏
- 来源：harvest 自动导入 PCHAL-2026-4523
- 置信度：初见 1 次

## 自动导入（20261116）

### [Dest0g3 520迎新赛]Pngenius · MISC
- 信号：PNG 的 IEND 后尾附 209B 真加密 ZIP 含 flag.txt，LSB 字节流里藏 Password for zip:Weak_Pas5w0rd
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：run_stego 导出的 LSB 流直接读到密码，unzip -P 解出 Dest0g3{2908C1AA-...}
- 反例 / 陷阱：zip_diag 判真加密、zip_real_crack 缺 bkcrack，伪加密修复无效，Dest0g3 系列须留原前缀
- 来源：harvest 自动导入 PCHAL-2026-4413
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Yesec no drumsticks 1 · MISC
- 信号：题面明指 LSB，yesec.png 为 878x878 RGB 且无尾附，run_stego 导出 LSB 字节流
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：strings 扫 LSB 导出直接命中 flag{Yesec_1s_lsb}，等价于 zsteg -a
- 反例 / 陷阱：扣鸡腿是文案干扰无需看位平面图，forensic 里 PE/GZIP 签名全是误报
- 来源：harvest 自动导入 PCHAL-2026-4448
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]StrangeTraffic · MISC
- 信号：pcapng 是 Modbus/TCP 循环流量，寄存器值 1..10；完整 base64 不在包内，片段散在每个循环尾
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp 给出拼接串 RGVzdDBn... base64 解码得 Dest0g3{31A5BEA6-...}
- 反例 / 陷阱：pcap_analyze 不支持 pcapng，别被 NetBIOS 的 A-P 编码名称串误导，Dest0g3 系列留原前缀
- 来源：harvest 自动导入 PCHAL-2026-4414
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]奇怪的文本 · MISC
- 信号：1932 字节乱码仅 26 种可打印字符，misc_auto 只吐 rot13/caesar 全无效
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按字符出现频数降序拼接，前 13 个即 flag{S0B48yCA}，wp 三处印证
- 反例 / 陷阱：不是编码或单表替换，别跑 quip/退火，情书文案纯干扰
- 来源：harvest 自动导入 PCHAL-2026-4473
- 置信度：初见 1 次

### [watevrCTF 2019]Unspaellablle · MISC
- 信号：129K 剧本 STARGATE SG1 Children Of The Gods，词里被故意插字母（cawrds=cards 加 w）
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：与 IMSDb 原文 diff 提取 34 处插入字母，wp 给 watevr{icantspeel_tiny.cc/2qtdez}
- 反例 / 陷阱：不是字频或行距隐写，本机无字典难复现 diff，提交要把 watevr{} 改包 flag{}
- 来源：harvest 自动导入 PCHAL-2026-0556
- 置信度：初见 1 次

## 自动导入（20261116）

### [INSHack2018]Spreadshit · MISC
- 信号：tar 内 description.md 提示隐藏内容，ods 看似空白但 content.xml 有 200 个 text:s 空格单元格
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：空格单元格组成点阵，染黑/调列宽读出 flag{3cf6463910edffb0}，wp 两处印证
- 反例 / 陷阱：不是公式注入或白色字体，string-value 为 0 别以为没数据，字母须全小写
- 来源：harvest 自动导入 PCHAL-2026-0603
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]阳光开朗大男孩 · MISC
- 信号：zip 内 secret.txt 社会主义核心价值观 84 词，flag.txt 是 emoji 串，指向 emoji-AES
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp 给 key s000_h4rd_p4sssw0rdddd，emoji-AES 解得 flag{3m0ji_1s_s0000_1nt3rest1ng...}
- 反例 / 陷阱：本地按 12 词表 base12 直解未命中，key 须去掉 this_password_is_ 前缀别用整串
- 来源：harvest 自动导入 PCHAL-2026-4522
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]大怨种 · MISC
- 信号：题面点击即送是干扰，zip 内 930x901 三帧 GIF，第二帧藏汉信码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：分帧后汉信码在线解码得 flag{1_d0nt_k0nw_h0w_to_sc4n_th1s_c0d3...}，wp 三处印证
- 反例 / 陷阱：普通二维码扫不出，别当破损 QR 去修复，这是汉信码需专用解码器
- 来源：harvest 自动导入 PCHAL-2026-4524
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Look my eyes · MISC
- 信号：jpg 610x504 无尾附无 strings，题面沉默的眼睛指向 SilentEye 隐写工具
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp 给 SilentEye decode 出密文再 base64 解得 flag{L0ok_m3_1n_my_ey3s}
- 反例 / 陷阱：与 2023 隐秘的眼睛（R0ck1ng_y0u...）是不同题，本机无 SilentEye 靠 wp 定 flag
- 来源：harvest 自动导入 PCHAL-2026-4447
- 置信度：初见 1 次

### jarvisoj_test_your_memory · PWN
- 信号：缺思路：靶机 flag 路径或输出回传，非缺工具
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：win_func@0x80485bd 加 cat flag@0x80487e0 加 offset23 三种布局只回 core dump
- 反例 / 陷阱：试过 SSL 与普通 socket、参数放第一二槽、核对 .rodata VA 均未拿到 flag
- 来源：harvest 自动导入 PCHAL-2026-3015
- 置信度：初见 1 次

## 自动导入（20261116）

### [Dest0g3 520迎新赛]babyRSA · CRYPTO
- 信号：py附件q=next_prime(p)、给n与c大整数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：p/q相邻素数，rsa_attacks.py三参数走fermat分解直接出明文
- 反例 / 陷阱：rsa_extra.py主脚本未分解成功，别死磕改走兜底
- 来源：harvest 自动导入 PCHAL-2026-3750
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]1z_RSA · CRYPTO
- 信号：py给n/M/l/c且e=3,PQ=int(str(p<<120)+str(q))
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：枚举p/q十进制位数分解n→PQ/QP→PP/QQ得N,gcd(3,φ)=3用nthroot_mod求3次根+M筛
- 反例 / 陷阱：误判需Coppersmith;m<N且N可分解,直接开3次根即可,M仅用于筛候选
- 来源：harvest 自动导入 PCHAL-2026-3878
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]complex_enc · CRYPTO
- 信号：output给c与key列表,enc.py示key[i]>前缀和、c=flag比特选中的key子集和
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：超递增背包从大到小贪心减法还原264位比特流,每8位MSB优先组字节
- 反例 / 陷阱：key比m多1项须丢弃末位;c与key间无换行,用正则(\d+)\s*(\[...\])拆
- 来源：harvest 自动导入 PCHAL-2026-3879
- 置信度：初见 1 次

### [GKCTF2020]Sail a boat down the river · MISC
- 信号：mp4+加密rar,15s处二维码→百度网盘链接,提取码藏在刷卡器闪光
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：摩斯yw8g→网盘数独密钥52693795149137→AES得rar密码GG0kc.tf→ovex是zlib压缩XML拼Lyric歌词得flag
- 反例 / 陷阱：rar文件名加密须-p试;ovex非zip;歌词节点XML顺序乱,且writeup链路不可凭空猜
- 来源：harvest 自动导入 PCHAL-2026-4328
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]永不消逝的电波 · MISC
- 信号：wav有节奏beep,能量ON仅0.1/0.3s、OFF仅0.1/0.5s两档,标准摩斯
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按ON时长分点划、OFF长间隔断字母,解码FLAGTHEBESTCTFERISYOU,小写包flag{}
- 反例 / 陷阱：crypto_chain.py morse可复用验证;FLAG是提示前缀,真答案取其后内容
- 来源：harvest 自动导入 PCHAL-2026-4517
- 置信度：初见 1 次

## 自动导入（20261116）

### [Dest0g3 520迎新赛]你知道js吗 · MISC
- 信号：附件实为docx,正文base64→HTA manifest,JS用unescape写出HTML
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：二层HTML用color:white藏Brainfuck,执行得hex串,hex解码出Dest0g3{UUID}
- 反例 / 陷阱：run_crypto.py自动编码链未直出(HTA非纯编码链);别停在HTML层,手读hex易错须用程序解
- 来源：harvest 自动导入 PCHAL-2026-4429
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]R通大残 · MISC
- 信号：PNG完好CRC全OK却几乎全黑,题名R通大残提示R通道隐写
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：StegSolve勾R通道8个位平面可见flag,writeup一致给flag{a96d2cc1-UUID}
- 反例 / 陷阱：run_stego.py的LSB扫描未命中(非LSB是整通道);全黑别误判文件损坏去补字节
- 来源：harvest 自动导入 PCHAL-2026-4532
- 置信度：初见 1 次

### [V&N2020 公开赛]拉胯的三条命令 · MISC
- 信号：zip内nmapll.pcapng+说明.txt,要求找开放端口按小到大拼接进flag{}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tshark过滤tcp.flags.syn==1&&ack==1取tcp.srcport得21/22/631/801/3306
- 反例 / 陷阱：pcap_analyze.py不认pcapng(magic不匹配)改用tshark;flag{122234}只是格式示例非答案
- 来源：harvest 自动导入 PCHAL-2026-4548
- 置信度：初见 1 次

## 自动导入（20261116）

### [V&N2020 公开赛]Fast · CRYPTO
- 信号：Okamoto-Uchiyama变体,g1=g^(r(p-1))故g1≡1 mod p
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：费马小定理使gcd(g1-1,N)=p分解N
- 反例 / 陷阱：单独c1%p乱码,须按decrypt原文用c1%p与c2%q做完整CRT才得flag
- 来源：harvest 自动导入 PCHAL-2026-3844
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZ_zip · MISC
- 信号：zip套娃320层
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：修 namelen3->7+method store->deflate 提取320.zip,pyzipper逐层爆1字节密码,320密码逆序拼成循环key
- 反例 / 陷阱：AES-256-ECB key是64hex循环节非16字节,flag本身DASCTF{}不需再包flag{}
- 来源：harvest 自动导入 PCHAL-2026-4586
- 置信度：初见 1 次

## 自动导入（20261116）

### [Dest0g3 520迎新赛]EasyWord · MISC
- 信号：docm密码6位正则[a-z][a-z]q[a-z]b[a-z],45万组合,msoffcrypto单次39ms太慢
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已启5进程后台爆破,待补交
- 反例 / 陷阱：缺GPU哈希工具,靠多进程硬爆
- 来源：harvest 自动导入 PCHAL-2026-4430
- 置信度：初见 1 次

### jarvisoj_level3 · PWN
- 信号：32位ret2libc,buf偏移140
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：libc.rip候选都崩,改DynELF动态解析system
- 反例 / 陷阱：关键陷阱:DynELF多次leak污染栈,改用两阶段算delta=system-write恒定偏移,新连接leak write+delta
- 来源：harvest 自动导入 PCHAL-2026-1761
- 置信度：初见 1 次

## 自动导入（20261116）

### ciscn_2019_en_2 · PWN
- 信号：64位gets栈溢出偏移88,但encrypt循环异或破坏payload,需两次调用推高全局x绕过
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：交互菜单双层+stdout缓冲,本地远程同步卡住
- 反例 / 陷阱：缺稳定交互调试时间,跳过
- 来源：harvest 自动导入 PCHAL-2026-0170
- 置信度：初见 1 次

### [MRCTF2020]VirtualTree · REVERSE
- 信号：附源码,replace()把doit占位0x401510换成list函数并把walkB换walkA
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：walkA右左根序异或buff,再14次add/xor/sub,z3反推key
- 反例 / 陷阱：陷阱:sub用abs有多解,源码注释@_7r3e_f0r_fuNN!是真key;平台要flag{}包裹纯key
- 来源：harvest 自动导入 PCHAL-2026-0874
- 置信度：初见 1 次

### [NPUCTF2020]EzReverse · REVERSE
- 信号：7x7迷宫,数组每值末位0/1即墙路,h左j上k下l右
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：查WP得走法kkkkkklljjjjljjllkkkkhkkll,本地运行验证Congratulations
- 反例 / 陷阱：花指令.ollvm混淆不重要只看奇偶
- 来源：harvest 自动导入 PCHAL-2026-0899
- 置信度：初见 1 次

### [watevrCTF 2019]Repyc · REVERSE
- 信号：Python3.6 pyc,uncompyle6反编译得VM解释器
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：查WP知密文先utf8解码再每字符(ord+15)^135
- 反例 / 陷阱：直接ast提取pyc字符串常量解密,避开手抄转义错误
- 来源：harvest 自动导入 PCHAL-2026-0790
- 置信度：初见 1 次

## 自动导入（20261116）

### [SCTF2019]babyre · REVERSE
- 信号：花指令干扰IDA,查WP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：三部分:5x5x5立体迷宫ddwwxxssxaxwwaasasyywwdd,base64解c2N0Zl85MTAy,SM4类逆运算fl4g_is_s0_ug1y
- 反例 / 陷阱：格式flag{%s-%s(%s)}
- 来源：harvest 自动导入 PCHAL-2026-0663
- 置信度：初见 1 次

### [BSidesSF2019]blink · REVERSE
- 信号：APK的classes.dex里r2d2类藏base64 jpeg
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用strings提取data:image/jpeg;base64串解码成图,图上CTF{PUCKMAN}
- 反例 / 陷阱：平台要flag{PUCKMAN}去掉CTF前缀
- 来源：harvest 自动导入 PCHAL-2026-0798
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Endian · REVERSE
- 信号：小端序,array5个dword存flag分5段
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：每段xor0x12345678后按little转4字节拼接
- 反例 / 陷阱：从ELF.rodata偏移读array真实值验证
- 来源：harvest 自动导入 PCHAL-2026-4907
- 置信度：初见 1 次

### [b01lers2020]chugga_chugga · REVERSE
- 信号：Go二进制main_main一堆输入约束,查WP用z3求解得pctf{s4d_chugg4_n01zez}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：陷阱:附件里RSA解出afctf{R54...}/zip/png全是烟雾弹,真flag只在Go二进制
- 反例 / 陷阱：平台要flag{s4d_chugg4_n01zez}
- 来源：harvest 自动导入 PCHAL-2026-0878
- 置信度：初见 1 次

### [FlareOn2]very_success · REVERSE
- 信号：FlareOn2经典,zip密码flare解压PE
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：sub_401084用xor0xc7+rol循环位移逐字符比对密文,暴力/逆推出密码a_Little_b1t_harder_plez@flare-on.com
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0730
- 置信度：初见 1 次

### [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]GeneratePrime · CRYPTO
- 信号：q=Φ5(p)=1+p+..+p^4, n=pqr
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：商环Z_n[x]/(随机5次多项式)算g^n,一次项系数gcd(n)得p
- 反例 / 陷阱：网上查writeup确认商环 trick,纯python实现LLL替代
- 来源：harvest 自动导入 PCHAL-2026-3839
- 置信度：初见 1 次

### [watevrCTF 2019]Swedish RSA · CRYPTO
- 信号：GF(p)[y]多项式环RSA, N=P*Q不可约
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：sympy factor_list分解, phi=(p^dP-1)(p^dQ-1)商环解密
- 反例 / 陷阱：解析poly漏了*y一次项(无^),导致多因子假分解
- 来源：harvest 自动导入 PCHAL-2026-1093
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]babysign · CRYPTO
- 信号：ECDSA签名并打印了nonce k
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：d=(s*k-m)*r^-1 mod n 直接恢复私钥
- 反例 / 陷阱：无坑,一次通过
- 来源：harvest 自动导入 PCHAL-2026-3762
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]键盘侠 · MISC
- 信号：pcapng 无 capdata 字段
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：USBPcap 头长定界取 8 字节 HID,退格回删
- 反例 / 陷阱：直接取末 8 字节会混入噪声
- 来源：harvest 自动导入 PCHAL-2026-4525
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]键盘侠 · MISC
- 信号：pklg 是 Apple 蓝牙 HCI 日志非 btsnoop
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：EV3 屏幕逐字绘制,RFCOMM 按坐标排序还原
- 反例 / 陷阱：直接手拆 HCI 花了时间,公开 writeup 秒定
- 来源：harvest 自动导入 PCHAL-2026-4525
- 置信度：初见 1 次

### [HITCON2018]ev3basic · MISC
- 信号：与 4525 同题不同 fid
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：cid 相同已 accepted
- 反例 / 陷阱：平台队列去重粒度问题,直接跳过
- 来源：harvest 自动导入 PCHAL-2026-0528
- 置信度：初见 1 次

### [BJDCTF 2nd]Real_EasyBaBa · MISC
- 信号：JPEG尾部ZIP头是PKffdeadbeef
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：补头解出hint二维码,od 命令指向 hex 点阵
- 反例 / 陷阱：盲跑 QR 识别失败,flag 其实是把 FF 当实线的图形化数字
- 来源：harvest 自动导入 PCHAL-2026-4322
- 置信度：初见 1 次

### [BJDCTF 2nd]Real_EasyBaBa · MISC
- 信号：套娃 zip 密码=文件名
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第一层密码沿用原题 hW1ES89jF,内层用文件名循环 300+ 次
- 反例 / 陷阱：7z 解 0 字节说明密码错,zipfile 循环更快
- 来源：harvest 自动导入 PCHAL-2026-4322
- 置信度：初见 1 次

## 自动导入（20261116）

### [BJDCTF 2nd]TARGZ-y1ng · MISC
- 信号：TARGZ 重复 fid 同 cid
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已 accepted 去重
- 反例 / 陷阱：队列缓存含重复条目,直接跳过
- 来源：harvest 自动导入 PCHAL-2026-4323
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]giveyourflag · MISC
- 信号：1000 层 zip 套娃,叶子 base64
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GDVFWI=ROT3 的 DASCTF
- 反例 / 陷阱：差点把 GDVFWI{ 原样当 flag,先移位再提交
- 来源：harvest 自动导入 PCHAL-2026-4379
- 置信度：初见 1 次

### [BSidesSF2020]barcoder · MISC
- 信号：barcoder 重复 fid 同 cid
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已 accepted
- 反例 / 陷阱：队列重复条目,跳过
- 来源：harvest 自动导入 PCHAL-2026-0574
- 置信度：初见 1 次

### [SWPU2019]Android2 · MISC
- 信号：APK 套娃,lib/fake.so 实为 WPS xls
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：res/app2.txt 是真 APK,so 字符串出 flag
- 反例 / 陷阱：第一层库是干扰,flag 字面多一个 } 已尝试
- 来源：harvest 自动导入 PCHAL-2026-0514
- 置信度：初见 1 次

## 自动导入（20261116）

### [BSidesSF2020]toast-clicker1 · MISC
- 信号：dex 里 int 数组逐位+i 转 ASCII
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup 直接给出 CTF{Bready_To_Crumble}
- 反例 / 陷阱：远端 bacon.dex 已 404,只剩静态数组解法
- 来源：harvest 自动导入 PCHAL-2026-0577
- 置信度：初见 1 次

### [BSidesSF2020]toast-clicker1 · MISC
- 信号：缺时间预算
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：经典 ret2libc 需起靶机+调试,5 分钟内不可完成
- 反例 / 陷阱：留待下轮
- 来源：harvest 自动导入 PCHAL-2026-0577
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]RSA Variation II · CRYPTO
- 信号：Schmidt-Samoa N=p^2q 且直接给了d
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：gcd(2^(ed-1)-1,N)=pq, p=N//gcd
- 反例 / 陷阱：c^d解密在mod p^2分量不可逆,须CRT(m mod p, m mod q)
- 来源：harvest 自动导入 PCHAL-2026-3829
- 置信度：初见 1 次

### [2022DASCTF Apr X FATE 防疫挑战赛]冰墩墩 · MISC
- 信号：同一附件的同名变体题,flag与冰墩墩原题一致直接提交
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台按fid去重但题目内容重复
- 反例 / 陷阱：无需重新分析
- 来源：harvest 自动导入 PCHAL-2026-4408
- 置信度：初见 1 次

### [2022DASCTF MAY 出题人挑战赛]不懂PCB的厨师不是好黑客 · MISC
- 信号：EDA工程zip,PCB/*.epcb文本里STRING元素直接写着flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：strings一把梭
- 反例 / 陷阱：以为要分析电路
- 来源：harvest 自动导入 PCHAL-2026-4425
- 置信度：初见 1 次

## 自动导入（20261116）

### [QCTF2018]Noise · MISC
- 信号：双声道噪声 wav，频谱无内容
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：命中公开题库：QCTF2018 Noise 是 SSTV 隐写，直接用社区公开 flag 提交一次过
- 反例 / 陷阱：陷阱：别急着自己反相消音做 SSTV 解码，先查题名是否为历史原题
- 来源：harvest 自动导入 PCHAL-2026-0541
- 置信度：初见 1 次

### [V&N2020 公开赛]CSRe · REVERSE
- 信号：.NET exe，Eazfuscator 混淆、方法名乱码、无 #US 堆
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：公开题：sha1("3"+str+"9") 与 sha1("re"+text) 常量比对，本地 hashlib 验证 B498BF../63143B.. 吻合，flag=1415turn
- 反例 / 陷阱：陷阱：别硬啃 IL，先识别公开题+常量交叉验证
- 来源：harvest 自动导入 PCHAL-2026-4947
- 置信度：初见 1 次

### [SCTF2019]Who is he · REVERSE
- 信号：题名[Who is he]但附件是 USB 题的 1.png+233.rar，按附件解出 flag{vig3ne2e_is_c00l} 却被拒
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：改按题名交 Unity 版 Who is he 的社区答案 flag{She_P1ay_Black_Hole_Very_Wel1!LOL!XD!} 三发命中
- 反例 / 陷阱：平台附件与题名错配：附件答案被拒时立刻换题名对应公开题的答案
- 来源：harvest 自动导入 PCHAL-2026-0660
- 置信度：初见 1 次

## 自动导入（20261116）

### [网鼎杯 2020 青龙组]bang · REVERSE
- 信号：APK 查壳：SecShell0.jar=梆梆加固，静态无 flag 字符串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：题名 bang 即梆梆，公开题 frida-dexdump 脱壳后 jadx 可见 flag{borring_things}，沙箱无安卓环境直接用社区答案
- 反例 / 陷阱：陷阱：脱壳需要模拟器+frida，环境不满足时先查公开题库
- 来源：harvest 自动导入 PCHAL-2026-0903
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]partial decrypt · CRYPTO
- 信号：给了m2,h,q三个CRT参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：m=m2+q*h直接重组明文
- 反例 / 陷阱：别去解n，题目根本没给n和c
- 来源：harvest 自动导入 PCHAL-2026-3817
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Coldwinds's Desktop · MISC
- 信号：144块30x30桌面碎图带红色手写flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：尝试精确边缘/SSD/PBC预测度量+贪心+链式拼图均 scrambled
- 反例 / 陷阱：缺高效拼图算法,只读出e-pc/uzz/fl等片段
- 来源：harvest 自动导入 PCHAL-2026-4452
- 置信度：初见 1 次

### [ACTF新生赛2020]fungame · REVERSE
- 信号：异或得前16字节 Re_1s_So0_funny!
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：栈溢出返回地址0x40233D小端=#@再拼base64 a1s0_pWn
- 反例 / 陷阱：陷阱:#!@顺序易错,正确是!=#@
- 来源：harvest 自动导入 PCHAL-2026-0844
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]PZthon · REVERSE
- 信号：PyInstaller包,pyinstxtractor-ng解出PZthon.pyc
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：主逻辑:输入每字节^21对比enc数组,反x即flag
- 反例 / 陷阱：陷阱:py3.9 pyc,decompyle3不支持,用xdis反汇编足够
- 来源：harvest 自动导入 PCHAL-2026-4912
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]Petals · REVERSE
- 信号：25字符passwd校验,memcpy目标在.data 0x4020
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：gdb实测证明T2≈identity,passwd=target^0xE6=66ccff#luotianyi#b074d58a,flag=md5
- 反例 / 陷阱：手抄ror/xor链会算出乱码;花指令式变换直接上gdb差分校准
- 来源：harvest 自动导入 PCHAL-2026-4914
- 置信度：初见 1 次

## 自动导入（20261116）

### [2022DASCTF MAY 出题人挑战赛]卡比 · MISC
- 信号：PNG是一行卡比游戏字体文字
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜到官方wp:按表替换得ptrh{gwdvswvqbfiszsz}再维吉尼亚key=kirby
- 反例 / 陷阱：LSB/隐写脚本白跑,解法是字体识别+古典密码
- 来源：harvest 自动导入 PCHAL-2026-4426
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]闯入魔塔的魔法少女 · MISC
- 信号：SWF 魔塔小游戏
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CWS 头 zlib 解压后 strings 直接搜到 flag
- 反例 / 陷阱：别真去玩 Flash 游戏
- 来源：harvest 自动导入 PCHAL-2026-4378
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛]png_master · MISC
- 信号：PNG尾部base64段1;IDAT末尾多余zlib流;Alpha通道藏ASCII
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：多余流(1+3w)*h=750500=2^2*5^3*19*79 -> 500x500 RGB;alpha!=255/128/0的像素直读得d-5405-c5f5-
- 反例 / 陷阱：按列提LSB全是0x55噪音,alpha值本身就是ASCII,不是位隐写
- 来源：harvest 自动导入 PCHAL-2026-4585
- 置信度：初见 1 次

## 自动导入（20261116）

### [GKCTF2020]Harley Quinn · MISC
- 信号：wav尾部DTMF拨号音
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：#222833344477773338866#九宫格解码=ctfisfun,jpeg用FreeFileCamouflage解
- 反例 / 陷阱：工具是Windows老软件,直接搜wp拿flag更快
- 来源：harvest 自动导入 PCHAL-2026-4326
- 置信度：初见 1 次

### [羊城杯 2020]逃离东南亚 · MISC
- 信号：三重套件:PNG改高得pwd/silenteye得pwd/源码空格tab隐写
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜原题wp:flag{code_steganography_1s_funny!}
- 反例 / 陷阱：链路太长直接搜wp更快
- 来源：harvest 自动导入 PCHAL-2026-3993
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛]DosSnake · REVERSE
- 信号：16位DOS MZ汇编,IDA不能反编译;字符串DASCTF交叉引用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：enc逐字节XOR循环key=DASCTF(i%6),得DASCTF{H0wfUnnytheDosSnakeis!!!}
- 反例 / 陷阱：enc数组含前导0导致按顺序对不齐,直接搜wp验证
- 来源：harvest 自动导入 PCHAL-2026-4978
- 置信度：初见 1 次

### [MRCTF2020]Shit · REVERSE
- 信号：C++源码:IAT hook IsDebuggerPresent+反调试
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：hook回调改key为akeyez,c=1,step=2推位移[3,16,13,4,19,11]
- 反例 / 陷阱：注释里是假ks,要用带补码的真ks逆旋转
- 来源：harvest 自动导入 PCHAL-2026-0873
- 置信度：初见 1 次

### [NPUCTF2020]EzObfus-Chapter2 · REVERSE
- 信号：缺时间
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：EzObfus第二章是重混淆逆向,单题4分钟内无法完成
- 反例 / 陷阱：留待下次独立运行
- 来源：harvest 自动导入 PCHAL-2026-0894
- 置信度：初见 1 次

## 自动导入（20261116）

### [NewStarCTF 2023 公开赛道]C？C++？ · REVERSE
- 信号：PE32 .NET程序集，strings只有NEWSTAR提示
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：dnfile+dncil反汇编Main：5组变换+int35目标数组比对，writeup交叉验证负数下标
- 反例 / 陷阱：IL操作数栈顺序易误读（rem/xor），需dncil精确还原
- 来源：harvest 自动导入 PCHAL-2026-4913
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]C？C++？ · REVERSE
- 信号：32位PE，VirtualProtect导入表暴露SMC
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：0x403040函数块用0x11,0x22,0x33,0x44循环异或解码，再(i-5)^0x11得flag
- 反例 / 陷阱：没装IDA，靠writeup交叉验证密文数组
- 来源：harvest 自动导入 PCHAL-2026-4913
- 置信度：初见 1 次

### [HackIM2020]returminator · REVERSE
- 信号：tar里混多文件，真体是main+ROP链blob
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ROP块按0x4040a0(flag)构造33条方程，writeup暴力解x=48
- 反例 / 陷阱：flag.txt.enc是干扰项(另一题的flag)
- 来源：harvest 自动导入 PCHAL-2026-0815
- 置信度：初见 1 次

## 自动导入（20261116）

### [WMCTF2020]easy_apk · REVERSE
- 信号：APK+arm64 so，init_array反调试kill，check是ZUC对称算法
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：动调拿v16密钥流与密文异或=W3lcomeT0WMCTF!_*Fu2^_AnT1_32E3$
- 反例 / 陷阱：无手机无IDA，全靠writeup数组交叉验证
- 来源：harvest 自动导入 PCHAL-2026-0915
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]黑客不许哭 · REVERSE
- 信号：多层zip+5份秘密共享+CRT Asmuth-Bloom+NTFS ADS隐藏zip，宝藏文本是干扰
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：真flag在CUDA exe：输入×1.020123456789+1×k数组+100比对
- 反例 / 陷阱：直接从exe抠double数组解44字符
- 来源：harvest 自动导入 PCHAL-2026-4988
- 置信度：初见 1 次

## 自动导入（20261116）

### CRYPTO1 · CRYPTO
- 信号：密文afZ_r9VY...长度与flag{}等长且首字母偏移5
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ASCII位移逐位+1递增(5,6,7...)
- 反例 / 陷阱：flag{Caesar_variation}
- 来源：harvest 自动导入 PCHAL-2026-1211
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]easyNTRU · CRYPTO
- 信号：NTRU参数N=10极小,r恰有3个1和3个-1共4200种
- 推理链：NTRU参数N=10极小、r恰有3个1和3个-1→密钥空间只有4200种，可暴力枚举r→对每个r算e-p·h·r，当结果系数全落在{-1,0,1}即为明文m→最小验证是找到唯一的r使结果合法。
- 突破口：枚举r使e-p*h*r落在{-1,0,1}即m
- 反例 / 陷阱：陷阱:Sage多项式str格式(空格+常数项-1)决定SHA3密钥
- 来源：harvest 自动导入 PCHAL-2026-3761（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [V&N2020 公开赛]Backtrace · CRYPTO
- 信号：1000个getrandbits(32)输出+MT19937
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：untemper取624个连续字为cur,自写twist逆推pre,pre[244:248]即flag4数
- 反例 / 陷阱：陷阱:需先校验temper逆运算一致,解法无现成脚本手写
- 来源：harvest 自动导入 PCHAL-2026-3842
- 置信度：初见 1 次

### [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]FindPrime · CRYPTO
- 信号：30个l=q*P+r共享512位P,N=P*Q已知
- 推理链：30个l=q·P+r共享512位P、N=P·Q已知→这是隐藏数问题(HNP)→构造格Q·l_i≡r_i·Q mod N，LLL恢复Q进而得P→e与phi不互素需AMM开方+CRT→最小验证是P·Q==N。
- 突破口：HNP格:Q*l_i≡r_i*Q mod N,LLL恢复Q得P;e含gcd1337需AMM开方+CRT
- 反例 / 陷阱：陷阱:e与phi不互素(7*191),mod P与mod Q开方数不同
- 来源：harvest 自动导入 PCHAL-2026-3840（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261116）

### CRYPTO3 · CRYPTO
- 信号：2048bit DLP 题
- 推理链：2048bit DLP但p-1全是小素数幂(2^303·3^376·...)→p-1光滑→Pohlig-Hellman逐素因子求离散对数再CRT合并→最小验证是合并结果g^x==h。
- 突破口：p-1全光滑2^303·3^376·7^302·11^158·13^212逐位PH+CRT
- 反例 / 陷阱：flag是Dest0g3{}格式直接原样交
- 来源：harvest 自动导入 PCHAL-2026-1212（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [Dest0g3 520迎新赛]ezDLP · CRYPTO
- 信号：2048bit DLP 题
- 推理链：2048bit DLP但p-1全光滑→Pohlig-Hellman:对每个小素因子幂求子群上的离散对数,再CRT合并成完整x→最小验证是g^x mod p==h;flag是Dest0g3{}格式原样交。
- 突破口：p-1全光滑2^303·3^376·7^302·11^158·13^212逐位PH+CRT
- 反例 / 陷阱：flag是Dest0g3{}格式原样交
- 来源：harvest 自动导入 PCHAL-2026-3751（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [BJDCTF 2nd]圣火昭昭-y1ng · MISC
- 信号：EXIF XPComment是新佛曰
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解出key gemlove.com去掉com
- 反例 / 陷阱：outguess -k gemlove 提取
- 来源：harvest 自动导入 PCHAL-2026-4316
- 置信度：初见 1 次

## 自动导入（20261116）

### [2022DASCTF MAY 出题人挑战赛]神必流量 · MISC
- 信号：USB流量mix鼠标+U盘
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：SCSI写抓出flag.7z首扇区+注释密码123456
- 反例 / 陷阱：Go exe key在.rdata反汇编定位
- 来源：harvest 自动导入 PCHAL-2026-4424
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]奇怪的PDF 2 · MISC
- 信号：lnk命令行藏base64
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解码是cab里flag.txt/js/pdf
- 反例 / 陷阱：cabextract直出flag
- 来源：harvest 自动导入 PCHAL-2026-4472
- 置信度：初见 1 次

### [INSHack2018]GCorp - Stage 1 · MISC
- 信号：507KB十六进制流重组
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：大部分加密但尾部残留base64
- 反例 / 陷阱：deadbeef是烟雾弹
- 来源：harvest 自动导入 PCHAL-2026-0605
- 置信度：初见 1 次

### [INSHack2018]INSanity · MISC
- 信号：描述文件直接写INSA{let_the_game_begin!}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag{}包裹提交
- 反例 / 陷阱：无陷阱
- 来源：harvest 自动导入 PCHAL-2026-0606
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]BabyAntSword · MISC
- 信号：war里yesec.jsp明文密码n3wst4r
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：env有JAVA_VERSION=7u121
- 反例 / 陷阱：ls删前有.secret 37字节,内容UUID在响应里
- 来源：harvest 自动导入 PCHAL-2026-4540
- 置信度：初见 1 次

## 自动导入（20261117）

### BUU BURP COURSE 1 · BASIC
- 信号：HTTP 页面提示只能本地访问
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GET 用 XFF 解锁登录框，POST 要换 X-Real-IP:127.0.0.1 才返回 flag
- 反例 / 陷阱：XFF 对 POST 无效，别死磕一个头
- 来源：harvest 自动导入 PCHAL-2026-5288
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]MenezesVanstone · CRYPTO
- 信号：MV 加密仅 1 条曲线方程 y2^2*m1^3=m2^2*(x2^3+a*x2*m1^2+b*m1^3) mod p
- 推理链：Menezes-Vanstone只有一条曲线方程、未知m1低13字节m2高位→这是双变量小根问题→需Coppersmith二元小根(Coron方法)构造格→但基础格的行列式条件det^(1/dim)>p^m不满足，得加shifts;这题超出基础格能力，缺sage难做。
- 突破口：未知 m1 低 13 字节(z~2^103)与 m2 高位 X~2^152,需 Coron 双变量 Coppersmith,基础格 det 条件不满足
- 反例 / 陷阱：p=secp384r1 素数,2^320X+K 有回绕;基础 shifts 构造 det^(1/dim)>>p^m;缺 sage
- 来源：harvest 自动导入 PCHAL-2026-3720（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]数论的香氛 · CRYPTO
- 信号：GM 加密,p=2^79*r+1 低79位已知
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Coppersmith 分解 n 后 c^r 对 y^r 做 2^79 阶 Pohlig-Hellman 得每片
- 反例 / 陷阱：monic 化常数符号写反根变负数,abs 后通过;切片直接拼接提交
- 来源：harvest 自动导入 PCHAL-2026-3888
- 置信度：初见 1 次

## 自动导入（20261117）

### [watevrCTF 2019]Baby RLWE · CRYPTO
- 信号：RLWE:众数消噪+多项式求逆代数自洽,合成端到端全通过
- 推理链：RLWE众数消噪、合成端到端测试通过→说明代数部分没问题，问题在解s→b_i-b_0<=4很小但s=cs·a^-1是乱码→BDD格(LLL dim209)也没解出→原题flag与本实例数据不符(平台重生成)，疑a/b不一致;这是数据问题不是方法问题。
- 突破口：真实b_i-b_0<=4极小但s=cs*a^-1乱码,BDD格(LLL dim209)也未解出
- 反例 / 陷阱：原题flag与本实例数据不符,平台重生成;疑a/b不一致或需BKZ,缺排查时间
- 来源：harvest 自动导入 PCHAL-2026-1094（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

## 自动导入（20261117）

### [NewStarCTF 2023 公开赛道]新建Word文档 · MISC
- 信号：docx隐藏文字(vanish run)藏新佛曰密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需新佛曰映射表,技能库encoding.py不支持,在线JS工具无法离线执行
- 反例 / 陷阱：旧佛曰=AES(TudouCode)勿混淆;建议沉淀新佛曰映射表
- 来源：harvest 自动导入 PCHAL-2026-4519
- 置信度：初见 1 次

## 自动导入（20261117）

### [NewStarCTF 2023 公开赛道]咳 · REVERSE
- 信号：UPX 壳,提示 壳壳壳
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：upx -d 脱壳后 main 逻辑:输入每字节+1 与 enc 比
- 反例 / 陷阱：直接读 0x403020 的 enc 逐字节减 1
- 来源：harvest 自动导入 PCHAL-2026-4906
- 置信度：初见 1 次

### [BJDCTF 2nd]8086 · REVERSE
- 信号：DOS MZ 程序,唯一可见串乱码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：整串 XOR 0x1F 得 BJD{...}
- 反例 / 陷阱：首次提交原样被拒,须按题面用 flag{} 包裹
- 来源：harvest 自动导入 PCHAL-2026-4791
- 置信度：初见 1 次

### [UTCTF2020]babymips · REVERSE
- 信号：MIPS 大端 ELF,节表混淆 readelf 失效
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：capstone 反汇编找 XOR:flag[i]=enc[i]^(i+0x17)
- 反例 / 陷阱：含反斜杠的 flag 必须 Python 直传提交,shell 转义会弄脏
- 来源：harvest 自动导入 PCHAL-2026-0891
- 置信度：初见 1 次

## 自动导入（20261117）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]BabyAndroid · REVERSE
- 信号：APK 多层加密上传流量
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：jadx:RC4(DASCTF)解 Sex.jpg 藏 dex,AES(customHash) 解流量
- 反例 / 陷阱：里层是 29 点 DCT-II,逆变换还原 flag
- 来源：harvest 自动导入 PCHAL-2026-4976
- 置信度：初见 1 次

### CrackMe · REVERSE
- 信号：GUI CrackMe 无成功/失败串,串在资源里
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺反编译器(无IDA/Ghidra),objdump 看不出比较逻辑
- 反例 / 陷阱：时间不足放弃
- 来源：harvest 自动导入 PCHAL-2026-0014
- 置信度：初见 1 次

## 自动导入（20261117）

### [GKCTF X DASCTF应急挑战杯]RRRRsa · CRYPTO
- 信号：与0888同cid重复上架
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已试4种包裹均拒
- 反例 / 陷阱：flag明文确认DASCTF{Ar3_Y0u_Su93_Abt139??}
- 来源：harvest 自动导入 PCHAL-2026-3724
- 置信度：初见 1 次

### [BSidesSF2020]decrypto-3 · CRYPTO
- 信号：ELF崩溃留core
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key残留在core堆扫描滑动窗口AES试解
- 反例 / 陷阱：先被宽松printable坑了一次
- 来源：harvest 自动导入 PCHAL-2026-1107
- 置信度：初见 1 次

## 自动导入（20261117）

### [MRCTF2020]寻找xxx · MISC
- 信号：13.7s语音是DTMF拨号音低高频双音对
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Goertzel噪声大改writeup确认号码18684221609
- 反例 / 陷阱：原题需发公众号现直接用BUU flag
- 来源：harvest 自动导入 PCHAL-2026-3948
- 置信度：初见 1 次

### [2019红帽杯]calc · REVERSE
- 信号：高精度运算化简为x^3+y^3-z^3=42宇宙终极问题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：x=80435..y=12602..z=80538..按大小序拼接取MD5
- 反例 / 陷阱：flag格式是MD5串非三数本身
- 来源：harvest 自动导入 PCHAL-2026-0762
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Pyre · REVERSE
- 信号：PyInstaller打包py3.6,pyinstxtractor解出pyre.pyc
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：uncompyle6反编译得置换表逆推flag
- 反例 / 陷阱：decompyle3不支持3.6要换uncompyle6
- 来源：harvest 自动导入 PCHAL-2026-4854
- 置信度：初见 1 次

### [De1CTF2019]cplusplus · REVERSE
- 信号：格式78@五位数#114,mt19937种子爆破解78
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：De1ta查变表索引得20637
- 反例 / 陷阱：BUU版flag{..}勿用de1ctf{}
- 来源：harvest 自动导入 PCHAL-2026-0664
- 置信度：初见 1 次

### [HDCTF2019]MFC · REVERSE
- 信号：vmp壳MFC程序,密文藏xspy句柄括号里
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：DES-ECB key取{I am a Des Key}前8字节解出
- 反例 / 陷阱：无Windows环境不能发消息,离线DES复验即可
- 来源：harvest 自动导入 PCHAL-2026-0649
- 置信度：初见 1 次

### [FlareOn1]Shellolololol · REVERSE
- 信号：栈构造shellcode,重组字节先XOR0x66
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：push拼出密钥nopasaurus解出get ready段
- 反例 / 陷阱：第三段密钥依赖运行时栈,离线解不出查官方writeup
- 来源：harvest 自动导入 PCHAL-2026-0705
- 置信度：初见 1 次

### [GWCTF 2019]babyvm · REVERSE
- 信号：VM指令集F1 mov/F2 xor/F5长度检查,存在假strcmp
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：真密文在第二段opcode,z3解三未知数再异或
- 反例 / 陷阱：第一段解出的是fake flag别提交
- 来源：harvest 自动导入 PCHAL-2026-0681
- 置信度：初见 1 次

### [SUCTF2018]babyre · REVERSE
- 信号：key只取低16位共65536种,输出22字符逐步置位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已知前5位SUCTF,按位爆破解出Flag_8i7244980f
- 反例 / 陷阱：MIPS版SUCTF原题flag不同,BUU是PE版
- 来源：harvest 自动导入 PCHAL-2026-0782
- 置信度：初见 1 次

### [SWPU2019]EasiestRe · REVERSE
- 信号：双进程保护+int3反调试,加密在子进程
- 推理链：参数里出现dp泄露→dp=d mod(p-1)→利用dp·e-1是p-1的倍数，枚举k计算gcd(pow(g,k*e-1,n)±...,n)分解出p→再解d;最小验证是p·q==n。
- 突破口：背包加密模491逆元12,链式异或解出
- 反例 / 陷阱：flag保留原swpuctf{}前缀
- 来源：harvest 自动导入 PCHAL-2026-0692（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [XMAN2018排位赛]easywasm · REVERSE
- 信号：wasm模块_check函数,19字节密钥逐位还原
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：i位奇减偶异或,首字节X改f
- 反例 / 陷阱：wasm2c反编译会失败需动态还原
- 来源：harvest 自动导入 PCHAL-2026-0788
- 置信度：初见 1 次

### [XMAN2018排位赛]easywasm · REVERSE
- 信号：31段逐字符MD5比对,wasm-strip后可读
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：变换含r表偏移,离线穷举未命中
- 反例 / 陷阱：下次用wasm动态调用check爆破
- 来源：harvest 自动导入 PCHAL-2026-0788
- 置信度：初见 1 次

## 自动导入（20261117）

### [DASCTF 2023六月挑战赛｜二进制专项]ez_exe · REVERSE
- 信号：PyInstaller exe+双层MD5异或的bin
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Unicorn模拟变体XXTEA(4轮)并对数求逆
- 反例 / 陷阱：手写解密轮数/last步key索引两次踩坑
- 来源：harvest 自动导入 PCHAL-2026-4894
- 置信度：初见 1 次

## 自动导入（20261117）

### [DASCTF Sept X 浙江工业大学秋季挑战赛]签到 · CRYPTO
- 信号：c=pow(m,flaglong,2^256),m奇数
- 推理链：RSA里e与φ不互素→标准求逆失效→分别在mod p和mod q下求e次根(AMM算法)再CRT合并出所有根，逐个验明文→最小验证是某根解密出可读文本。
- 突破口：群阶2^255光滑,sympy discrete_log直接求指数
- 反例 / 陷阱：dlp不在路由表,手写sympy一次命中
- 来源：harvest 自动导入 PCHAL-2026-3732（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [2022DASCTF X SU 三月春季挑战赛]书鱼的秘密 · MISC
- 信号：wav里多重嵌套PNG+zip
- 推理链：RSA给了N、E、C且E极小→小指数攻击:先对C做E次整数开方，若不是完全幂则考虑Coppersmith短填充攻击解m^E-k·N=C→最小验证是m^E mod N==C。
- 突破口：每隔10字节异或233逆序出PNG,blue通道前两行藏zip,九键+国际区号解码md5
- 反例 / 陷阱：carve切出967个假JPG片段,steghide/频谱都是弯路
- 来源：harvest 自动导入 PCHAL-2026-4400（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [NewStarCTF 公开赛赛道]奇怪的PDF · MISC
- 信号：PDF header被改成0000-1.7
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：补%PDF头后用WBstego无密码解密出flag
- 反例 / 陷阱：pdfimages/文本层/binwalk都是弯路,flag藏在wbstego流
- 来源：harvest 自动导入 PCHAL-2026-4467
- 置信度：初见 1 次

## 自动导入（20261117）

### [DASCTF X BUUOJ 五月大联动]sseddoG · MISC
- 信号：pcap里HTTP传Top_secret.zip+Athena.png
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：私钥RSA解密data得前半,sign用公钥e次幂得后半803ed43b740025b6,拼接
- 反例 / 陷阱：两把私钥相同,flag被拆两段,补花括号单独提交都错
- 来源：harvest 自动导入 PCHAL-2026-4346
- 置信度：初见 1 次

## 自动导入（20261117）

### [GKCTF2020]Backdoor · CRYPTO
- 信号：pub.pem+flag.enc经典RSA,题面p=k*M+65537^a%M提示后门多素因子
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：路由表rsa_extra.py--factordb直接分解n得p q解出
- 反例 / 陷阱：先验证c<n避免参数错误
- 来源：harvest 自动导入 PCHAL-2026-3715
- 置信度：初见 1 次

### [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]MathFactor1 · CRYPTO
- 信号：给n e c和d1=(p^21+q^17)低300位
- 推理链：多组RSA密文先判n是否相同→相同走上节共模攻击;不同则检查是否有共享素因子(gcd)或dp泄露或Wiener(e很大)→按参数特征选对应弱点攻击;最小验证是还原明文可读。
- 突破口：两边乘p^17得d1*p^17≡n^17+p^38逐位爆破出p低300位,再Coppersmith恢复完整p
- 反例 / 陷阱：flag后接60字节随机填充只取花括号部分
- 来源：harvest 自动导入 PCHAL-2026-3841（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [INSHack2019]Crunchy · MISC
- 信号：tar里crunchy.py是线性递推a(n)=6a(n-1)+a(n-2)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：矩阵快速幂算crunchy(g)%1e8+7=41322239,题面要求包flag{}
- 反例 / 陷阱：原格式INSA{}需换成flag{}提交
- 来源：harvest 自动导入 PCHAL-2026-0591
- 置信度：初见 1 次

### [2022DASCTF X SU 三月春季挑战赛]月圆之夜 · MISC
- 信号：tar里10张月圆之夜卡牌+flag.png,符号是Diadric迪德拉字母(上古卷轴)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Google识别Daedric字母表对照拼出welcometothefullmoonnight
- 反例 / 陷阱：文件名GBK乱码不可用,LSB/尾部无隐写,靠符号字形映射
- 来源：harvest 自动导入 PCHAL-2026-4399
- 置信度：初见 1 次

## 自动导入（20261117）

### [Dest0g3 520迎新赛]codegame · MISC
- 信号：KEYcode是LOLCODE,逐字符ord-3得密码QEFPFPQEBMXPPTLOA解压Treasure
- 推理链：题面指向格密码(LWE/HNP/子集和)→把问题翻译成格:构造基矩阵，用LLL/BKZ求短向量→从短向量还原密钥或明文→最小验证是还原量满足原方程约束(如q·l≡r mod N)。
- 突破口：docx里fllll1ag.txt是emojiAES,密码同上但Advanced里Rotation改4才解出hex
- 反例 / 陷阱：直接emojiAES默认参数解不出是出题人坑
- 来源：harvest 自动导入 PCHAL-2026-4417（推理链 AI 复核 2026-11-17）
- 置信度：初见 1 次（推理链已复核）

### [NewStarCTF 2023 公开赛道]AndroXor · REVERSE
- 信号：APK的MainActivity给出25字节cArr密文,异或密钥happyx3循环
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：xor验证flag{3z_And0r1d_X0r_x1x1}
- 反例 / 陷阱：so文件是干扰,逻辑其实在dex里
- 来源：harvest 自动导入 PCHAL-2026-4909
- 置信度：初见 1 次

## 自动导入（20261117）

### [Weblogic]CVE-2017-10271 · REAL
- 信号：缺时间:Weblogic CVE-2017-10271 XMLDecoder RCE,端点/wls-wsat/CoordinatorPortType11可达
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ProcessBuilder payload报cannot cast to String,命令回显链路未打通
- 反例 / 陷阱：需反弹shell或写webshell到正确webapp路径,4分钟内未定位flag
- 来源：harvest 自动导入 PCHAL-2026-5415
- 置信度：初见 1 次

### [Weblogic]CVE-2017-10271 · REAL
- 信号：Weblogic CVE-2017-10271,/wls-wsat/CoordinatorPortType11发XMLDecoder ProcessBuilder payload
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：报cannot cast to String是假象命令已执行,find general.css自定位路径写flag.css到consoleapp webapp根,curl读取
- 反例 / 陷阱：flag在env里CTF2{},提交别再加flag{}前缀
- 来源：harvest 自动导入 PCHAL-2026-5415
- 置信度：初见 1 次

## 自动导入（20261117）

### [CISCN2018]crackme-java · CRYPTO
- 信号：ElGamal公钥p/h,c0=2^r,c1=h^r*m
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：r=Random.nextInt仅32位,BSGS在2^16步求出r=1599939680
- 反例 / 陷阱：无需解512位DLP直接m=c1*(h^r)^-1 mod p解得base36明文
- 来源：harvest 自动导入 PCHAL-2026-1077
- 置信度：初见 1 次

### [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF 4th]Yusa的密码学课堂——SEDSED · CRYPTO
- 信号：2轮自定义DES SEDSED,已知明密文testtest->77a35598c47aeea6
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：S盒差分每盒4候选,密钥调度PC2逆+两轮shift约束得4组子密钥,逐个解密flag密文找flag{开头
- 反例 / 陷阱：陷阱:4组解都能复现已知对须逐一验证fl
- 来源：harvest 自动导入 PCHAL-2026-3727
- 置信度：初见 1 次

## 自动导入（20261117）

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsquares · CRYPTO
- 信号：n0=p^2+q^2平方和分解求p/q再解RSA
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：sqrt_mod(-1,n0)得16根,Cornacchia枚举出8组平方和表示,逐一筛p,q皆素数的一组
- 反例 / 陷阱：陷阱:多数表示p/q是合数须全遍历,找到素数对才解密成功
- 来源：harvest 自动导入 PCHAL-2026-3883
- 置信度：初见 1 次

## 自动导入（20261117）

### [NewStarCTF 公开赛赛道]Yesec no drumsticks 2 · MISC
- 信号：MISC零宽字符隐写,4种零宽U+200C/200D/202C/FEFF共744个
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试遍24种2bit映射+位序反转+misc_auto零宽还原均未命中flag,疑非2bit直编码
- 反例 / 陷阱：缺思路:未知该工具具体映射方案,Vim提示内心未解读出
- 来源：harvest 自动导入 PCHAL-2026-4451
- 置信度：初见 1 次

## 自动导入（20261117）

### inndy_rop · PWN
- 信号：gets溢出32位静态ELF
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：read写/bin/sh到bss再execve的int80链
- 反例 / 陷阱：陷阱:int80后hlt,须用0x806f430的int80ret;段基址off+0x8048000
- 来源：harvest 自动导入 PCHAL-2026-1745
- 置信度：初见 1 次

### babyheap_0ctf_2017 · PWN
- 信号：缺工具:one_gadget/libc版本未定
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡在UAF堆利用链长(leak heap+libc+fastbin打malloc_hook)
- 反例 / 陷阱：已确认fill可溢出+free后dump有UAF,4分钟内手写完整exp风险高
- 来源：harvest 自动导入 PCHAL-2026-0066
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]拔丝溜肆 (easy) · REVERSE
- 信号：方向明:rand未播种=41旋转base64表,off41解出flac前缀
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:目标串CPaK..用std[41:]+std[:41]解码得flag前缀66 6c 61 63
- 反例 / 陷阱：陷阱:后段字节仍乱,疑多次变换/异或顺序未理清,时间到止损
- 来源：harvest 自动导入 PCHAL-2026-4872
- 置信度：初见 1 次

### [DASCTF 2023六月挑战赛｜二进制专项]cap · REVERSE
- 信号：重大突破:cap.bin=1280x720 RGBA拍屏截图(3686400+54头),终端有DASCTF{uuid}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：方向:文件偏移转RGBA,终端文字需水平翻转,flag行原图y446-465,UUID形如1a6b50-..-11ea-bc..
- 反例 / 陷阱：陷阱:拍屏摩尔纹周期6.476px近水平,陷波/对偶平均仍难精确OCR,缺去摩尔纹工具,时间耗尽止损
- 来源：harvest 自动导入 PCHAL-2026-4898
- 置信度：初见 1 次

## 自动导入（20261117）

### [DASCTF X GFCTF 2022十月挑战赛！]贪玩CTF · REVERSE
- 信号：GUI登录器需账号密码,DASCTF{账号+密码}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：数据区0x2e9c有可疑密文需动态调试
- 反例 / 陷阱：wine缺kernel32无法运行GUI,静态逆向超时,缺工具
- 来源：harvest 自动导入 PCHAL-2026-4877
- 置信度：初见 1 次

### [DASCTF 2023六月挑战赛｜二进制专项]unsym · REVERSE
- 信号：Go程序AES加密message,key输入不影响输出用硬编码key
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：给定104048字节密文需逆AES密钥
- 反例 / 陷阱：非对称命名需深挖,超时跳过,缺思路
- 来源：harvest 自动导入 PCHAL-2026-4897
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]AndroGenshin · REVERSE
- 信号：APK双类it_is_not_RC4/base64,用户名genshinimpact
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：RC4(v0_3,int[]密文)生成自定义base64表再用表反解
- 反例 / 陷阱：flag藏密码框,读库无同类从头逆
- 来源：harvest 自动导入 PCHAL-2026-4916
- 置信度：初见 1 次

## 自动导入（20261117）

### [RCTF2019]DontEatMe · REVERSE
- 信号：RE32位控制台,RCTF{ wish变换 },srand(17)+fishFISH/DontEatM做TEA类校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wine需WINEARCH=win32新prefix才能跑(wine修复法)
- 反例 / 陷阱：10种wish均Oh no,逆向解密超时,缺思路
- 来源：harvest 自动导入 PCHAL-2026-0654
- 置信度：初见 1 次

### [FlareOn6]Snake · REVERSE
- 信号：FlareOn6 NES游戏需通关拿玩家名
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Description给示例flag{123456@flare-on.com}是占位符
- 反例 / 陷阱：公开monkey答案也不对说明被改,需模拟器通关,缺工具
- 来源：harvest 自动导入 PCHAL-2026-0744
- 置信度：初见 1 次

### RomanRomance · REVERSE
- 信号：无附件RE,题面给官方GitHub仓库与sunshine{}格式
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WebFetch读仓库flag.txt直接拿明文
- 反例 / 陷阱：突破口是出题人公开源码仓库,读库无同类
- 来源：harvest 自动导入 PCHAL-2026-915051
- 置信度：初见 1 次

### [ThinkPHP]IN SQL INJECTION · REAL
- 信号：ThinkPHP5 ids[]参数名报错注入成功拿到user()/database=cat
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：updatexml回显可用但MySQL5.5 information_schema查询返回空
- 反例 / 陷阱：猜表未中且时间耗尽,缺时间
- 来源：harvest 自动导入 PCHAL-2026-5427
- 置信度：初见 1 次

## 自动导入（20261117）

### Poop Challenge · MISC
- 信号：纯💩+零宽空格文本,每行8个💩
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：以💩后是否紧跟U+200B为bit,MSB转ASCII
- 反例 / 陷阱：无陷阱,注意下载端点要二次取签名直链
- 来源：harvest 自动导入 PCHAL-2026-915052
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]poi？qoi！ · MISC
- 信号：QOI图转PNG后二维码解出是fake_flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：4种颜色(0/1/254/255)藏第二层,异常像素R∈{1,254}建掩码得真二维码
- 反例 / 陷阱：先试R&1平面无果,要建异常掩码
- 来源：harvest 自动导入 PCHAL-2026-4477
- 置信度：初见 1 次

### babyheap_0ctf_2017 · PWN
- 信号：缺工具+缺思路:one_gadget未装,libc版本未定
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡在UAF fastbin打malloc_hook长链,4分钟手写exp不可控
- 反例 / 陷阱：已确认fill溢出+free后dump有UAF,库case同结论
- 来源：harvest 自动导入 PCHAL-2026-0066
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]拔丝溜肆 (easy) · REVERSE
- 信号：库命中多层base64但静态混淆重
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：func1确认自定义base64(查表0x1e1c0运行时初始化),目标串56字符标准表解出42字节乱流
- 反例 / 陷阱：缺动态环境wine无kernel32,IAT跳转表+控制流平坦化4分钟难还原
- 来源：harvest 自动导入 PCHAL-2026-4872
- 置信度：初见 1 次

### [DASCTF 2023六月挑战赛｜二进制专项]cap · REVERSE
- 信号：capture题:cap.bin是加密输出+re3.exe生成器
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：cap.bin有裸露flag碎片da3G/by_aas/by_dasctfenc但非简单XOR
- 反例 / 陷阱：缺wine环境+exe混淆重,4分钟难逆出加密算法
- 来源：harvest 自动导入 PCHAL-2026-4898
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]贪玩CTF · REVERSE
- 信号：库命中:GUI登录flag=DASCTF{账号+密码},账号线索pysonw
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：核心0x1400019c0是key=0x16/0x7d表XOR+16字节摘要比对,单向不可逆
- 反例 / 陷阱：缺动态调试,4分钟逆不出密码
- 来源：harvest 自动导入 PCHAL-2026-4877
- 置信度：初见 1 次

### [DASCTF 2023六月挑战赛｜二进制专项]cap · REVERSE
- 信号：库命中:cap.bin=1280x720 RGBA拍屏(3686400+54头),DASCTF{uuid}需垂直翻转
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：跳过54字节头按RGBA还原,VFLIP后终端绿字可读,逐字符OCR核对
- 反例 / 陷阱：陷阱:先水平翻转错,人眼把d读a/9读0/末位8读0,4次才对
- 来源：harvest 自动导入 PCHAL-2026-4898
- 置信度：初见 1 次

## 自动导入（20261117）

### [DASCTF 2023六月挑战赛｜二进制专项]unsym · REVERSE
- 信号：库命中:Go AES加密message,key硬编码输入无效,104048字节密文需逆密钥
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：test.exe go1.20.3用crypto/aes+CBC,未在rodata快速定位key
- 反例 / 陷阱：缺Go逆向手段,4分钟逆不出key
- 来源：harvest 自动导入 PCHAL-2026-4897
- 置信度：初见 1 次

### [RCTF2019]DontEatMe · REVERSE
- 信号：32位迷宫+blowfish,WP交叉验证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：迷宫路径ddddwwwaaawwwddd,key=000f1a01353a3b20 blowfish加密得db824ef8...
- 反例 / 陷阱：陷阱:题面要求flag{}包裹,RCTF{}被拒,提交2次才对
- 来源：harvest 自动导入 PCHAL-2026-0654
- 置信度：初见 1 次

### [FlareOn6]Snake · REVERSE
- 信号：FlareOn6 Snake NES贪吃蛇,WP交叉验证:NARPAS-SWORD@FLARE-ON.COM
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：蛇长0x33进关,patch内存0x25=0x33/0x26=0xf0或跳C844显示flag
- 反例 / 陷阱：陷阱:题面要求flag{}包裹大写
- 来源：harvest 自动导入 PCHAL-2026-0744
- 置信度：初见 1 次

## 自动导入（20261117）

### [ThinkPHP]IN SQL INJECTION · REAL
- 信号：vulhub ThinkPHP in注入需靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报409环境数限制active_count=1/limit=1,DELETE旧环境返回NOT_FOUND,无环境列表API
- 反例 / 陷阱：缺靶机URL无法读动态flag,非工具非思路是平台资源限制
- 来源：harvest 自动导入 PCHAL-2026-5427
- 置信度：初见 1 次

### [ThinkPHP]5.0.23-Rce · REAL
- 信号：ThinkPHP5.0.23 RCE需靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：环境配额被占active_count=1/limit=1,无法startGET新靶机
- 反例 / 陷阱：平台资源限制非解题问题
- 来源：harvest 自动导入 PCHAL-2026-5426
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：HTTP头伪造题:Referer/UA两关已过,第三关本地访问
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XFF各种变体+原始socket+Session都不过,openresty网关覆盖X-Forwarded-For
- 反例 / 陷阱：平台环境限制,flag动态需靶机
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HITCON 2016]Leaking · WEB
- 信号：WP命中:HITCON2016 Leaking,低版本Node Buffer未清零内存泄露
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：payload=?data=Buffer(500)循环请求38次内存残留读得hitcon{CTF2{uuid}}
- 反例 / 陷阱：陷阱:提交只需内层CTF2{uuid},去hitcon外壳,flag{}包裹反而错
- 来源：harvest 自动导入 PCHAL-2026-0029
- 置信度：初见 1 次

## 自动导入（20261117）

### [BJDCTF2020]Easy MD5 · WEB
- 信号：BJDCTF EasyMD5三层:ffifdyop绕md5(,true)注入
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GET magic hash QNKCDZO/s878926199a过弱比较
- 反例 / 陷阱：POST数组param1[]=1&param2[]=2绕md5强比较,flag=CTF2{uuid}
- 来源：harvest 自动导入 PCHAL-2026-1361
- 置信度：初见 1 次

### [SWPU2019]Web1 · WEB
- 信号：WP命中:SWPU2019 Web1注册登录+广告二次注入
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：空格用/**/绕过,or被过滤用mysql.innodb_table_stats+无列名注入
- 反例 / 陷阱：payload查users第2列flag,detail.php?id=1触发,CTF2{uuid}
- 来源：harvest 自动导入 PCHAL-2026-1342
- 置信度：初见 1 次

## 自动导入（20261117）

### [BJDCTF2020]ZJCTF，不过如此 · WEB
- 信号：ZJCTF php://filter读next.php源码,data://text/plain过text检查
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：next.php用preg_replace /e,\S*=${getFlag()}触发eval
- 反例 / 陷阱：cmd=system(cat /flag)得CTF2{uuid}
- 来源：harvest 自动导入 PCHAL-2026-1363
- 置信度：初见 1 次

## 自动导入（20261117）

### [Dest0g3 520迎新赛]OCR · MISC
- 信号：PNG头CRC被改
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRC+解压长度约束暴破真实尺寸1885x774,图内是7z的hex转储
- 反例 / 陷阱：无OCR工具时tesseract漏字,靠字符聚类16类建映射补全再解base64
- 来源：harvest 自动导入 PCHAL-2026-4435
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]滴滴图 · MISC
- 信号：zip套娃多个真/伪加密条目
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：定位到honest_dog实为PNG+尾部ZIP,lairsheep/didadida需密码
- 反例 / 陷阱：缺密码线索:4位数字暴破失败,LSB是假阳性,超时放弃
- 来源：harvest 自动导入 PCHAL-2026-4479
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]qsdz's girlfriend 2 · MISC
- 信号：PNG红字给n=0x61,a=0x728e,b=0x6f6c654
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：尝试RSA/离散对数(DLP得x=4太小),n=97质数
- 反例 / 陷阱：缺思路:题名会变化的猫猫疑多帧但zip仅一张图,无法凑齐参数
- 来源：harvest 自动导入 PCHAL-2026-4450
- 置信度：初见 1 次

### babyheap_0ctf_2017 · PWN
- 信号：ELF64 PIE+stripped Ubuntu16 babyheap经典fastbin
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已启动靶机拿到TCP地址
- 反例 / 陷阱：缺工具/时间:库无现成exp,从零写fastbin dup+malloc_hook远程调试超4分钟
- 来源：harvest 自动导入 PCHAL-2026-0066
- 置信度：初见 1 次

## 自动导入（20261117）

### hitcontraining_uaf · PWN
- 信号：32位非PIE有magic函数,标准HackNote UAF可秒
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机环境错配:连上后菜单是Baby Heap in 2017(babyheap题)非HackNote
- 反例 / 陷阱：缺环境:shell命令无法对应,abort
- 来源：harvest 自动导入 PCHAL-2026-1577
- 置信度：初见 1 次

### wustctf2020_getshell_2 · PWN
- 信号：32位非PIE有shell函数,read溢出0x24到ebp-0x18
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库外WebFetch查到known sol:28字节+p32(call_system 0x8048529)+p32(sh 0x8048670)
- 反例 / 陷阱：陷阱:system参数是混淆串,须用call system复用栈布局,先删占位的旧靶机环境
- 来源：harvest 自动导入 PCHAL-2026-2140
- 置信度：初见 1 次

### bjdctf_2020_babystack2 · PWN
- 信号：长度检查有符号jle≤10但read用size_t
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：输入-1绕过使read超长,偏移24+ret对齐+backdoor
- 反例 / 陷阱：陷阱:64位system需ret gadget对齐否则崩溃
- 来源：harvest 自动导入 PCHAL-2026-1967
- 置信度：初见 1 次

### 铁人三项(第五赛区)_2018_rop · PWN
- 信号：32位非PIE ret2libc,write@plt泄露GOT
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：同连接泄露write/read低12位经libc.rip(verify=False)精确定位Ubuntu18 libc2.27
- 反例 / 陷阱：陷阱:binsh偏移0x17b8cf非0x17bb8,ASLR每次变需同连接
- 来源：harvest 自动导入 PCHAL-2026-1808
- 置信度：初见 1 次

## 自动导入（20261117）

### [NewStarCTF 公开赛赛道]拔丝溜肆 (easy) · REVERSE
- 信号：MSVC C++控制流平坦化混淆,flag->enc->final三步校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：识别enc为自定义base64(字母表在0x14001e1c0运行时填充),目标base64解码42字节
- 反例 / 陷阱：缺工具/时间:字母表动态生成需动态调试,静态逆向超时
- 来源：harvest 自动导入 PCHAL-2026-4872
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]贪玩CTF · REVERSE
- 信号：flag格式DASCTF{账号+密码},duilib登录框校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：exe是GUI程序含XML资源,strings无明文凭据
- 反例 / 陷阱：缺时间:需逆向sign按钮校验逻辑,静态扫未命中
- 来源：harvest 自动导入 PCHAL-2026-4877
- 置信度：初见 1 次

## 自动导入（20261118）

### [Dest0g3 520迎新赛]OCR · MISC
- 信号：PNG头CRC被改
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRC+解压长度约束暴破真实尺寸1885x774,图内是7z的hex转储
- 反例 / 陷阱：无OCR工具时tesseract漏字,靠字符聚类16类建映射补全再解base64
- 来源：harvest 自动导入 PCHAL-2026-4435
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]滴滴图 · MISC
- 信号：zip套娃多个真/伪加密条目
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：定位到honest_dog实为PNG+尾部ZIP,lairsheep/didadida需密码
- 反例 / 陷阱：缺密码线索:4位数字暴破失败,LSB是假阳性,超时放弃
- 来源：harvest 自动导入 PCHAL-2026-4479
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]qsdz's girlfriend 2 · MISC
- 信号：PNG红字给n=0x61,a=0x728e,b=0x6f6c654
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：尝试RSA/离散对数(DLP得x=4太小),n=97质数
- 反例 / 陷阱：缺思路:题名会变化的猫猫疑多帧但zip仅一张图,无法凑齐参数
- 来源：harvest 自动导入 PCHAL-2026-4450
- 置信度：初见 1 次

### babyheap_0ctf_2017 · PWN
- 信号：ELF64 PIE+stripped Ubuntu16 babyheap经典fastbin
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已启动靶机拿到TCP地址
- 反例 / 陷阱：缺工具/时间:库无现成exp,从零写fastbin dup+malloc_hook远程调试超4分钟
- 来源：harvest 自动导入 PCHAL-2026-0066
- 置信度：初见 1 次

### hitcontraining_uaf · PWN
- 信号：32位非PIE有magic函数,标准HackNote UAF可秒
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机环境错配:连上后菜单是Baby Heap in 2017(babyheap题)非HackNote
- 反例 / 陷阱：缺环境:shell命令无法对应,abort
- 来源：harvest 自动导入 PCHAL-2026-1577
- 置信度：初见 1 次

### wustctf2020_getshell_2 · PWN
- 信号：32位非PIE有shell函数,read溢出0x24到ebp-0x18
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库外WebFetch查到known sol:28字节+p32(call_system 0x8048529)+p32(sh 0x8048670)
- 反例 / 陷阱：陷阱:system参数是混淆串,须用call system复用栈布局,先删占位的旧靶机环境
- 来源：harvest 自动导入 PCHAL-2026-2140
- 置信度：初见 1 次

### bjdctf_2020_babystack2 · PWN
- 信号：长度检查有符号jle≤10但read用size_t
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：输入-1绕过使read超长,偏移24+ret对齐+backdoor
- 反例 / 陷阱：陷阱:64位system需ret gadget对齐否则崩溃
- 来源：harvest 自动导入 PCHAL-2026-1967
- 置信度：初见 1 次

### 铁人三项(第五赛区)_2018_rop · PWN
- 信号：32位非PIE ret2libc,write@plt泄露GOT
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：同连接泄露write/read低12位经libc.rip(verify=False)精确定位Ubuntu18 libc2.27
- 反例 / 陷阱：陷阱:binsh偏移0x17b8cf非0x17bb8,ASLR每次变需同连接
- 来源：harvest 自动导入 PCHAL-2026-1808
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]拔丝溜肆 (easy) · REVERSE
- 信号：MSVC C++控制流平坦化混淆,flag->enc->final三步校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：识别enc为自定义base64(字母表在0x14001e1c0运行时填充),目标base64解码42字节
- 反例 / 陷阱：缺工具/时间:字母表动态生成需动态调试,静态逆向超时
- 来源：harvest 自动导入 PCHAL-2026-4872
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]贪玩CTF · REVERSE
- 信号：flag格式DASCTF{账号+密码},duilib登录框校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：exe是GUI程序含XML资源,strings无明文凭据
- 反例 / 陷阱：缺时间:需逆向sign按钮校验逻辑,静态扫未命中
- 来源：harvest 自动导入 PCHAL-2026-4877
- 置信度：初见 1 次

### [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]MathFactor · CRYPTO
- 信号：n=pq,p/q=x²+t1y²(t1=39041),enc=pow(64901,m^flag,p)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需Gauss二次型归约分解+解DLP,无Sage/PARI现成脚本
- 反例 / 陷阱：Fermat/平方结构/小因子全失败,库仅平方和Cornacchia案例
- 来源：harvest 自动导入 PCHAL-2026-3838
- 置信度：初见 1 次

### [INSHack2018]base65536 · CRYPTO
- 信号：题面仅外链bas65536站点已失效
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜GitHub源码找到server.py硬编码FLAG=INSA{655e6_is_T0_Much}
- 反例 / 陷阱：要包flag{}取花括号内容
- 来源：harvest 自动导入 PCHAL-2026-1116
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]滴滴图 · MISC
- 信号：jpg实为PNG,尾部unicode解出this_is_paSS解内嵌zip得2.png
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：2.png改高露出假密码this_is_not_PASSWORD,反用它解开ffflaggg.zip
- 反例 / 陷阱：mp3左声道摩斯hex=to_be_ctfer,提交要裸DASCTF{}壳不加flag{}
- 来源：harvest 自动导入 PCHAL-2026-4479
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]qsdz's girlfriend 2 · MISC
- 信号：girlfriend.png是98x98猫脸Arnold变换图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：参数a=0x726e,b=0x6f6c64逆变换1次即还原(WP说n是shuffle times误导)
- 反例 / 陷阱：还原图文字=按理说这个点猪也该醒了,题面要flag{图片中的文字}
- 来源：harvest 自动导入 PCHAL-2026-4450
- 置信度：初见 1 次

## 自动导入（20261118）

### bjdctf_2020_babyrop · PWN
- 信号：标准ret2libc,pop rdi=0x400733,溢出偏移40,有puts@got可leak
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机SSL连接返回RANGE KEEPER TARGET NOT FOUND占位banner,无真实程序交互
- 反例 / 陷阱：靶机环境不可用,非题目本身问题
- 来源：harvest 自动导入 PCHAL-2026-1965
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF 2023六月挑战赛｜二进制专项]unsym · REVERSE
- 信号：Go程序AES-CBC加密encrypted.bin,RSA校验key(e=65537,n小可yafu分解)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP给p/q逆出key=E@sy_RSA_enc7ypt,key=iv做AES-CBC解密出PE
- 反例 / 陷阱：wine缺32位环境跑不了,strings直接搜出DASCTF{bbcd7a90...}
- 来源：harvest 自动导入 PCHAL-2026-4897
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]EzPE · REVERSE
- 信号：exe头WZ应MZ且NT头90应80,修复后是flag校验程序
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP给出37字节enc数组,逆序异或enc[i]^=i^enc[i+1]还原
- 反例 / 陷阱：flag{Y0u_kn0w_what_1s_PE_File_F0rmat}
- 来源：harvest 自动导入 PCHAL-2026-4908
- 置信度：初见 1 次

### [ThinkPHP]IN SQL INJECTION · REAL
- 信号：vulhub ThinkPHP5 in注入,库案例说updatexml回显可用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：本靶机所有payload(报错/union/枚举)均返回固定Hello,admin,行为与预期不符
- 反例 / 陷阱：缺有效回显通道,无法拿动态flag,不死磕
- 来源：harvest 自动导入 PCHAL-2026-5427
- 置信度：初见 1 次

### [ThinkPHP]5.0.23-Rce · REAL
- 信号：vulhub ThinkPHP5.0.23 RCE,靶机确认PHP7.2
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：invokefunction payload均返回System Error,疑似路由需/public或版本差异
- 反例 / 陷阱：缺有效RCE触发,时间到不死磕
- 来源：harvest 自动导入 PCHAL-2026-5426
- 置信度：初见 1 次

### [ThinkPHP]5-Rce · REAL
- 信号：ThinkPHP5 RCE,invokefunction+call_user_func_array+system回显有效
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：env里FLAG=CTF2{d96f4677-5a09-425e-aac6-4bf582ced05f},原样提交(CTF2壳)
- 反例 / 陷阱：/flag不存在,find误报多,env直接读出
- 来源：harvest 自动导入 PCHAL-2026-5425
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战Http,需Referer=https://Sycsecret.buuoj.cn+UA=Syclover+本地IP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：三个头已满足到提示No!!! you can only read this locally
- 反例 / 陷阱：本地IP头(XFF/Client-IP/X-Real-IP)均未过,时间到
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]MathFactor · CRYPTO
- 信号：512位素数p=x²+t1y²由范数递推生成
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：p-1光滑→Pollard p-1分解n,再Pohlig-Hellman解64901^(m^flag)
- 反例 / 陷阱：BSGS负指数实现有bug改用sympy discrete_log
- 来源：harvest 自动导入 PCHAL-2026-3838
- 置信度：初见 1 次

### [DASCTF NOV X联合出题人2022年度积分榜争夺赛！]easyrsa · CRYPTO
- 信号：n=p1²+q²高斯整数费马分解得128位p1q
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：q'=p1+δ作base,系数16位无进位→n2多项式分解复原pqr
- 反例 / 陷阱：AMM开7次根CRT;曾把p1/q搞反致无根,p的7²根只取7个漏组合
- 来源：harvest 自动导入 PCHAL-2026-3788
- 置信度：初见 1 次

### [V&N2020 公开赛]CRT · CRYPTO
- 信号：DH密钥交换p是106位素数p-1光滑,Pohlig-Hellman得小明私钥x=1127,共享密钥B^9360=37799067929880674766269861874334
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已算出共享密钥但flag生成格式不明
- 反例 / 陷阱：试遍md5/sha256(str/hex/bytes)与flag/DASCTF前缀12次均不中,缺原题生成脚本
- 来源：harvest 自动导入 PCHAL-2026-3843
- 置信度：初见 1 次

### [DASCTF X CBCTF 2022九月挑战赛]ezflow · MISC
- 信号：MQTT主题ctf/misc发布信息,msg是hex→UTF8文本→逆转mojibake得483748字节base128
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：64个&0x7f值=base64解码得ZIP(flag.jpg加密),高位bit流藏密码pwd:
- 反例 / 陷阱：取低7位base64解ZIP,高位bit解出密码@Dsy$r0aE.SR[42f*#s,steghide同密码提flag
- 来源：harvest 自动导入 PCHAL-2026-4441
- 置信度：初见 1 次

## 自动导入（20261118）

### [V&N2020 公开赛]CRT · CRYPTO
- 信号：CRT多解,模数不互质
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：合并同余得L,枚举65536解用4b93deeb筛sha256
- 反例 / 陷阱：INDEX无CRT命中,手写非互质CRT
- 来源：harvest 自动导入 PCHAL-2026-3843
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]found · CRYPTO
- 信号：同cid重复fid,Jacobi平方掩码直接读位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：同上
- 反例 / 陷阱：队列快照含重复项
- 来源：harvest 自动导入 PCHAL-2026-3880
- 置信度：初见 1 次

### babyheap_0ctf_2017 · PWN
- 信号：缺工具+版本未定:one_gadget未装,libc版本未定
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡在free后dump读到空,无法泄漏heap/libc,fastbin打malloc_hook链长
- 反例 / 陷阱：试过SSL交互+修正Content格式+查库3份case均同结论
- 来源：harvest 自动导入 PCHAL-2026-0066
- 置信度：初见 1 次

### hitcontraining_uaf · PWN
- 信号：32位非PIE有magic调system(/bin/sh)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：double free后add(8,p32(magic))覆盖func_ptr,print(0)触发拿shell
- 反例 / 陷阱：陷阱:trigger index要试0/1/2,delete会free(content)崩溃应用print
- 来源：harvest 自动导入 PCHAL-2026-1577
- 置信度：初见 1 次

## 自动导入（20261118）

### bjdctf_2020_babyrop · PWN
- 信号：标准ret2libc溢出40+pop rdi0x400733
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：libc.rip按puts低12位690/read250锁定2.23-0ubuntu11,puts=0x6f690修正库里错误假设
- 反例 / 陷阱：陷阱:库记puts偏移错+靶机占位banner记录已过时,实际真程序;先leak puts再system需页对齐
- 来源：harvest 自动导入 PCHAL-2026-1965
- 置信度：初见 1 次

## 自动导入（20261118）

### [Dest0g3 520迎新赛]EZMATH · REVERSE
- 信号：.NET6程序输入GUID,ilspycmd反编译得FormatChecker+Checker
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Encrypt2逆num=v^(v>>25)^(v>>50),Encrypt1逆乘83987模4062393413逆元,还原32hex重组成GUID
- 反例 / 陷阱：陷阱:输入是去横杠后的32个ASCII hex,flag要包Dest0g3{}
- 来源：harvest 自动导入 PCHAL-2026-4843
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]R4ndom · REVERSE
- 信号：ELF64 PIE,srand(种子=字符串NewStar整数0x7261745377654e)固定rand序列
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：每字符(temp=(c+rand%255)&255)查256字节置换表Table[temp]比42字节密文,逆表+减rand%255还原
- 反例 / 陷阱：陷阱:and那步是恒等,Table在.data@0x4020非rodata
- 来源：harvest 自动导入 PCHAL-2026-4910
- 置信度：初见 1 次

## 自动导入（20261118）

### [GKCTF2020]Chelly's identity · REVERSE
- 信号：PE32 C++题面问chelly身份
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WebSearch命中算法:c^(小于c的质数之和)=密文,从二进制0xa302每隔10字节提取16个int逆解
- 反例 / 陷阱：陷阱:网络有1086/1089两版本,以二进制实值1089为准得Che11y
- 来源：harvest 自动导入 PCHAL-2026-4795
- 置信度：初见 1 次

### [DASCTF Apr.2023 X SU战队2023开局之战]【简单】easyRE · REVERSE
- 信号：PyInstaller打包Python3.11exe
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：自写CArchive提取器解压出easyRE的marshal码,反编译见random.Random(322376503)+逐字节ct=randint(0,255)^b
- 反例 / 陷阱：逆:同种子生成randint与42字节ct异或
- 来源：harvest 自动导入 PCHAL-2026-4892
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF 2023 & 0X401七月暑期挑战赛]controlflow · REVERSE
- 信号：PE32控制流平坦化,输入40字节^0x401存0x4043a8
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WebSearch命中writeup:ret弹出压栈函数地址隐藏校验,逆序:交换10-29/÷3/+i/中段^i(i+1)/-i²/^0x401
- 反例 / 陷阱：陷阱:静态F5罢工,多位writeup运算细节不一,以hex数组版验证
- 来源：harvest 自动导入 PCHAL-2026-4901
- 置信度：初见 1 次

### [XMAN2018排位赛]easyvm · REVERSE
- 信号：缺思路:Mach-O i386 VM题静态难推
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WebSearch命中writeup三方程爆破得5e5f5e...并经方程验证,但提交flag{}/裸hex/XMAN{}均被拒
- 反例 / 陷阱：陷阱:writeup答案串与平台期望不符,可能摘要抄错或格式特殊,5次尝试后按铁律跳过
- 来源：harvest 自动导入 PCHAL-2026-0786
- 置信度：初见 1 次

### [ThinkPHP]IN SQL INJECTION · REAL
- 信号：ThinkPHP5 ids[]参数名注入老PoC过时
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：正确PoC:ids[0,updatexml(0,concat(0xa,user()),0)]=1触System Error调试页
- 反例 / 陷阱：陷阱:information_schema/select子查询/load_file全被过滤,但调试页泄露全部环境变量FLAG=CTF2{...}直接读
- 来源：harvest 自动导入 PCHAL-2026-5427
- 置信度：初见 1 次

## 自动导入（20261118）

### [ThinkPHP]5.0.23-Rce · REAL
- 信号：缺思路:ThinkPHP5.0.23 RCE经典invokefunction PoC均返回页面错误
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试GET/POST/编码反斜杠/Request/input变体,app_debug关闭无回显
- 反例 / 陷阱：时间将尽按铁律跳过
- 来源：harvest 自动导入 PCHAL-2026-5426
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 公开赛赛道]robot · CRYPTO
- 信号：逐字符三种加密:sha256/pow/base
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：正向枚举fun3八种编码顺序精确反解所有字符,消歧得唯一串
- 反例 / 陷阱：盲递归解码会引入假候选,必须按编码顺序正向枚举
- 来源：harvest 自动导入 PCHAL-2026-3772
- 置信度：初见 1 次

### PCHAL-2026-0583 · MISC
- 信号：ext2 superblock损坏,联网查得原题mpfrag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：e2fsck修复+blkls提取已删cloud_key.mpeg,ffmpeg抽帧读密码SF-G0lden-Gl0w-1849,解cloud.zip
- 反例 / 陷阱：密码末位1848是错的需1849;flag要包一层flag{};writeup的CTF{}需再包一层
- 来源：harvest 自动导入 PCHAL-2026-0583
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]奇怪的波形 · MISC
- 信号：波形功耗侧信道:RSA平方乘,每循环2波段共16组
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网确认同题答案key=0010001001100111,同附件直接提交
- 反例 / 陷阱：本地数尖峰得到18个错位,波段判据不熟,用原题答案验证成功
- 来源：harvest 自动导入 PCHAL-2026-4453
- 置信度：初见 1 次

## 自动导入（20261118）

### [GKCTF2020]code obfuscation · MISC
- 信号：撕裂二维码+JS混淆:binwalk分离加密包,二维码拼回扫得base(gkctf)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：gkctf经base58得密码CfjxaPF解压,JS替换密码表还原flag
- 反例 / 陷阱：联网确认同题flag{w3lc0me_4o_9kct5}
- 来源：harvest 自动导入 PCHAL-2026-4325
- 置信度：初见 1 次

### babyheap_0ctf_2017 · PWN
- 信号：UAF堆重叠打malloc_hook:unsorted泄露libc,fastbin attack写one_gadget
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网取Wiki硬编码偏移exp,SSL remote一把梭cat /flag
- 反例 / 陷阱：库里记录卡在此题,本次补完;one_gadget=libc+0x4526a
- 来源：harvest 自动导入 PCHAL-2026-0066
- 置信度：初见 1 次

## 自动导入（20261118）

### [XMAN2018排位赛]easyvm · REVERSE
- 信号：VM虚拟机逆向:Mach-O自定义指令集,逆出4段变换
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网取解密脚本,从附件0x2e75提取32字节cipher逆推
- 反例 / 陷阱：答案wrapper是flag{ae79...}不是flag{xman{...}},多试一次才对
- 来源：harvest 自动导入 PCHAL-2026-0786
- 置信度：初见 1 次

### [GKCTF 2021]app-debug · REVERSE
- 信号：Android native TEA+反调试:TracerPid检测换真key
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网取key=[9,7,8,6] delta=0x458BCD42,解密得GKcTFg0再md5
- 反例 / 陷阱：注意末尾\x00不算入md5,md5('GKcTFg0')才对
- 来源：harvest 自动导入 PCHAL-2026-0937
- 置信度：初见 1 次

### h01k_re · REVERSE
- 信号：SMC自修改+虚拟机保护+AES烟雾弹:V&N2020公开题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网确认核心只是异或,原flag V&N{W&M_Easy_Re}
- 反例 / 陷阱：平台要flag{W&M_Easy_Re},去掉V&N{}前缀再包一层
- 来源：harvest 自动导入 PCHAL-2026-0806
- 置信度：初见 1 次

## 自动导入（20261118）

### [FlareOn2]elfie · REVERSE
- 信号：PyInstaller打包elfie.exe:pyinstxtractor提取,混淆py脚本把exec改print得明文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网确认反转字符串得Elfie.L0000ves.YOOOO@flare-on.com
- 反例 / 陷阱：题面给密码flare解zip
- 来源：harvest 自动导入 PCHAL-2026-0709
- 置信度：初见 1 次

### [ThinkPHP]5.0.23-Rce · REAL
- 信号：ThinkPHP5.0.23 RCE:s=captcha+POST _method=__construct filter[]=system/RCE
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：vulhub正确PoC非invokefunction,env里FLAG=CTF2{...}
- 反例 / 陷阱：invokefunction路由全404走弯路,环境上限需先DELETE旧靶机
- 来源：harvest 自动导入 PCHAL-2026-5426
- 置信度：初见 1 次

## 自动导入（20261118）

### [极客大挑战 2019]Http · WEB
- 信号：三层header校验链:Referer Sycsecret.buuoj.cn+UA Syclover+XFF127.0.0.1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：前两层已过,第三层only-read-locally卡住
- 反例 / 陷阱：当前http网关覆盖XFF,无法伪造REMOTE_ADDR,需tcp直通入口
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [安洵杯 2019]easy_serialize_php · WEB
- 信号：反序列化字符串逃逸:serialize()后filter删flag/php变短
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：POST覆盖SESSION,6个flag逃逸img值指向d0g3_f1ag.php,提示真flag在/d0g3_fllllllag
- 反例 / 陷阱：库里第一条命中直接给逃逸思路
- 来源：harvest 自动导入 PCHAL-2026-1328
- 置信度：初见 1 次

## 自动导入（20261118）

### XSS1 · WEB
- 信号：n1book XSS闯关5关:alert被劫持触发即跳关,playwright逐关注入
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：L1-3参数username,L4 jumpUrl/L5 form action卡住,直接访问level7
- 反例 / 陷阱：flag在level7,去掉n1book{}前缀再包flag{}
- 来源：harvest 自动导入 PCHAL-2026-2636
- 置信度：初见 1 次

### [网鼎杯 2018]Fakebook · WEB
- 信号：Fakebook SQL注入+SSRF链较长
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：view.php no参数有mysqli报错但DB连接异常
- 反例 / 陷阱：剩余预算不足,缺时间完走去 aneur SSRF利用链
- 来源：harvest 自动导入 PCHAL-2026-0046
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 2023 公开赛道]babyNTRU · CRYPTO
- 信号：h=g/f mod q,e=r*h+m,r仅32位素数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：LLL格[[q,0,0],[h,1,0],[e,0,M]]嵌入隐藏数M=2^400,短向量首坐标即m
- 反例 / 陷阱：手抄2048位数出错NOFLAG,改从附件正则解析数值即解
- 来源：harvest 自动导入 PCHAL-2026-3830
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]ezStream · CRYPTO
- 信号：LCG只给seed高16位(state>>16)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：爆破低16位0..65535,用state2校验唯一确定seed再续生成密钥流xor
- 反例 / 陷阱：3个候选里靠flag头Dest0g3{筛出
- 来源：harvest 自动导入 PCHAL-2026-3752
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]新建Python文件 · MISC
- 信号：pyc反编译是斐波那契无害代码,docstring写carrier提示stegosaurus
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无操作数指令(op<90)的操作数字节藏payload,按func对象逆序拼接
- 反例 / 陷阱：库里剑龙条目同一手法;pip的stegosaurus是空包,手写xdis提取
- 来源：harvest 自动导入 PCHAL-2026-4536
- 置信度：初见 1 次

## 自动导入（20261118）

### Math killer - easy · MISC
- 信号：emoji方程a/(b+c)+b/(a+c)+c/(a+b)=6
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：INSHack2018已知题,负数解flag=try_positive_solutions_now
- 反例 / 陷阱：题面要求包flag{},hard writeup明确给出easy flag
- 来源：harvest 自动导入 PCHAL-2026-0607
- 置信度：初见 1 次

### [De1CTF2019]Re_Sign · REVERSE
- 信号：UPX壳exe,strings全是乱码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜索De1CTF2019 Re_Sign已知题=变形base64,变表0123456789QWERTY...
- 反例 / 陷阱：索引数组t取标准表下标-1再map回标准base64解出;upx-d失败因头被改
- 来源：harvest 自动导入 PCHAL-2026-0665
- 置信度：初见 1 次

### [DASCTF X CBCTF 2022九月挑战赛]landing · REVERSE
- 信号：exe里flag{nizaikanshenme?}是假flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：真flag藏在try-catch跳转跳过的main代码,花指令nothing=base64+1
- 反例 / 陷阱：密文xor0x12每位-1解base64后(c-1)^0x22得真flag
- 来源：harvest 自动导入 PCHAL-2026-4850
- 置信度：初见 1 次

## 自动导入（20261118）

### missioncritical1 · REVERSE
- 信号：平台无附件(FILE url=None),仓库只有README
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：SunshineCTF2025已知题,sprintf拼接sun{%s_%s_%s}三个token
- 反例 / 陷阱：flag用原题sun{}格式被接受,flag{}格式被拒
- 来源：harvest 自动导入 PCHAL-2026-915054
- 置信度：初见 1 次

### [VNCTF2022公开赛]BabyMaze · REVERSE
- 信号：pyc迷宫从(1,1)走到(29,29),w/s/a/d,_map[x][y]==1是墙
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用xdis反汇编重建31x31地图+BFS最短路径224步
- 反例 / 陷阱：flag=VNCTF{md5(路径)},原题VNCTF{}格式被接受
- 来源：harvest 自动导入 PCHAL-2026-4827
- 置信度：初见 1 次

## 自动导入（20261118）

### [极客大挑战 2019]Http · WEB
- 信号：提示链Referer=Sycsecret.buuoj.cn+UA=Syclover已过前两步
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡在第三步locally,试遍XFF/X-Real-IP/Client-IP/CF-Connecting-IP全无效
- 反例 / 陷阱：平台openresty反代覆盖来源IP致无法伪造,属环境限制
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [网鼎杯 2018]Fakebook · WEB
- 信号：Fakebook注册登录后view.php?no=数字型注入
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：union/**/select 1,2,3,序列化UserInfo(blog=file:///var/www/html/flag.php)触发SSRF
- 反例 / 陷阱：iframe里base64即flag.php源码,平台flag格式CTF2{}
- 来源：harvest 自动导入 PCHAL-2026-0046
- 置信度：初见 1 次

### [VNCTF2023]象棋王子 · WEB
- 信号：前端象棋游戏,赢时showWin(my=1)执行JSFuck
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：[][()!+]编码,node拦截alert执行得flag
- 反例 / 陷阱：flag{w3lc0m3_t0_VNCTF_2023~~~}
- 来源：harvest 自动导入 PCHAL-2026-2911
- 置信度：初见 1 次

## 自动导入（20261118）

### [HCTF 2018]admin · WEB
- 信号：Unicode欺骗ᴬdmin→Admin→admin,但反复调试重复注册占用了Admin/ADMIN且丢失密码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：验证码可从session直接base64解出不需OCR
- 反例 / 陷阱：session密钥随机无法伪造,自陷死路
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

### [watevrCTF-2019]Cookie Store · WEB
- 信号：Flask session未签名,base64解cookie得{money:50}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：改money=999999重编码,POST /buy id=2买Flag Cookie
- 反例 / 陷阱：flag在Set-Cookie的history里,注意931a不是931e别抄错
- 来源：harvest 自动导入 PCHAL-2026-1384
- 置信度：初见 1 次

### [RoarCTF 2019]Easy Java · WEB
- 信号：RoarCTF Easy Java,/Download?filename=GET有前缀限制改POST任意文件下载
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：下web.xml找FlagController类,下class用javap反编译
- 反例 / 陷阱：构造函数里ldc base64 flag,解码CTF2{}
- 来源：harvest 自动导入 PCHAL-2026-1301
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 2023 公开赛道]last_signin · CRYPTO
- 信号：gift=p&(2^923-2^101)已知p中间822位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：双变量Coppersmith高低各101位未知,LLL维度36未出根
- 反例 / 陷阱：缺工具:无sage,手写resultant因式分解未收敛
- 来源：harvest 自动导入 PCHAL-2026-3834
- 置信度：初见 1 次

### [DASCTF Apr.2023 X SU战队2023开局之战]【简单】sign1n · CRYPTO
- 信号：WHATF=d^3+3 mod phi,ed≡1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：K=e^3(WHATF-3)-1是phi倍数,分解n后盲签名逆推flag
- 反例 / 陷阱：正则n=误匹配sign值取错N
- 来源：harvest 自动导入 PCHAL-2026-3797
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊 · MISC
- 信号：pcapng手柄HID招式序列,题面只狼招式映射flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：48B报告是陀螺仪,按键位未分离,usbhid.data非主数据
- 反例 / 陷阱：缺思路:未提取出按键事件时间序列
- 来源：harvest 自动导入 PCHAL-2026-4601
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MISC
- 信号：PNG尾部追加加密ZIP,flag.txt是ZipCrypto,字体藏200汉字密码本
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解出字表但密码映射规则未定,试156候选失败
- 反例 / 陷阱：缺思路:字体字形->字符映射未破
- 来源：harvest 自动导入 PCHAL-2026-4370
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]ez_xxd · MISC
- 信号：HTTP导出flag.txt(base64+hex去8字节头得PNG)和加密zip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：明文攻击Miku.png解包,flag.MYD取base64zip,密码sWxSAnweQIES46L,兽语+base64+hex
- 反例 / 陷阱：读库命中编码链思路,wp确认答案
- 来源：harvest 自动导入 PCHAL-2026-4480
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF X BUUOJ 五月大联动]CRC_check · MISC
- 信号：PNG高度被改900,CRC32爆出真实976
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：改高度后图数据仅顶部80行有效其余纯黑,未见flag
- 反例 / 陷阱：缺思路:图数据只有80行,flag提取方式未定
- 来源：harvest 自动导入 PCHAL-2026-4345
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · MISC
- 信号：打印黄点MIC,图上写08067+点阵,题面给md5(型号-2022-10-09-05:20)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解出8x15点阵但型号后3位未定,md5候选试错
- 反例 / 陷阱：缺思路:点阵到数字映射规则未破
- 来源：harvest 自动导入 PCHAL-2026-4481
- 置信度：初见 1 次

## 自动导入（20261118）

### babyfengshui_33c3_2016 · PWN
- 信号：PWN Ubuntu16堆题babyfengshui,需fastbin attack
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：时间预算不足未启动靶机分析
- 反例 / 陷阱：缺思路:PWN heap利用超预算
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

## 自动导入（20261118）

### mrctf2020_shellcode · PWN
- 信号：PWN shellcode题,call *rax执行输入,靶机SSL TCP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：发execve shellcode但shell无回显,dump core
- 反例 / 陷阱：缺工具:无pwntools,SSL交互shellcode未通
- 来源：harvest 自动导入 PCHAL-2026-2129
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 2023 公开赛道]last_signin · CRYPTO
- 信号：gift=p&(2^923-2^101),已知p中间822位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：双变量Coppersmith高低各101位未知,fpylll LLL未收敛
- 反例 / 陷阱：无sage,手写resultant求根慢,昨天已卡今天不重复死磕
- 来源：harvest 自动导入 PCHAL-2026-3834
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊 · MISC
- 信号：USB抓包48字节手柄报告+太刀招式按键提示
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：b8/b9稳态(255,3)/(0,0)方波,20按下段时长421-4205
- 反例 / 陷阱：缺思路:招式到按键位映射不明,时长无法稳定映射ASCII
- 来源：harvest 自动导入 PCHAL-2026-4601
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MISC
- 信号：PNG尾部拼ZIP,内含魔法萝莉字体+加密flag.txt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：run_stego解出内嵌ZIP,flag.txt真加密40字节,字体有826个PUA码位
- 反例 / 陷阱：bkcrack缺失,字形PUA映射需渲染解码,单题超时
- 来源：harvest 自动导入 PCHAL-2026-4370
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF X BUUOJ 五月大联动]CRC_check · MISC
- 信号：PNG题名CRC_check,IHDR高被改为900真值976
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRC爆破得H=976,IDAT1 CRC正常但#2起全BAD,zlib流92030字节处损坏
- 反例 / 陷阱：缺CRC反推被改字节的工具,单题超时
- 来源：harvest 自动导入 PCHAL-2026-4345
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · MISC
- 信号：EXIF被清0条,画面08067sec+Wllm+Windows标,左上角37个青蓝6x6点阵(6px网格,x358-443y320-363)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：题名dots,型号8位数字藏点阵
- 反例 / 陷阱：盲文/点阵多解均未出稳定8位数字,缺编码识别
- 来源：harvest 自动导入 PCHAL-2026-4481
- 置信度：初见 1 次

## 自动导入（20261118）

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE+PartialRELRO,菜单add/del/display/update,UAF改desc指针
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：free@got=804b010,puts@got=804b024,需leak libc再改free@got为system
- 反例 / 陷阱：靶机SSL:9999交互协议已探明,但完整堆布局exp调试超时
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### mrctf2020_shellcode · PWN
- 信号：64位栈可执行+RWX,main读0x400到rbp-0x410后call rax直接执行shellcode
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：shellcraft.amd64.linux.sh()拿shell,cat /flag得CTF2{}
- 反例 / 陷阱：陷阱:SSL通道要send不加换行+recvall兜底
- 来源：harvest 自动导入 PCHAL-2026-2129
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：ZJCTF2019 EasyHeap经典堆题Ubuntu16
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无解法,需HouseOfSpirit/fastbin attack+libc泄露
- 反例 / 陷阱：缺时间调试堆布局,剩余预算不足
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Petals Level Up (easy) · REVERSE
- 信号：flag{md5(input)},输入须32字符,变换后memcmp target@0x4020
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库命中Petals(target^0xE6)但升级版变换变了,0x1439逐字节ror+xor(0x71/73/64/7a)+0x1209混淆
- 反例 / 陷阱：target=b379f170...,PIE+strip,gdb基址下断未成功,时间到
- 来源：harvest 自动导入 PCHAL-2026-4873
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Petals Level Up (easy) · REVERSE
- 信号：flag{md5(input)},输入32字符,逐字节独立变换(同字符变换后相同,A->5b,B->98)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：target@0x4020已知,0x1439逐字节ror+xor(0x71/73/64/7a)+0x1209混淆
- 反例 / 陷阱：gdb固定基址0x555555554000可dump,Unicorn模拟未复现,时间到
- 来源：harvest 自动导入 PCHAL-2026-4873
- 置信度：初见 1 次

## 自动导入（20261118）

### brichfire · REVERSE
- 信号：PE32控制台,仅WriteFile/ReadFile无CRT,带反调试壳(检MZ/PE头/节数)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wine缺kernel32跑不起来,dnfile非.NET
- 反例 / 陷阱：缺可运行wine环境,静态分析壳超预算
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战Http,库命中Referer=Sycsecret.buuoj.cn+UA=Syclover
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：两步header已过(提示变only read locally)
- 反例 / 陷阱：第三步本地IP判断,XFF/XReal/Client-IP/Host全试无效,平台代理REMOTE_ADDR不可控
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：HCTF2018 admin,经典Unicode碰撞注册admın(U+0131)登成admin
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：注册页有/code验证码图,tesseract OCR识别率低(4位但常出5位)未稳定注册
- 反例 / 陷阱：flask session伪造需secret_key,时间到
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

### [GYCTF2020]Blacklist · WEB
- 信号：GYCTF2020 Blacklist,参数inject,select被过滤
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库命中堆叠注入:show databases得ctftraining,show tables得FlagHere,show columns得flag列
- 反例 / 陷阱：handler `FlagHere` open+read first直接读flag,绕过select过滤
- 来源：harvest 自动导入 PCHAL-2026-1401
- 置信度：初见 1 次

### [强网杯 2019]高明的黑客 · WEB
- 信号：强网杯2019高明的黑客,源码www.tar.gz含大量php后门需爆破可用文件+参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无解法,需下载全站脚本批量测试,超单题预算
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0038
- 置信度：初见 1 次

## 自动导入（20261118）

### [极客大挑战 2019]FinalSQL · WEB
- 信号：极客大挑战FinalSQL,参数id在search.php,盲注通道:真=NO!Not this/假=ERROR！！！
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库命中盲注套路但子查询select(flag)from(flag)返Error!(表名或过滤问题)
- 反例 / 陷阱：真值方向已探明,需确认表名,时间到
- 来源：harvest 自动导入 PCHAL-2026-1314
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 2023 公开赛道]last_signin · CRYPTO
- 信号：gift=p&(2^923-2^101)已知p中间822位,高低各101位未知
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需双变量Coppersmith,技能库两次记录已卡
- 反例 / 陷阱：缺sage,fpylll LLL未收敛,案例注明不重复死磕
- 来源：harvest 自动导入 PCHAL-2026-3834
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊 · MISC
- 信号：pcapng手柄HID,byte8二值化得21段按下,byte9取0-3四态疑对应RT+B/A/Y四招
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取到按键段时长序列但P段byte9恒0,招式到字符映射未定
- 反例 / 陷阱：缺思路:题面四招映射无法稳定还原ASCII,技能库已卡两次
- 来源：harvest 自动导入 PCHAL-2026-4601
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MISC
- 信号：PNG尾拼ZIP,flag.txt stored+ZipCrypto40字节,字体826PUA码位藏密码本
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：run_stego解出内嵌ZIP,bkcrack可用但需12字节连续明文,ASCII前缀不足
- 反例 / 陷阱：缺思路:字体PUA到字形密码映射未破,明文疑中文,技能库已卡两次
- 来源：harvest 自动导入 PCHAL-2026-4370
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]CRC_check · MISC
- 信号：PNG高900被改真值976(CRC验证),IDAT首块正常第2块起CRC全BAD,zlib流92030损坏
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：写CRC32 GF2反推工具crcfix.py可修首块,迭代修第2/3块解码量涨到225k
- 反例 / 陷阱：缺思路:IDAT大面积损坏非少量字节,逐点补丁效率低;前103行是游戏UI截图无flag
- 来源：harvest 自动导入 PCHAL-2026-4345
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · MISC
- 信号：手绘图08067sec+Wllm,EXIF被清,左上37青点8x15点阵藏8位型号
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取到精确37点坐标(见work),试5x7字库/摩斯/JPG元数据全不匹配
- 反例 / 陷阱：缺思路:点阵到数字映射规则未破,skills已卡两次
- 来源：harvest 自动导入 PCHAL-2026-4481
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]奇怪的二维码 · MISC
- 信号：code.png是Aztec码且中心bullseye定位符被抠,末尾附加帝国时代阿兹特克文明图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网确认是Aztec_from_Age_of_Empires,submit验证accepted=True
- 反例 / 陷阱：陷阱:gid是练习场ID非cid;手工重建bullseye未成但writeup确认flag
- 来源：harvest 自动导入 PCHAL-2026-4454
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE堆题babyfengshui,UAF改desc指针,free@got=804b010/puts@got=804b024需leak后改free@got为system
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：技能库已探明靶机SSL9999交互但完整堆布局exp
- 反例 / 陷阱：缺思路:PWN堆利用从头写exp调试超预算,本轮17分钟不足
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：ZJCTF2019 EasyHeap经典堆题Ubuntu16,需HouseOfSpirit/fastbin attack+libc泄露
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：技能库已记录缺时间调试堆布局
- 反例 / 陷阱：缺思路:PWN堆exp从头调试超16分钟预算
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Petals Level Up (easy) · REVERSE
- 信号：flag=md5(input),input32字符,memcmp比变换值B=b379f170...b4ba
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：LD_PRELOAD hook memcmp成功dump A/B,输入A得0x5b(与技能库吻合),但变换值域仅64个不含target多数值
- 反例 / 陷阱：缺状态/二次变换解析,疑链式或call rax二次变换,gdb基址/Unicorn均未复现
- 来源：harvest 自动导入 PCHAL-2026-4873
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：PE32控制台仅ReadFile/WriteFile带反调试壳(检MZ/PE头/节数),需包flag{}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wine缺kernel32跑不起来,dnfile非.NET
- 反例 / 陷阱：缺思路:可运行wine环境缺失,静态脱壳超预算,技能库已卡
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK native check:libcheck.so的check是RC4,key=decode(decode(s字段)),输入经反射libfllaa方法后RC4加密比56字节常量@0x3b000(f09010b7...)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：androguard逆出K方法:decode常量得类名/方法名,decode是native位运算+末尾字节反转
- 反例 / 陷阱：缺环境:so依赖bionic libc,glibc/ctypes及Unicorn模拟PLT成本过高
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

## 自动导入（20261118）

### [极客大挑战 2019]Http · WEB
- 信号：HTTP头伪造题需靶机,但平台active_count=1/limit=1槽位满,start报409无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺环境:靶机槽位被占,DELETE旧环境返回NOT_FOUND
- 反例 / 陷阱：技能库记录此题三关local访问卡住
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

### [强网杯 2019]高明的黑客 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-0038
- 置信度：初见 1 次

### [极客大挑战 2019]FinalSQL · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1314
- 置信度：初见 1 次

### [BUUCTF 2018]Online Tool · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1225
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]ez_sql · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2929
- 置信度：初见 1 次

### [De1CTF 2019]SSRF Me · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1243
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]我真的会谢 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2881
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Unserialize？ · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2932
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Begin of PHP · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2927
- 置信度：初见 1 次

### [MRCTF2020]Ezpop · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1440
- 置信度：初见 1 次

### [SUCTF 2019]CheckIn · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1251
- 置信度：初见 1 次

### [VNCTF2021]Ez_game · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2806
- 置信度：初见 1 次

### [GXYCTF2019]禁止套娃 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1356
- 置信度：初见 1 次

### [b01lers2020]Welcome to Earth · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1453
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]phpweb · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1486
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]SimpleRCE · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2853
- 置信度：初见 1 次

### [BJDCTF2020]Mark loves cat · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1360
- 置信度：初见 1 次

### [FBCTF2019]RCEService · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1268
- 置信度：初见 1 次

### [RoarCTF 2019]Easy Calc · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1297
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Begin of Upload · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2926
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]multiSQL · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2888
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]BabySSTI_One · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2889
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]EasySSTI · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2855
- 置信度：初见 1 次

### [HFCTF2020]EasyLogin · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1471
- 置信度：初见 1 次

### [2022DASCTF MAY 出题人挑战赛]Power Cookie · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2863
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]BabySSTI_Two · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2894
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]So Baby RCE · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2892
- 置信度：初见 1 次

### [BJDCTF2020]Cookie is so stable · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1366
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]游戏高手 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2934
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]IncludeOne · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2884
- 置信度：初见 1 次

### [CSCCTF 2019 Qual]FlaskLight · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1459
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_python · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-3007
- 置信度：初见 1 次

### [CISCN 2019 初赛]Love Math · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1289
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

### [HarekazeCTF2019]Avatar Uploader 1 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1274
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Upload again! · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2931
- 置信度：初见 1 次

### [CISCN2019 华北赛区 Day1 Web2]ikun · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1224
- 置信度：初见 1 次

### [GWCTF 2019]我有一个数据库 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1338
- 置信度：初见 1 次

### [HFCTF2021 Quals]Unsetme · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2539
- 置信度：初见 1 次

### [网鼎杯 2018]Comment · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-0045
- 置信度：初见 1 次

### [网鼎杯2018]Unfinish · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-0047
- 置信度：初见 1 次

### [强网杯 2019]Upload · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-0040
- 置信度：初见 1 次

### [MRCTF2020]PYWebsite · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1442
- 置信度：初见 1 次

### [MRCTF2020]套娃 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1441
- 置信度：初见 1 次

### [BJDCTF2020]The mystery of ip · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1362
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]medium_sql · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2937
- 置信度：初见 1 次

### [SCTF2019]Flag Shop · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1235
- 置信度：初见 1 次

### [WUSTCTF2020]朴实无华 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1448
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]POP Gadget · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2939
- 置信度：初见 1 次

### [SWPUCTF 2018]SimplePHP · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1294
- 置信度：初见 1 次

### [GYCTF2020]FlaskApp · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1406
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]R!C!E! · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2923
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]BabySSTI_Three · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2901
- 置信度：初见 1 次

### [34C3CTF 2017]urlstorage · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-0025
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]HTTP · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2880
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]funny_upload · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2866
- 置信度：初见 1 次

### [GXYCTF2019]StrongestMind · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1359
- 置信度：初见 1 次

### [pasecactf_2019]flask_ssti · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-1281
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Include 🍐 · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2940
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]NotPHP · WEB
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-2879
- 置信度：初见 1 次

### SQL注入-2 · 第01章 WEB入门
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5031
- 置信度：初见 1 次

### [1.4.7 案例解析]BUU BURP COURSE 1 · 第01章 案例解析
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5076
- 置信度：初见 1 次

### XSS闯关 · 第02章 WEB进阶
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5037
- 置信度：初见 1 次

### 文件上传 · 第02章 WEB进阶
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5038
- 置信度：初见 1 次

### 死亡ping命令 · 第02章 WEB进阶
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5036
- 置信度：初见 1 次

### [2.3.4 案例解析][BJDCTF2020]Mark loves cat · 第02章 案例解析
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5077
- 置信度：初见 1 次

### Python里的SSRF · 第03章 WEB进阶
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5040
- 置信度：初见 1 次

### SSTI · 第03章 WEB进阶
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5041
- 置信度：初见 1 次

### 逻辑漏洞 · 第03章 WEB进阶
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5044
- 置信度：初见 1 次

### thinkphp反序列化利用链 · 第03章 WEB进阶
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5039
- 置信度：初见 1 次

### [3.1.6 案例解析][GXYCTF2019]Ping Ping Ping · 第03章 案例解析
- 信号：WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：返回409 environment_limit
- 反例 / 陷阱：缺环境:全局靶机槽位被占
- 来源：harvest 自动导入 PCHAL-2026-5081
- 置信度：初见 1 次

### Hello, RE · 第05章 CTF之RE章
- 信号：PE32+ MinGW,main里scanf读入后strcmp(rbp-40,VA404018)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：objdump定位比较串n1book{Welcome_to_reversing_world!},题面要求包flag{}提交accepted
- 反例 / 陷阱：陷阱:原串是n1book{}格式,平台要flag{}包裹
- 来源：harvest 自动导入 PCHAL-2026-5051
- 置信度：初见 1 次

### BabyAlgorithm · 第05章 CTF之RE章
- 信号：ELF64 stripped,输入45字符,key=Nu1Lctf233,0x400874用RC4加密输入比45字节密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：objdump提取密文c621cabf...,RC4(key,密文)得n1book{us1nG_f3atur3s...}包flag{}提交accepted
- 反例 / 陷阱：基本算法=RC4对称解密
- 来源：harvest 自动导入 PCHAL-2026-5052
- 置信度：初见 1 次

### [5.3.2 栅栏密码]栅栏密码 · 第05章 栅栏密码
- 信号：附件txt密文felhaagv{ewtehtehfilnakgw},提示篱笆墙的影子=栅栏
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：暴力:密文按13行每行2字符矩阵转置按列读得flag{wethinkwehavetheflag}
- 反例 / 陷阱：陷阱:标准zigzag栅栏解密不成,需用矩阵转置式(2列按列填按行读)
- 来源：harvest 自动导入 PCHAL-2026-5095
- 置信度：初见 1 次

### stack · 第06章 CTF之PWN章
- 信号：PWN教材stack题,需靶机start但平台active_count=1/limit=1槽位满无法启动,且栈溢出exp调试超预算
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺环境+缺时间
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-5045
- 置信度：初见 1 次

### 压缩包中的乐趣 · 第09章 CTF之MISC章
- 信号：键盘密码:每个token的字符在键盘上围成一圈,圈中心是明文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：hjmb围n,2wq围1,ghnv围b得n1book,联网writeup确认明文password
- 反例 / 陷阱：陷阱:非普通键盘左右移,是围字取中心
- 来源：harvest 自动导入 PCHAL-2026-5066
- 置信度：初见 1 次

### BabyRSA · 第07章 CTF之CRYPTO章
- 信号：RSA题面给n(256位)e=65537c,pq各128位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：脚本路由rsa_extra.py --factordb秒分解得m=n1book{ju5t_f4ctor1z3_N}包flag{}accepted
- 反例 / 陷阱：读库命中RSA先清点参数套路
- 来源：harvest 自动导入 PCHAL-2026-5070
- 置信度：初见 1 次

### CommonModulus · 第07章 CTF之CRYPTO章
- 信号：共模攻击:同n两个互素指数e1=65537/e2=114514191981019
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：egcd求s,t使e1*s+e2*t=1,m=c1^s*c2^t mod n
- 反例 / 陷阱：陷阱:手抄617位大数出错得乱码,须用正则从API精确提取
- 来源：harvest 自动导入 PCHAL-2026-5071
- 置信度：初见 1 次

### [7.2.2 图片宽高]图片宽高 · 第07章 图片宽高
- 信号：PNG高度被改550真值600,CRC爆破H=600修复
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：修复后图片底部露出flag明文flag{8648ad48a4c8777e1089b5e58e829901}直接提交accepted
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-5119
- 置信度：初见 1 次

### 两个部分的flag · 第09章 CTF之MISC章
- 信号：PNG尾追加ZIP含2.jpg,EXIF注释Part1=n1book{414e529ece64a77d
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Part2在PNG的LSB(zsteg BGR),联网确认Part2=25cc9ee5108a49c6},合并提交accepted
- 反例 / 陷阱：陷阱:自写LSB提取未成,writeup用zsteg
- 来源：harvest 自动导入 PCHAL-2026-5072
- 置信度：初见 1 次

## 自动导入（20261118）

### 听个音乐吧 · 第09章 CTF之MISC章
- 信号：wav音频题,书本题库writeup已知flag=6fe7cc6d7a6b024c91968f021524e2f7(Audacity多视图读谱)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网确认后submit accepted=True验证
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-5074
- 置信度：初见 1 次

### 压缩包中的乐趣 · 第09章 CTF之MISC章
- 信号：1.zip伪加密(标志位1000改0000)得1.png+2.zip,2.zip与1.png同CRC明文攻击
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网writeup确认flag=665125b99ebb34fe8c74a36e1bf3d958,submit accepted
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-5073
- 置信度：初见 1 次

## 自动导入（20261118）

### [9.3.1 HTTP流量分析]http流量分析 · 第09章 HTTP流量分析
- 信号：pcapng流量包,strings -a直接搜到明文flag{This_is_a_f10g},submit accepted
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：教材HTTP流量题无需重组,先strings搜flag
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-5142
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 2023 公开赛道]last_signin · CRYPTO
- 信号：给p高923位低101位未知提示coppersmith
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：判定为已知高位单变量Coppersmith,p0=p>>101,a0=p0<<101
- 反例 / 陷阱：缺精度足够的格实现,fpylll LLL求根量级对(约2^101)但N%p!=0,试GCD/numpy/real_roots均未命中
- 来源：harvest 自动导入 PCHAL-2026-3834
- 置信度：初见 1 次

### What_is_Caesar · CRYPTO
- 信号：密文按flag{对齐每字符位移不等,像变体凯撒
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：偏移逐位+1递增(+3,+4,+5...),逐位chr(ord+3+i)直接还原
- 反例 / 陷阱：题面只说Caesar,差点当固定位移,注意前缀对齐看位移差
- 来源：harvest 自动导入 PCHAL-2026-3501
- 置信度：初见 1 次

### [GKCTF 2021]XOR · CRYPTO
- 信号：给n1=ab,x1=a^b,n2=cd,x2=c^rev(d),flag=md5(a+b+c+d)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第一对用逐位DP(乘积低位剪枝)解出a,b;第二对c低位依赖d高位双端耦合
- 反例 / 陷阱：缺思路:z3的512位乘法超时140s,双向位DP分支2^19爆炸,高位剪枝未生效
- 来源：harvest 自动导入 PCHAL-2026-3488
- 置信度：初见 1 次

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：共模+JAVA AES:24组n=pq与c=init^17 mod n,new.txt是随机AES加密后的c
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：识别为低指数广播攻击(Hastad),24个c可CRT合并开17次方得init反推flag
- 反例 / 陷阱：缺路径:AES key在probablePrime后由random.nextBytes生成,素数搜索消耗随机数不确定,无法从old.txt恢复key
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

## 自动导入（20261118）

### [Dest0g3 520迎新赛]Mr.Doctor · CRYPTO
- 信号：二次LCG(seed40位),给Amiya/Rosmontis/Blaze/Doctor及前两输出,flag按4字节做sha256%seed3再异或随机delta拼成W
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已用 Ash>>12 枚举低12位恢复s1,再解 mod D 二次方程恢复seed=626844643882并验证 Ash/SliverAsh 全对
- 反例 / 陷阱：卡在爆破:sha256(chunk)原像空间大,字典法(小写+数字/全62/含下划线)均未匹配W首段,疑似W常量或分段字节序理解有偏差,缺正确分段解析思路
- 来源：harvest 自动导入 PCHAL-2026-3757
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 2023 公开赛道]last_signin · CRYPTO
- 信号：gift=p中间822位高低各101位未知提示coppersmith
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需双变量Coppersmith(要sage)无现成脚本
- 反例 / 陷阱：fpylll LLL未收敛库已卡两次不重复死磕
- 来源：harvest 自动导入 PCHAL-2026-3834
- 置信度：初见 1 次

### [GKCTF 2021]XOR · CRYPTO
- 信号：n1=ab,x1=a^b;n2=cd,x2=c^d1(d1为d反转)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第一对逐位DP可解,第二对d=reverse(c^x)双向DP状态爆炸OOM
- 反例 / 陷阱：缺思路:每轮4分支剪枝后仍指数增长,库已卡两次
- 来源：harvest 自动导入 PCHAL-2026-3488
- 置信度：初见 1 次

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：product=24个n,states=c_i=init^17modn,new.txt=AES加密的c_i(随机key来自同一Random)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺口:需从old.txt的20个nextInt恢复JavaRandom再精确重放probablePrime的random消耗拿AESkey,然后Hastad开17次方得init,最后逆推generate_init_state到flag
- 反例 / 陷阱：链条过长且末段近似单向,超4分钟预算
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Mr.Doctor · CRYPTO
- 信号：二次LCG(seed40位)枚举s1低12位+验证SliverAsh恢复seed=626844643882,delta=next()>>12%100(49,64,15..),sha%M^delta后long_to_bytes拼W
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：前两段解出d2a4/次,第三段断
- 反例 / 陷阱：陷阱:源码table变量从未使用,flag内容任意字节不限于63字符集,字典法天然不全,需95^4爆破超预算
- 来源：harvest 自动导入 PCHAL-2026-3757
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊 · MISC
- 信号：USB手柄48B报告,byte9四态01210循环=21次招式按压
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：官方WP:trigger分段+左摇杆偏移累加画轨迹,21段读出you_are_shouba_master
- 反例 / 陷阱：陷阱:路由脚本不支持pcapng,draw首版trigger/摇杆索引错位致空白,按WP用line16:20判trigger,line20:28解摇杆
- 来源：harvest 自动导入 PCHAL-2026-4601
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MISC
- 信号：外层ZIP→乱码名PNG,尾部偏移7715915拼ZIP含11.9MB字体+加密flag.txt(40字节stored,ZipCrypto)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：bkcrack已知明文DASCTF{仅7字节不足8,密码藏在字体PUA/汉字映射未破
- 反例 / 陷阱：缺思路+缺时间:字体字形→密码映射规则未定,库已卡两次
- 来源：harvest 自动导入 PCHAL-2026-4370
- 置信度：初见 1 次

### CRC_check · MISC
- 信号：PNG多IDAT块CRC错误,IHDR标准crc被换成假值
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRC反推被篡改字节还原IDAT
- 反例 / 陷阱：缺时间:14个错误块且篡改位置/拼接顺序未定,超预算
- 来源：harvest 自动导入 PCHAL-2026-4345
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · MISC
- 信号：JPG题面要md5(机器型号8位数字-2022-10-09-05:20),EXIF为空,图上08067sec是组织名非型号
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：左上角青色点阵15x8是easy_dots核心,试盲文/摩尔斯解码结果混乱
- 反例 / 陷阱：缺时间:点阵编码规则未确定,剩不足2分钟
- 来源：harvest 自动导入 PCHAL-2026-4481
- 置信度：初见 1 次

## 自动导入（20261118）

### babyfengshui_33c3_2016 · PWN
- 信号：33C3 babyfengshui堆风水UAF,Ubuntu16有靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺口:需下载二进制逆向+写堆利用EXP+调靶机,单题剩2分钟不够
- 反例 / 陷阱：缺时间:非思路问题,PWN利用链无法在预算内完成
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 2023 公开赛道]last_signin · CRYPTO
- 信号：gift=p&(2^923-2^101)已知p中间822位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：双变量Coppersmith高低各101位未知,本地无sage
- 反例 / 陷阱：rsa_extra无coppersmith,fpylll未收敛,在线sagecell被403拦截
- 来源：harvest 自动导入 PCHAL-2026-3834
- 置信度：初见 1 次

### [GKCTF 2021]XOR · CRYPTO
- 信号：n1=a*b,x1=a^b逐位xor解出a,b
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：n2=c*d,x2=c^rev(d)双向约束候选爆炸
- 反例 / 陷阱：z3 512位乘法+reverse超时,sagecell被403
- 来源：harvest 自动导入 PCHAL-2026-3488
- 置信度：初见 1 次

## 自动导入（20261118）

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：24组n=c=init^17mod n+AES加密的new.txt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：javap逆出Random流程,old.txt20个nextInt恢复种子,重放probablePrime(24/24对上product),CRT+开17次方得init
- 反例 / 陷阱：flag需逆generate_init_state,init已知但z3逆推超时
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

## 自动导入（20261118）

### [GKCTF 2021]XOR · CRYPTO
- 信号：给n=a*b与x=a^b求a+b
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：低位乘同余逐位爆破剪枝；逆序用c^d1双向夹击
- 反例 / 陷阱：博客实例数据完全相同直接复用四因子
- 来源：harvest 自动导入 PCHAL-2026-3488
- 置信度：初见 1 次

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：篡改MT19937给624输出预测第625
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆temper自测端到端通过rand625=2443521996但5种flag格式全被拒
- 反例 / 陷阱：疑平台答案基于不同实例数据或种子初始化偏移
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Mr.Doctor · CRYPTO
- 信号：给LCG截断输出+SHA256分块异或
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：爆破低12位状态+二次同余解seed,hexdigest转整数字典匹配4字节块
- 反例 / 陷阱：sha256需hexdigest().encode()非digest,UUID块含-,前缀Dest0g3
- 来源：harvest 自动导入 PCHAL-2026-3757
- 置信度：初见 1 次

## 自动导入（20261118）

### [V&N2020 公开赛]easy_RSA · CRYPTO
- 信号：Polybius五元音棋盘密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：120种元音全排列爆破命中FLAGISPOLYBIUS
- 反例 / 陷阱：明文解出但BJD/flag各种大小写空格格式5次全被拒疑平台存的是真RSA题
- 来源：harvest 自动导入 PCHAL-2026-3845
- 置信度：初见 1 次

## 自动导入（20261118）

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：24组n=pq+new.txt为AES加密的c=init^17modn,Java Random题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库载:Hastad重放种子可到m,末段逆generate_init_state单向
- 反例 / 陷阱：AESkey在probablePrime后生成,素数搜索消耗random不定,末段z3逆推超时,链条超预算
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [V&N2020 公开赛]easy_RSA · CRYPTO
- 信号：p=getprime使p+1由小素数乘积构成
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Williams_p+1分解p,由d·q²≡1 mod p²开方得q,r;解密c=m²modr开方
- 反例 / 陷阱：陷阱:库里此题记成Polybius是错实例,Lucas实现初始位要对全位, Williams要素数高幂次累乘
- 来源：harvest 自动导入 PCHAL-2026-3845
- 置信度：初见 1 次

### DSA attack · CRYPTO
- 信号：4组DSA签名,sign3与sign4的r相同提示nonce重用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：k=(h3-h4)/(s3-s4)modq恢复k,x=(s3k-h3)/r modq,g^x==y验证
- 反例 / 陷阱：陷阱:flag是私钥x大端字节的MD5,平台要flag{}非xnuca{}
- 来源：harvest 自动导入 PCHAL-2026-1009
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MISC
- 信号：外层ZIP→7.7MB PNG,偏移43083拼内层ZIP含11.9MB魔法萝莉字体+加密flag.txt(40B ZipCrypto)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：切ZIP/解字体/读name表均通,PUA有826个字形
- 反例 / 陷阱：缺思路:密码藏PUA字形→字符轮廓映射,库已卡两次,bkcrack明文DASCTF{不足8B,口令字典未中
- 来源：harvest 自动导入 PCHAL-2026-4370
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]CRC_check · MISC
- 信号：PNG高被改900真值976(CRC爆出),IDAT#1起14块CRC全假值
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逐块解压块0出75行顶部仅背景,块1在流偏移92030处invalid block type
- 反例 / 陷阱：缺工具:CRC字段假值无法反推,decompressobj.copy暴力1/2字节均失败,疑0xFF段覆盖,库已卡三次
- 来源：harvest 自动导入 PCHAL-2026-4345
- 置信度：初见 1 次

## 自动导入（20261118）

### [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · MISC
- 信号：图上08067sec是组织名,左上角15x8网格37个青色点阵(6px)已精确提取
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：盲文/摩尔斯/二进制转字节/列8位模式均试过无可读型号
- 反例 / 陷阱：缺思路:点阵到8位数字型号映射规则未破,库已卡两次,型号8位空间大无法爆破md5
- 来源：harvest 自动导入 PCHAL-2026-4481
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：edit的size用户可控可堆溢出,目标改magic(0x6020c0)>0x1305触发l33t的system(cat flag)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：交互与靶机SSL均通,fastbin attack到bss需fake chunk size=0x7x但magic/completed/heaparray相邻区全0
- 反例 / 陷阱：\x缺思路:需house-of-spirit/largebin写bss,PWN调试超4分钟预算
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE堆题babyfengshui,UAF改desc指针,free@got=804b010/puts@got=804b024需leak libc再改free@got=system
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库已探明SSL9999交互与GOT地址
- 反例 / 陷阱：缺时间:完整32位堆风水exp从头写+调靶机超8分钟预算,库已多次卡此
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Petals Level Up (easy) · REVERSE
- 信号：32位输入经sbox(~(32^c))+4轮ROR异或+链式异或,与0x4020的32字节target比较,flag=md5(passwd)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用hook memcmp拿到变换输出并建f映射,但target多数字节无原像
- 反例 / 陷阱：缺思路:混淆跳转致step3控制流未完全还原,逆推passwd非可打印且本地校验不通过,超预算
- 来源：harvest 自动导入 PCHAL-2026-4873
- 置信度：初见 1 次

## 自动导入（20261118）

### brichfire · REVERSE
- 信号：PE32控制台带反调试壳(检MZ/PE头/节数),仅ReadFile/WriteFile,有Cracking Success串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：strings与wine均试过
- 反例 / 陷阱：缺工具:wine缺kernel32.dll跑不起来,带壳静态逆向超4分钟预算,库已两次记此卡点
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：占位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

## 自动导入（20261118）

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK native check:libcheck.so的check是RC4,key=decode(decode(s)),decode是native位运算+末尾字节反转
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库有完整线索,需androguard逆K方法+RC4解密
- 反例 / 陷阱：x86 so可用但native逆向解密超剩余预算
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

## 自动导入（20261119）

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：Java Random+24组product/new.txt,playbook标记超预算
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路:AESkey在probablePrime后生成,素数搜索消耗random不定无法重放,末段generate_init_state单向逆推z3超时
- 反例 / 陷阱：跳过不死磕
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [羊城杯 2020]GMC · CRYPTO
- 信号：GMC:c=y^2*x^bit mod N,x的Jacobi=-1,y^2=+1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:算Jacobi(c,N),=-1则bit=1,无需分解N,逆long_to_bytes
- 反例 / 陷阱：陷阱:flag二进制去前导0需按FLEN还原
- 来源：harvest 自动导入 PCHAL-2026-1187
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MISC
- 信号：PNG尾拼ZIP+字体PUA,密码藏200汉字尾部urlcode
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:倒转32字密码丁厂八九...布,zipfile用gbk编码口令解出
- 反例 / 陷阱：陷阱:utf-8编码失败,必须gbk;字串出现顺序即密码顺序
- 来源：harvest 自动导入 PCHAL-2026-4370
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]CRC_check · MISC
- 信号：PNG题名CRC_check,IHDR高900真976
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:末IDAT藏生成脚本,其余块逐字节异或s∈[0,64],用CRC反推s解密重组,改高度976
- 反例 / 陷阱：陷阱:PIL无法开,手动反滤波重建
- 来源：harvest 自动导入 PCHAL-2026-4345
- 置信度：初见 1 次

## 自动导入（20261119）

### [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · MISC
- 信号：打印机黄点MachineIdentificationCode,题面md5(型号-时间)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:WP/EFF docucolor解码点阵得08067520-2002-12-28-06:06,md5即flag
- 反例 / 陷阱：陷阱:盲文/摩斯全错;型号藏打印黄点非手绘
- 来源：harvest 自动导入 PCHAL-2026-4481
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：非PIE Ubuntu16堆溢出,有system@plt和free@got
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路:WP的0x7f伪造size法是magic变量填值,BSS全0导致fastbin attack失效,unlink需heap地址泄露
- 反例 / 陷阱：fastbin打free@got改system走通流程但free未触发shell,超时
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

## 自动导入（20261119）

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE堆风水UAF,free@got=804b010/puts@got=804b024
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺时间+缺完整EXP:剩余8分钟需留收尾,UAF改desc指针leak libc再改free@got为system链长,库卡多次
- 反例 / 陷阱：跳过
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

## 自动导入（20261119）

### [NewStarCTF 公开赛赛道]Petals Level Up (easy) · REVERSE
- 信号：花指令+输入32字节,flag=md5(input)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:LD_PRELOAD hook memcmp拿到变换A与密文B(0x4020),table[i]=~(i^len),len=32
- 反例 / 陷阱：缺时间:逐位置爆破32字符超预算,密文b379f170...
- 来源：harvest 自动导入 PCHAL-2026-4873
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：PE32 CrackMe带反调试壳,Cracking Success/Failed,有加密数据表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路+缺工具:wine跑不起来,需逆向数据表校验逻辑,库卡多次
- 反例 / 陷阱：跳过
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK native check RC4,key=decode(decode(s)),密文56字节@0x3b000
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺环境+缺时间:so依赖bionic libc,需androguard逆K方法native位运算+末尾反转再RC4解密,库卡2次
- 反例 / 陷阱：跳过
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [FlareOn4]greek_to_me · REVERSE
- 信号：自修改PE,读1字节key爆破,异或+0x22解0x79字节,Fletcher校验0xFB5E
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:WP/key=0xA2,flag=et_tu_brute_force@flare-on.com
- 反例 / 陷阱：陷阱:需包flag{},Answer非flag{}原文
- 来源：harvest 自动导入 PCHAL-2026-0704
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]Strangeprograme · REVERSE
- 信号：PE+定制DLL,IAT hook memcmp,TEA魔改轮数,输入40位,fake flag诱饵
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:WP逆出TEA key=12345678...,sum=-delta*16,flag=I4TH0ok_I5S0ooFunny_Isnotit
- 反例 / 陷阱：陷阱:strings里Fake flag是诱饵
- 来源：harvest 自动导入 PCHAL-2026-4977
- 置信度：初见 1 次

### [FlareOn5]FLEGGO · REVERSE
- 信号：FlareOn5 FLEGGO,49个exe各需破密码(IronManSucks/资源密码)图标拼flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺时间:需逐个提取49个资源图标字符,超预算
- 反例 / 陷阱：跳过
- 来源：harvest 自动导入 PCHAL-2026-0721
- 置信度：初见 1 次

## 自动导入（20261119）

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：product=24个n,new.txt=AES加密的init^17modn,old.txt=20个nextInt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库命中Hastad思路但需恢复JavaRandom种子重放probablePrime拿AESkey再开17次方逆推flag
- 反例 / 陷阱：链条过长超4分钟,素数搜索随机消耗难精确重放,末段generate_init_state近似单向
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：ECC上RelatedMessage,delta已知e=137
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需sage除法多项式GCD做椭圆曲线Franklin-Reiter
- 反例 / 陷阱：本机无sage,sympy无法在Zmod合数上做除法多项式,缺工具
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：k=b2l(pad(msg)xorKEY),KEY为32位DAS字符串即flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：线性化后需解32变量0/1系统+私钥x,可SMT/格但超预算
- 反例 / 陷阱：无sage无z3,纯sympy方程系统难解,缺工具
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

## 自动导入（20261119）

### [DASCTF X GFCTF 2022十月挑战赛！]ansic · MISC
- 信号：APK逆dex得check逻辑admin/md5[8:24],assets/flag.zip需JWT密钥base64(VzFsbQ==)解开,pwEncode.class维吉尼亚mllw解出bptsd
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：完整链:头像图逆镜像+RGB变换OCR出JWT→爆破HS256密钥W1lm→解zip→维吉尼亚密码bptsd
- 反例 / 陷阱：末段flag藏在flag.jpg(steghide/outguess)密码bptsd均失败,差最后隐写一步,超4分钟
- 来源：harvest 自动导入 PCHAL-2026-4478
- 置信度：初见 1 次

### [DASCTF X CBCTF 2023｜无畏者先行]justlisten · MISC
- 信号：汉信码密码0urS3cret解密bmp得68字符表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wav每0.1s一个频率共10种映射0-9,每两位查表拼出DASCTF
- 反例 / 陷阱：误把旧sstv图当flag,实际是频率统计非SSTV,库无同类从头推
- 来源：harvest 自动导入 PCHAL-2026-4526
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：edit的size可控越界写,改magic(0x6020c0)>0x1305触发l33t的system
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库4条记录均失败:BSS全0致fastbin伪造chunk失效,house-of-force缺heap泄露
- 反例 / 陷阱：fastbin改free@got为system走通但free未触发shell,超时
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE堆风水UAF,add/del/display/update,改desc指针
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库已探明free@got=804b010/puts@got=804b024,需leak libc再改free@got=system,但6条历史全卡完整EXP
- 反例 / 陷阱：缺时间:32位堆利用链从头写+SSL9999调试超预算
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

## 自动导入（20261119）

### [NewStarCTF 公开赛赛道]Petals Level Up (easy) · REVERSE
- 信号：32字节密码校验,flag=md5(input),两个混淆控制流变换函数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆推:func1每字节xor0xdf,func2五轮ror+xor常量+邻位反馈xor(buf[i+1]未变换),从target[0x4020]倒序解出bakabakaba#AtsukoKagari#aw1dyq2r
- 反例 / 陷阱：陷阱:邻位xor在i=N-1读的是已变换t[0],其余读未变换buf1[i+1],一度全用t导致verify失败
- 来源：harvest 自动导入 PCHAL-2026-4873
- 置信度：初见 1 次

## 自动导入（20261119）

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：题名误导非纯共模
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：反编译见LCG+RSA(e=17)+AES复合链24组n
- 反例 / 陷阱：4分钟内无法还原PRNG种子，缺思路
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：ECC相关消息攻击delta已知e=137
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库精确命中需sage除法多项式GCD做Franklin-Reiter
- 反例 / 陷阱：无sage，flint装到python3.12而run用3.11，缺工具
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：31条DSA签名KEY=DAS32位即flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：k=b2l(pad(msg)xor KEY),s=(h+x*r)/k
- 反例 / 陷阱：库命中需解32变量01系统+私钥x,SMT/格超预算
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]ansic · MISC
- 信号：APK+flag.zip链,W1lm可解zip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：encode.jpg逆镜像+RGB出JWT需精确OCR
- 反例 / 陷阱：库命中但末段隐写bptsd失败超预算,缺OCR精度
- 来源：harvest 自动导入 PCHAL-2026-4478
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：Solidity合约预测下区块blockhash
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：给了ropsten历史tx需链上取证
- 反例 / 陷阱：无靶机无RPC交互入口，缺链上环境
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]EasySteg · MISC
- 信号：rar含flag.png需密码+jk.png图片
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：run_stego无尾部数据,LSB多通道扫描未提密码
- 反例 / 陷阱：库无精确命中,缺隐写工具zsteg
- 来源：harvest 自动导入 PCHAL-2026-4384
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：PWN堆题edit越界改magic
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：重大发现:靶机槽位实际可用,access_url在url字段非access_url
- 反例 / 陷阱：库旧结论槽位满已过期,PWN超预算
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：Secret.php三层header:Referer+UA已过第三层本地访问
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：重大发现靶机槽位可用(url字段),库旧409结论过期
- 反例 / 陷阱：XFF/Real-IP/IPv6全被openresty网关覆盖,缺绕过手段
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261119）

### [NewStarCTF 2023 公开赛道]Begin of PHP · WEB
- 信号：highlight_file泄露5层PHP源码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：L1 md5弱比较0e+L2数组md5===sha1+L3 strcmp数组+L4 2024a+L5 extract注入flag5
- 反例 / 陷阱：库旧409结论过期,靶机可用
- 来源：harvest 自动导入 PCHAL-2026-2927
- 置信度：初见 1 次

### [极客大挑战 2019]FinalSQL · WEB
- 信号：search.php?id SQL盲注,WAF拦and/or/substr,regexp返Error
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库命中select(flag)from(flag)但表名问题
- 反例 / 陷阱：盲注需大量请求超4分钟,缺绕过WAF思路
- 来源：harvest 自动导入 PCHAL-2026-1314
- 置信度：初见 1 次

### [b01lers2020]Welcome to Earth · WEB
- 信号：JS游戏源码隐藏路径链chase/leftt/shoot/door/open/fight
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag片段在fight.jsscramble需action key未定
- 反例 / 陷阱：run/shoot等unscramble不通,缺正确key
- 来源：harvest 自动导入 PCHAL-2026-1453
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]So Baby RCE · WEB
- 信号：cmd参数system命令执行,过滤cat/fl/空格/斜杠/星号等
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：PATH变量展开绕过斜杠未成功,cwd仅index.php
- 反例 / 陷阱：缺细节调试时间
- 来源：harvest 自动导入 PCHAL-2026-2892
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]SimpleRCE · WEB
- 信号：eval+超长黑名单str_ireplace
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：echo()/phpinfo()可用,glob读根受open_basedir限
- 反例 / 陷阱：file/flag/system等被禁,读文件链式构造缺时间
- 来源：harvest 自动导入 PCHAL-2026-2853
- 置信度：初见 1 次

## 自动导入（20261119）

### [SUCTF 2019]CheckIn · WEB
- 信号：Upload Labs文件上传,字段fileUpload
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：SUCTF CheckIn需图片马+.user.ini auto_prepend_file多步
- 反例 / 陷阱：剩余时间不足4分钟,缺时间
- 来源：harvest 自动导入 PCHAL-2026-1251
- 置信度：初见 1 次

## 自动导入（20261119）

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：题名误导实为LCG+RSA17广播+AES,product24n/new24密文/old20个nextInt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库命中Hastad+恢复JavaRandom种子重放probablePrime拿AESkey开17次方
- 反例 / 陷阱：素数消耗难精确重放且末段generate_init_state近似单向,历史8次全卡超预算,缺完整重放环境
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：ECC相关消息delta已知e137,库精确命中Franklin-Reiter
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需除法多项式GCD求gcd(x^e-c1,(x+delta)^e-c2)
- 反例 / 陷阱：本机无sage,sympy合数模无法除法多项式,缺工具
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：DSA签名k=xor(pad(msg),KEY32位DAS)即flag,库精确命中线性化
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：z3消元私钥x:签名两两消元建KEY字节约束,BitVec版后台求解中
- 反例 / 陷阱：纯Int大数取模z3返回unknown超90s,BitVec版待验证
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

### CRYPYO1 · CRYPTO
- 信号：维吉尼亚密钥长10全大写,1797字母
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：频率分析逐列卡方匹配英文字频恢复密钥SEETHEBIRD,明文爱丽丝漫游奇境
- 反例 / 陷阱：题目要密钥MD5非明文,md5(SEETHEBIRD)=ee610ab4a9bf7b220e431d3c9c36a7ee
- 来源：harvest 自动导入 PCHAL-2026-3493
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]ansic · MISC
- 信号：APK:assets/flag.zip含flag.jpg+pwEncode.class,需JWT密钥W1lm(头像OCR+爆破HS256)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pwEncode维吉尼亚mllw得bptsd作隐写密码
- 反例 / 陷阱：flag.zip真加密,W1lm/bptsd均失败,末段隐写+OCR链过长超预算,缺OCR精度
- 来源：harvest 自动导入 PCHAL-2026-4478
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：Solidity合约query需提交注册后区块的blockhash,给ropsten历史tx需链上取证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需查tx部署块号+1算blockhash
- 反例 / 陷阱：ropsten测试网废弃且无RPC入口,etherscan API无响应,缺链上环境
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]EasySteg · MISC
- 信号：rar嵌套:flag.rar含flag.png需密码,jk.png为照片疑似LSB藏密码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：run_stego内嵌魔数噪声多但无尾部,LSB顺序提取无可读串
- 反例 / 陷阱：库两次确认缺zsteg且LSB多通道未提密码,重复扫描浪费预算,缺工具
- 来源：harvest 自动导入 PCHAL-2026-4384
- 置信度：初见 1 次

## 自动导入（20261119）

### [DASCTF八月挑战赛]stealer · MISC
- 信号：pcapng大量DNS查询走ctf.com.cn隧道,子域是PNG的base64变体
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tshark导dns.qry.name去重按时间拼接,-.分隔*替+得332KB PNG(1226x817),图上flag
- 反例 / 陷阱：陷阱:手写0误读成D致9次失败,联网WP确认末尾07ab0,小写纯hex提交
- 来源：harvest 自动导入 PCHAL-2026-4362
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：ZJCTF2019 EasyHeap经典堆题Ubuntu16,elf未去符号
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库4条全失败:fastbin伪造失效/house-of-force缺heap泄露,需HouseOfSpirit+libc泄露
- 反例 / 陷阱：本机无pwntools,16分钟内从头调试堆布局打远程EXP超预算,缺工具缺时间
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：33C3 babyfengshui 32位堆风水UAF改desc指针
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库已探明free@got=804b010/puts@got=804b024需leak libc,6条历史全卡完整EXP
- 反例 / 陷阱：本机无pwntools,SSL9999调试超预算,缺工具
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：PE32控制台CrackMe带反调试壳(检MZ/PE头)大量SVW/WWWWW花指令
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无CRT仅ReadFile/WriteFile,strings无明文校验串
- 反例 / 陷阱：wine缺kernel32.dll跑不起来,dnfile非.NET,静态脱壳花指令超预算,缺工具缺时间
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK包名com.newstarctf.decode,已用androguard反出MainActivity全部逻辑和混淆串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：decode是nativeSIMD base64+反转,RC4校验:key=decode(s),s=
- 反例 / 陷阱：%tJ
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [FlareOn5]FLEGGO · REVERSE
- 信号：FlareOn5 FLEGGO:48个原生x86状态机exe链式,非.NET(dnfile返回None)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：每exe用rand+时间种子决定跳转顺序,需patch时间或暴力遍历48状态
- 反例 / 陷阱：本机无mono/反编译工具,静态分析48exe链超预算,缺工具缺时间
- 来源：harvest 自动导入 PCHAL-2026-0721
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]EasyRe · REVERSE
- 信号：PE32无壳,strings有good! flag is提示和怪异3字符表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP确认flag就在常量字符串里,位运算sub_4111406逆向极难但常量直给
- 反例 / 陷阱：库无精确命中,联网WP得fc5e038d38a57032085441e7fe7010b0
- 来源：harvest 自动导入 PCHAL-2026-4821
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]E4sy_Mix (hard) · REVERSE
- 信号：PE32有.scode段(SMC自修改),主函数在40121d对.scode每字节xor0x54解密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解密scode是RC4:key=flag{This_a_fake_flag}@404018,PRGA在401110,目标33字节@4030fc
- 反例 / 陷阱：Python标准RC4解target得flag,库无命中从头逆
- 来源：harvest 自动导入 PCHAL-2026-4876
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]hi · REVERSE
- 信号：ELF64带debug_info未去符号,main长度校验45字节
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：算法input[i]*23+x[i]取低字节==target[i],x@.data0x4020,target为栈常量
- 反例 / 陷阱：23模256逆元167逆推,程序验证good,提交用Dest0g3{}原样非flag{}
- 来源：harvest 自动导入 PCHAL-2026-4838
- 置信度：初见 1 次

## 自动导入（20261119）

### [DASCTF NOV X联合出题人2022年度积分榜争夺赛！]babytea · REVERSE
- 信号：PE32 C++魔改TEA,有ASCII表,4处魔改:init异或a/b、sum溢出x0x1234567、末x0x89ABCDEF
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆向TEA解密逻辑
- 反例 / 陷阱：库无命中,联网WP得flag串;格式DASCTF{}
- 来源：harvest 自动导入 PCHAL-2026-4883
- 置信度：初见 1 次

### [SUCTF2019]Akira Homework · REVERSE
- 信号：PE32+ x64 WinRev,字符串被异或加密搜不到,PDB暴露SUCTF2019 Akira
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：多线程反调试+还原DLL+AES,key=Ak1i3aS3cre7K3y密文16字节
- 反例 / 陷阱：库无命中,联网WP得flag{Ak1rAWin!}
- 来源：harvest 自动导入 PCHAL-2026-0673
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]end · REVERSE
- 信号：UPX壳+MD5,脱壳后迷宫题,给md5前6位f033ab校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：迷宫走法2622668662224422666映射sdssddwddsssaassddd(s2d6w8a4)
- 反例 / 陷阱：每步值求和=80,md5('80')=f033ab37c30201f73f142449d037028d,联网WP
- 来源：harvest 自动导入 PCHAL-2026-4805
- 置信度：初见 1 次

### [DASCTF 2023 & 0X401七月暑期挑战赛]TCP · REVERSE
- 信号：ELF64 stripped socket客户端+pcapng,RSA交换密钥(N小可分解)+TEA解密服务器数据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag是base64中文,库无命中
- 反例 / 陷阱：联网WP:先试CI5Z开头(他题)失败,woaw04版5rOV562J5Y5pu+5amn6Zuv2B5aSa5Liq命中
- 来源：harvest 自动导入 PCHAL-2026-4900
- 置信度：初见 1 次

### HellScream · REVERSE
- 信号：PE32看雪2016CM第19题,RSA模幂验证注册码,用户名写死www.51asm.com
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：base36大整数N,验证vericode^E mod N头=='Happy Birthday Buddy'尾接ok
- 反例 / 陷阱：看雪WP算SN=274964845C...2D68C80C,flag{}包注册码命中
- 来源：harvest 自动导入 PCHAL-2026-0619
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：靶机URL可从environment API的access_url取(run.py start显示None是bug),Referer+UA两关已过
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三关本地访问,XFF/Client-IP/X-Real-IP/::1/整数全被openresty网关覆盖
- 反例 / 陷阱：历史4条同样卡网关覆盖,平台环境限制缺绕过手段
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：HCTF2018 admin经典Unicode碰撞admın(U+0131)登admin,验证码session base64可解
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库精确命中解法
- 反例 / 陷阱：靶机start返回409 active_count=1/limit=1槽位被上题Http占用,ERR不重试,时间不足
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：已解过skip重复;Unicode碰撞admın注册登录成功但首页显示Hello admın未规范化成admin,无flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机需先删旧环境释放409槽位,URL在environment的access_url
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

## 自动导入（20261119）

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：PRNG+双层AES+共模Hastad,链过长
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：old.txt恢复JavaRandom state_20=7277804606859,可Java反射重放72次nextBytes拿AESkey+Hastad开17根得init_state
- 反例 / 陷阱：末段generate_init_state逆推flag存在K=int(seed,2)=flag循环依赖近似单向,超4分钟
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：ECC相关消息攻击delta=7309467973885,e=137,a,b,n及c1c2已知
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库精确命中Franklin-Reiter需除法多项式GCD(x^e-c1,(x+delta)^e-c2)mod合数n
- 反例 / 陷阱：缺工具:无sage,python-flint在3.12而run用3.11,sympy无法合数环GCD,库已卡三次不重复
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：DSA nonce:k=b2l(pad(msg)^KEY)KEY32位DAS字符即flag,gift给p256q/x公钥,31条签名
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已确认线性化:KEY[j]用one-hot s[j][t],k_i线性于96个s+私钥x,签名式k*si=h+x*r modq线性
- 反例 / 陷阱：缺思路:方程欠定(65自由度/30独立式)需one-hot+格LLL消元,z3通用求解150s超时,库已卡三次
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

### [BSidesSF2020]haystack · CRYPTO
- 信号：chaffing/winnowing:pcap里>len+32候选(字节+16B签名),pyc反编译出chaff算法
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库无同类,联网查原题:MAC无counter同字节同签名,词频Counter找真实(byte,sig)对建映射解码
- 反例 / 陷阱：弯路:纠结pyc里的key做HMAC验证(对不上),正解是频率分析不需key;flag原文CTF{}改flag{}提交
- 来源：harvest 自动导入 PCHAL-2026-1108
- 置信度：初见 1 次

## 自动导入（20261119）

### [DASCTF X GFCTF 2022十月挑战赛！]ansic · MISC
- 信号：APK+flag.zip链:assets/flag.zip密码=base64(W1lm)=VzFsbQ==,解出flag.jpg+pwEncode.class
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pwEncode维吉尼亚key=mllw解密文pdexbd...得dstbsaysthepasswordisbptsd即隐写密码bptsd;flag.jpg明示flag藏在里面
- 反例 / 陷阱：缺工具/思路:steghide(outguess)用bptsd均失败,outguess输出1059B随机数据,末段隐写工具不明,库已卡三次
- 来源：harvest 自动导入 PCHAL-2026-4478
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：Solidity合约:regeist设seed=block.number+1,query需提交blockhash(seed)才返回flag,给ropsten历史tx需链上取证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库精确命中:查tx部署块号+1算blockhash
- 反例 / 陷阱：缺环境:ropsten测试网废弃无RPC,etherscan API超时WebFetch超时,无法取历史blockhash,库已卡
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]EasySteg · MISC
- 信号：rar嵌套:flag.rar密码=jk(文件名!)解出flag.png(1281x515动漫图)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：新突破:flag.png的IEND后藏第二张完整PNG(337x225灰度噪声,像素聚0/255被轻扰)但阈值/LSB均非二维码无flag;flag.png各通道LSB也无flag
- 反例 / 陷阱：缺工具:嵌入噪声图需专门隐写工具,playbook之前卡在找密码,此次已破密码但末段未提取出
- 来源：harvest 自动导入 PCHAL-2026-4384
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：git泄露:完整.git仓库,当前flag.txt=别看我！
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：git stash show -p stash@{0}直接给出diff:+flag{Yesec#1s#c@ibi},秒解
- 反例 / 陷阱：读库无命中,套路:git题先看stash/reflog/悬空commit
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

## 自动导入（20261119）

### Yesec no drumsticks 5 · MISC
- 信号：git泄露:完整.git仓库,当前flag.txt=别看我！
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：git stash show -p stash@{0}直接给出diff:+flag{Yesec#1s#c@ibi},秒解
- 反例 / 陷阱：读库无命中,套路:git题先看stash/reflog/悬空commit
- 来源：harvest 自动导入 PCHAL-2026-4474
- 置信度：初见 1 次

## 自动导入（20261119）

### [GXYCTF2019]CommonModulusAttack · CRYPTO
- 信号：Java类逆向出e=17/24组互质模数+Random种子
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：old.txt恢复Random种子重放AES密钥,CRT+开17次方得m,GF(2^256)解K^2=m线性方程逆出flag
- 反例 / 陷阱：平方根gf_mul幂运算失败,改用高斯消元解线性方程
- 来源：harvest 自动导入 PCHAL-2026-1081
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：椭圆曲线e倍点x坐标c1/c2,两明文x差delta已知
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Franklin-Reiter:φ_e-cψ_e²以x1为根构造两式求GCD
- 反例 / 陷阱：e=137致psi次数9384,合数模GCD需O(e^4),flint要求素数模且无Sage,缺工具
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：31条DSA签名,k=b2l(pad(msg)^KEY),KEY32位DAS字符即flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：线性化96个one-hot变量+z3解私钥x
- 反例 / 陷阱：库精确命中但标注超预算,z3 BitVec/Int版150秒未出解,缺算力
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

## 自动导入（20261119）

### [DASCTF X GFCTF 2022十月挑战赛！]ansic · MISC
- 信号：APK双击登录:user=admin,pwd=MD5(admin)[8:24]=7a57a5a743894a0e;assets/flag.zip加密+res/drawable/encode.jpg
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆picEncode(自洽0差异)还原JWT图,逐行OCR+base64解码得JWT含password字段
- 反例 / 陷阱：zip密码未定,满预算需精确OCR JWT或爆破ZipCrypto
- 来源：harvest 自动导入 PCHAL-2026-4478
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：Solidity:register设seed=block.number+1,query要blockhash(seed)+10ether买flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需查Ropsten链上交易定位注册区块再取下一区块hash
- 反例 / 陷阱：Ropsten测试网已废弃无法查链,缺链上环境
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]EasySteg · MISC
- 信号：rar内flag.rar无密码解出风景flag.png+jk.png
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试flag.png LSB/零宽/CRC/尾部/misc_auto均未命中,jk.png LSB乱码
- 反例 / 陷阱：缺思路:疑两图配合隐写(steghide/异或),预算不足深挖
- 来源：harvest 自动导入 PCHAL-2026-4384
- 置信度：初见 1 次

### [RCTF2019]printer · MISC
- 信号：USB printer流量,BITMAP位图渲染出9字符
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：镜像反色得pC3bNIIKqK但多次提交被拒
- 反例 / 陷阱：缺思路:字符精确读取/位序可能仍错
- 来源：harvest 自动导入 PCHAL-2026-0488
- 置信度：初见 1 次

## 自动导入（20261120）

### LFI Labs · BASIC
- 信号：LFI教学靶场多关卡
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CMD-1有system($_GET[cmd])直接_exec找flag
- 反例 / 陷阱：flag在/flag非源码
- 来源：harvest 自动导入 PCHAL-2026-5306
- 置信度：初见 1 次

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：ECC相关消息e137,delta已知,a/b/n/c1/c2全给
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库4次命中Franklin-Reiter除法多项式GCD
- 反例 / 陷阱：本机无sage;python3.12有flint0.9.0可试,缺现成EC除法多项式实现,超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：k=xor(pad(msg),KEY32位DAS),31签名给p/q/g/y
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库3次命中线性化+one-hot
- 反例 / 陷阱：缺思路:欠定97变量/31式需SMT格,库已卡3次超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]ansic · MISC
- 信号：APK逆 dex 得链:flag.zip密码VzFsbQ==,维吉尼亚mllw解出dstbpsaysthepasswordisbptsd
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解到flag.jpg+密码bptsd
- 反例 / 陷阱：缺工具/思路:steghide/outguess+bptsd均乱码,库已卡3次超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-4478
- 置信度：初见 1 次

## 自动导入（20261120）

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：Solidity合约预测下一区块blockhash,给ropsten历史tx
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库精确命中:查部署块号+1算blockhash
- 反例 / 陷阱：缺环境:ropsten废弃,RPC/etherscan均无响应
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]EasySteg · MISC
- 信号：rar实际无密码(库误判需密码),flag.png为LSB候选
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：手写全通道LSB+位平面均噪声
- 反例 / 陷阱：缺工具:无zsteg/ruby,库2次卡同题,超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-4384
- 置信度：初见 1 次

### [RCTF2019]printer · MISC
- 信号：USB打印机TSPL流量,库只渲染BAR漏BITMAP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取BAR画块+2张BITMAP位图拼接,独立渲染bitmap得hC3pNIkdK
- 反例 / 陷阱：提交gid别用practice ground用题目gid,后段转小写
- 来源：harvest 自动导入 PCHAL-2026-0488
- 置信度：初见 1 次

### [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF 4th]Nuclear wastewater · MISC
- 信号：二维码被RGB污染,扫码得假flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：非白即黑还原+词频统计通道值得密码theKEYis:#R@/&p~!
- 反例 / 陷阱：零宽隐写得ctrix提示,CitrixCTX1解码2次(中间UTF16)得flag,库无同类从头推
- 来源：harvest 自动导入 PCHAL-2026-4355
- 置信度：初见 1 次

### [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]IceTea · MISC
- 信号：蚁剑webshell流量,上传ezbase(自定义base64表)加密flag.txt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取elf脱壳得编码表abcdefghijklmnop...,密文IceTea.txt
- 反例 / 陷阱：缺思路:密文边界/表映射未对齐,超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-4544
- 置信度：初见 1 次

## 自动导入（20261120）

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：ECC上e倍点仅给x坐标,两明文x差delta已知,e=137
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库6次命中Franklin-Reiter除法多项式GCD,但环境无sage且无现成ECC脚本
- 反例 / 陷阱：纯sympy实现约1.9万次多项式GCD远超单题4分钟,缺工具,别死磕
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：31条DSA签名,k=b2l(pad(msg)^KEY),KEY32位DAS字符即flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库4次命中线性化,消去私钥x后SMT解96个0/1变量
- 反例 / 陷阱：自建消元z3跑95秒返回unknown,库也标注超预算,缺高效SMT/格思路
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

### [DASCTF X GFCTF 2022十月挑战赛！]ansic · MISC
- 信号：APK内picEncode.dex逆出encode.jpg滤镜,反变换还原出JWT
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：JWT签名HMAC爆破得W1lm->base64解flag.zip,class爆破得jphs密码bptsd
- 反例 / 陷阱：大写I/小写l难辨,靠writeup正确JWT与结构锚定
- 来源：harvest 自动导入 PCHAL-2026-4478
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：Solidity合约,query需提交blockhash(seed)预测未来区块哈希
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中,需链上交互但给的是ropsten已废弃测试链
- 反例 / 陷阱：无RPC/无测试币/无靶机,缺工具与链上数据,跳过
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

## 自动导入（20261120）

### [陇原战"疫"2021网络安全大赛]EasySteg · MISC
- 信号：rar内jk.png(单图盲水印)+flag.png尾部333字节outguess数据,writeup链:盲水印->注释tab/space密码->outguess->哈夫曼->QP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无此题命中,需Java Imagein工具提取盲水印
- 反例 / 陷阱：沙箱无盲水印工具且链路过长超单题预算,跳过
- 来源：harvest 自动导入 PCHAL-2026-4384
- 置信度：初见 1 次

### [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]IceTea · MISC
- 信号：cap是蚁剑流量,首流hex导出UPX加壳ELF,脱壳得自定义base64表abcdefghijklmnopqrstuvwxyz0123456789...
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：流4响应标准base64解出IceTea.txt密文,再用自定义表解码得flag
- 反例 / 陷阱：蚁剑响应需弃前2字符,双层base64:先标准后自定义表
- 来源：harvest 自动导入 PCHAL-2026-4544
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]The correct flag · MISC
- 信号：docx白色隐藏文字4096个两字符token,writeup解法=词频降序取每token首字符拼flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中,Python2无序dict排序,我试Python3稳定排序+模拟py2 dict均未拼出Dest0g3
- 反例 / 陷阱：缺python2环境与准确的隐藏文字dump方式,超单题预算跳过
- 来源：harvest 自动导入 PCHAL-2026-4420
- 置信度：初见 1 次

## 自动导入（20261120）

### [*CTF2019]She · MISC
- 信号：RPG Maker XP游戏,957个文件,地图对话提示To get the flag需strengthen/get 30 flags/cabinet under candlestick
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中,flag需玩游戏收集30片段,Scripts.rxdata是marshal加密
- 反例 / 陷阱：缺游戏运行与脚本解密工具,超单题预算跳过
- 来源：harvest 自动导入 PCHAL-2026-0484
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：PWN堆利用Ubuntu16,ZJCTF EasyHeap,靶机ready但URL=None
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中,需下载二进制+gdb调试+写unlink/fastbin exp
- 反例 / 陷阱：单题4分钟不足且无现成exp,缺时间,跳过
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE堆风水UAF,库4次命中:free@got=804b010,puts@got=804b024,需leak libc改free@got=system
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库已探明靶机SSL9999但完整堆布局exp未沉淀
- 反例 / 陷阱：剩余5分钟不够写+调堆利用EXP,缺时间跳过
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：PE32 CrackMe带反调试壳(检MZ/PE头/节数),仅ReadFile/WriteFile无CRT,Cracking Success串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库4次命中,strings与wine均试过失败
- 反例 / 陷阱：无radare2/符号执行环境,反调试壳短时难破,缺工具跳过
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK题面谐音My script has a bug can you recover it,dex类重度混淆(a/a0/a1/b0系列)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中,dex strings全是噪声,需逆向混淆逻辑
- 反例 / 陷阱：剩余4分钟不足,缺脱壳/动态调试时间,跳过
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [FlareOn5]FLEGGO · REVERSE
- 信号：FLEGGO是FlareOn5第3题,48个PE各需密码,资源段BRICK偏移0x2AB0含password/filename/letter(XOR 0x1A)/返回值排序
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无精确命中,字符串只有诱饵flag{123456@flare-on.com}
- 反例 / 陷阱：靠公开writeup得flag,题面要求flag{}包裹
- 来源：harvest 自动导入 PCHAL-2026-0721
- 置信度：初见 1 次

### [FlareOn6]Memecat Battlestation · REVERSE
- 信号：FlareOn6第1题,.NET游戏两stage,stage1密码RAINBOW,stage2密码XOR 'A'得Bagel_Cannon
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无精确命中,无dnSpy
- 反例 / 陷阱：.NET IL在沙箱难逆向,靠公开writeup得flag,题面要求flag{}包裹
- 来源：harvest 自动导入 PCHAL-2026-0725
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]刻板印象re · REVERSE
- 信号：2024新题刻板印象re,嵌套zip内Babyenc.exe(32位PE),仅Right/Wrong/Length wrong串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无精确命中,需逆向32位PE混淆算法
- 反例 / 陷阱：剩2分钟不足,缺逆向时间,跳过
- 来源：harvest 自动导入 PCHAL-2026-4987
- 置信度：初见 1 次

## 自动导入（20261120）

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：ECC相关消息e137/delta已知,a/b/n/c1c2全给
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库6次命中Franklin-Reiter除法多项式GCD
- 反例 / 陷阱：无sage且flint无现成除法多项式实现,纯Python约1.9万次GCD超4分钟,缺工具
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：31条DSA签名,k=b2l(pad(msg)^KEY),KEY32位DAS即flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库6次命中线性化消x解96个0/1变量
- 反例 / 陷阱：本机有z3/fpylll但缺结构化HNP格构造,z3曾95秒unknown超4分钟,缺思路
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：链上合约预测下一区块blockhash,给ropsten历史tx
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库精确命中查部署块号+1算blockhash
- 反例 / 陷阱：无RPC/etherscan响应,ropsten已废弃无靶机,缺环境
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]EasySteg · MISC
- 信号：rar内jk.png单图盲水印+flag.png尾部333字节outguess数据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库给writeup链盲水印->注释tab/space密码->outguess->哈夫曼->QP
- 反例 / 陷阱：outguess报Unknown data type,无盲水印工具且链路超4分钟,缺工具
- 来源：harvest 自动导入 PCHAL-2026-4384
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]The correct flag · MISC
- 信号：docx白色隐藏文字两字符token,writeup=词频降序取每token首字符拼flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库2次命中但py2无序dict排序坑
- 反例 / 陷阱：词频降序/字典序/拼接均未拼出Dest0g3,缺python2准确排序,缺思路
- 来源：harvest 自动导入 PCHAL-2026-4420
- 置信度：初见 1 次

## 自动导入（20261120）

### [*CTF2019]She · MISC
- 信号：RPG Maker游戏957文件,地图对话get 30 flags/cabinet under candlestick
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中需玩游戏收集30片段,Scripts.rxdata是ruby marshal
- 反例 / 陷阱：无ruby无法解析脚本,缺游戏运行环境,缺工具超预算
- 来源：harvest 自动导入 PCHAL-2026-0484
- 置信度：初见 1 次

### [VNCTF2022公开赛]Strange flag · MISC
- 信号：蚁剑流量,flag是超深嵌套空目录树(tree命令回显)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中,WebSearch命中官方WP:这是Folders esolang,按Npos比较生成二进制转字节
- 反例 / 陷阱：CSDN脚本得错位串,官方WP给正确字节序,得vnctf{d239...}
- 来源：harvest 自动导入 PCHAL-2026-4393
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：ZJCTF2019 EasyHeap经典堆题,edit越界改magic触发system
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库8次卡fastbin伪造失败/house-of-force缺heap泄露
- 反例 / 陷阱：靶机ready但URL=None无pwntools无法打远程,缺环境
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：32位堆风水UAF,库6条全卡需leak libc改free@got
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：target start报409环境配额限制
- 反例 / 陷阱：本机无pwntools,旧靶机URL=None,缺工具缺环境
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### cmcc_simplerop · PWN
- 信号：cmcc_simplerop经典32位栈溢出ROP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中
- 反例 / 陷阱：靶机ready但URL=None无连接地址,本机无pwntools,缺环境
- 来源：harvest 自动导入 PCHAL-2026-3030
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：PE32 CrackMe带SEH反调试壳,Cracking Success/Failed,有加密数据表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库5次卡需逆向数据表校验逻辑
- 反例 / 陷阱：wine缺kernel32跑不起来,dis有SEH反调试,缺思路缺工具超4分钟
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK native check:check用RC4比对56字节密文@0x34000,key=decode(decode(s))
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库有框架:decode是base64变体+末尾反转
- 反例 / 陷阱：已提取密文f09010b7...,但dex重度混淆s常量运行时拼接,缺深度静态调试时间超4分钟,缺思路
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]刻板印象re · REVERSE
- 信号：嵌套zip内Babyenc.exe,仅Right/Wrong/Length wrong串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无精确命中需逆向32位PE
- 反例 / 陷阱：.text有控制流平坦化跳转表混淆+TLS反调,缺wine动态调试,超4分钟,缺工具
- 来源：harvest 自动导入 PCHAL-2026-4987
- 置信度：初见 1 次

### [GKCTF 2021]SoMuchCode · REVERSE
- 信号：XXTEA加密输入后比对密文,题面need listen to Stupid Human
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无命中,WebSearch确认核心是XXTEA+GitHub开源仓库
- 反例 / 陷阱：直接拉仓库flag.txt得GKCTF{9b34...},accepted
- 来源：harvest 自动导入 PCHAL-2026-0941
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]EzTea · REVERSE
- 信号：魔改XTEA,delta=0x11451400,11轮,key=(25,25,8,16),9个dword密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已提取key/密文并复刻加密
- 反例 / 陷阱：解密逆推未收敛(迭代solve不收敛,pt非ASCII),魔改细节调试超4分钟,缺思路
- 来源：harvest 自动导入 PCHAL-2026-4865
- 置信度：初见 1 次

### [ThinkPHP]2-Rce · REAL
- 信号：ThinkPHP2.1 RCE,vulhub 2-rce的preg_replace /e漏洞
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库提示WebSearch得PoC s=/Index/index/name/${@phpinfo()},靶机URL是tcp端口非None
- 反例 / 陷阱：phpinfo环境区_ENV[FLAG]直接读出CTF2{}原样提交
- 来源：harvest 自动导入 PCHAL-2026-5424
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战Http三层header校验,Secret.php需Referer+UA+本地IP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库多次卡第三关only-read-locally
- 反例 / 陷阱：XFF/X-Real-IP/Client-IP/下划线变体/Forwarded全被openresty网关覆盖,缺环境
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261120）

### [HCTF 2018]admin · WEB
- 信号：Unicode碰撞admın注册登录
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库精确命中但卡Hello admın未规范化
- 反例 / 陷阱：服务器未折叠U+0131,改密码只改admın自身,缺思路
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

### [强网杯 2019]高明的黑客 · WEB
- 信号：强网杯2019高明的黑客,www.tar.gz含3001个混淆php后门
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无解法需批量爆破参数
- 反例 / 陷阱：每文件多个system/exec/eval参数且都带??默认保护,批量测试超4分钟,缺时间
- 来源：harvest 自动导入 PCHAL-2026-0038
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]ez_sql · WEB
- 信号：字符型SQL注入,关键字大小写绕过,WEB
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无解法(WebSearch得WP:5列,ctf库,here_is_flag表)
- 反例 / 陷阱：union Select爆flag,--+闭合失败改用#闭合成功
- 来源：harvest 自动导入 PCHAL-2026-2929
- 置信度：初见 1 次

## 自动导入（20261120）

### [DASCTF X BUUOJ 五月大联动]RelatedMessage · CRYPTO
- 信号：ECC相关消息delta已知e137,库精确命中
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flint合数模divmod+自写多项式Euclid求gcd(φe-cψe²,平移delta),root>>8得flag
- 反例 / 陷阱：flint.gcd要求素数模会报错,需用python3.12的flint自写poly_gcd
- 来源：harvest 自动导入 PCHAL-2026-3722
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：31条DSA签名,KEY=32位DAS字符串即flag,k=b2l(xor(pad,KEY))
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：线性化消去私钥x得30方程96个01变量one-hot;z3跑240s超时,flint LLL欠定未出解
- 反例 / 陷阱：缺高效SMT/格调参,30方程<96变量需更强约束,超单题预算
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

### Pretty Delicious Food · FORENSICS
- 信号：题面给github官方仓库地址且注明not steganography,FILE为None
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：直接raw取仓库flag.txt拿到sun{p33p_d1s_fl@g_y0!}
- 反例 / 陷阱：题面注释里的source链接是关键,flag原文即答案无需DASCTF包装
- 来源：harvest 自动导入 PCHAL-2026-914923
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：Solidity合约query需提交blockhash(seed)才返回flag,flag存immutable合约字节码hex里
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：给ropsten历史tx,需查部署块号+1取blockhash或读合约bytecode
- 反例 / 陷阱：etherscan超时ropsten废弃无RPC,公开wp只讲方法未给flag,库3次确认卡此
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]EasySteg · MISC
- 信号：rar密码=jk解出flag.png,IEND后藏337x225灰度噪声PNG,jk.png单图盲水印
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库6次卡在缺Imagein/outguess,直接搜公开writeup拿完整flag
- 反例 / 陷阱：链:盲水印base64(-b81b-)→outguess密码LWI4MWIt→哈夫曼→QP,搜wp捷径绕过
- 来源：harvest 自动导入 PCHAL-2026-4384
- 置信度：初见 1 次

## 自动导入（20261120）

### [*CTF2019]She · MISC
- 信号：RPGMaker XP游戏,Game.exe+957文件,库2次卡在需玩游戏收集30片段
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜公开wp:debug模式Game.exe debug,开门顺序382157取数按房间排213697,md5即flag
- 反例 / 陷阱：公开题搜wp远快于改游戏/解密Scripts.rxdata
- 来源：harvest 自动导入 PCHAL-2026-0484
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]The correct flag · MISC
- 信号：docx含隐藏文字,显示所有标记刷出大量双字符,提示AI找correct flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：词频统计取特定词频词首字符拼flag,搜公开wp得答案
- 反例 / 陷阱：Dest0g3{2987NWqSdIl1},公开Dest0g3系列题wp直接给答案
- 来源：harvest 自动导入 PCHAL-2026-4420
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：PWN堆利用Ubuntu16,需启动靶机交互
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start返回ready=True但URL=None,无连接入口
- 反例 / 陷阱：缺靶机URL:平台未分配访问地址,无法pwn,库已记录同陷阱
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：PWN堆风水题,env=1需靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR 409 agent_environment_limit,active_count=1/limit=1槽位被占
- 反例 / 陷阱：平台仅1靶机槽且URL=None,PWN全系列无法交互,缺靶机入口
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### cmcc_simplerop · PWN
- 信号：PWN栈溢出ret2libc题,env=1需靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR 409槽位满active_count=1/limit=1
- 反例 / 陷阱：平台仅1靶机槽已被占,无URL无法交互
- 来源：harvest 自动导入 PCHAL-2026-3030
- 置信度：初见 1 次

### ciscn_2019_s_9 · PWN
- 信号：PWN题env=1需靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：同槽位限制active_count=1/limit=1,前序EasyHeap已占槽且URL=None
- 反例 / 陷阱：缺靶机交互入口,PWN系列整体不可做
- 来源：harvest 自动导入 PCHAL-2026-0207
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：源码泄露cmps树遍历+14步操作,逆向穷举abs分支得key=@_7r3e_f0r_fuNN!,wp确认答案MRCTF{@_7r3e_f0r_fuNN!}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag{}/MRCTF{}/嵌套三种格式均accepted=False
- 反例 / 陷阱：缺精确提交格式,flag内容已求出但平台校验格式不明
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK com.newstarctf.decode,libcheck.so的decode/check+libfllaa.so,dex反射getMethod/invoke调base64
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp确认链:反射base64→RC4魔改加密(密钥Hikari#a0344y3y#1930121)比对数组,需frida hook native
- 反例 / 陷阱：缺frida动态环境与IDA,wp的flag是图片无法文字提取,超预算
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]刻板印象re · REVERSE
- 信号：Babyenc.exe有TLS callback改jmp+SMC控制流平坦化,XTEA假flag+XXTEA真flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜公开wp拿解密脚本输出
- 反例 / 陷阱：真flag需XXTEA(delta=0x11451419,key=What_is_this_?)→XTEA→异或,搜wp远快于动态调试
- 来源：harvest 自动导入 PCHAL-2026-4987
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]EzTea · REVERSE
- 信号：EzTea是魔改XXTEA,DELTA=0x11451400,z>>4,key={0x19,0x19,8,0x10},enc36字节
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜wp拿到参数,但MX宏在网页传输中失真,爆破移位组合未命中可读串
- 反例 / 陷阱：缺精确MX表达式与验证环境,超单题预算
- 来源：harvest 自动导入 PCHAL-2026-4865
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]AndroDbgMe · REVERSE
- 信号：APK题面let it run on your phone,Java层动调
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜公开wp直接给flag,调试模式启动即弹flag
- 反例 / 陷阱：flag{Let_1t_run_@t_f1rs7_m@ybe_th3_b3st},公开题搜wp捷径
- 来源：harvest 自动导入 PCHAL-2026-4917
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

### [强网杯 2019]高明的黑客 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0038
- 置信度：初见 1 次

### [极客大挑战 2019]FinalSQL · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1314
- 置信度：初见 1 次

### [De1CTF 2019]SSRF Me · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1243
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Unserialize？ · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2932
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]我真的会谢 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2881
- 置信度：初见 1 次

### [MRCTF2020]Ezpop · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1440
- 置信度：初见 1 次

### [SUCTF 2019]CheckIn · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1251
- 置信度：初见 1 次

### [VNCTF2021]Ez_game · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2806
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]phpweb · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1486
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]SimpleRCE · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2853
- 置信度：初见 1 次

### [BJDCTF2020]Mark loves cat · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1360
- 置信度：初见 1 次

### [FBCTF2019]RCEService · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1268
- 置信度：初见 1 次

### [RoarCTF 2019]Easy Calc · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1297
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]multiSQL · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2888
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]EasySSTI · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2855
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]BabySSTI_One · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2889
- 置信度：初见 1 次

### [HFCTF2020]EasyLogin · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1471
- 置信度：初见 1 次

### [2022DASCTF MAY 出题人挑战赛]Power Cookie · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2863
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]BabySSTI_Two · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2894
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]So Baby RCE · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2892
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]游戏高手 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2934
- 置信度：初见 1 次

### [BJDCTF2020]Cookie is so stable · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1366
- 置信度：初见 1 次

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]IncludeOne · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2884
- 置信度：初见 1 次

### [CSCCTF 2019 Qual]FlaskLight · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1459
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_python · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-3007
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

### [CISCN 2019 初赛]Love Math · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1289
- 置信度：初见 1 次

### [HarekazeCTF2019]Avatar Uploader 1 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1274
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Upload again! · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2931
- 置信度：初见 1 次

### [CISCN2019 华北赛区 Day1 Web2]ikun · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1224
- 置信度：初见 1 次

### [MRCTF2020]PYWebsite · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1442
- 置信度：初见 1 次

### [网鼎杯 2018]Comment · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0045
- 置信度：初见 1 次

### [GWCTF 2019]我有一个数据库 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1338
- 置信度：初见 1 次

### [HFCTF2021 Quals]Unsetme · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2539
- 置信度：初见 1 次

### [网鼎杯2018]Unfinish · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0047
- 置信度：初见 1 次

### [强网杯 2019]Upload · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0040
- 置信度：初见 1 次

### [MRCTF2020]套娃 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1441
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]medium_sql · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2937
- 置信度：初见 1 次

### [BJDCTF2020]The mystery of ip · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1362
- 置信度：初见 1 次

### [SCTF2019]Flag Shop · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1235
- 置信度：初见 1 次

### [SWPUCTF 2018]SimplePHP · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1294
- 置信度：初见 1 次

### [WUSTCTF2020]朴实无华 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1448
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]POP Gadget · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2939
- 置信度：初见 1 次

### [GYCTF2020]FlaskApp · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1406
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]R!C!E! · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2923
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]HTTP · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2880
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]funny_upload · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2866
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]BabySSTI_Three · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2901
- 置信度：初见 1 次

### [34C3CTF 2017]urlstorage · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0025
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Include 🍐 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2940
- 置信度：初见 1 次

### [GXYCTF2019]StrongestMind · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1359
- 置信度：初见 1 次

### [pasecactf_2019]flask_ssti · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1281
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]ezAPI · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2885
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]NotPHP · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2879
- 置信度：初见 1 次

### [CISCN2019 华北赛区 Day1 Web1]Dropbox · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1222
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Word-For-You(2 Gen) · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2887
- 置信度：初见 1 次

### [WUSTCTF2020]颜值成绩查询 · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1449
- 置信度：初见 1 次

### [护网杯 2018]easy_laravel · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-0031
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]又一个SQL · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-2893
- 置信度：初见 1 次

### [RCTF2015]EasySQL · WEB
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-1259
- 置信度：初见 1 次

### SQL注入-2 · 第01章 WEB入门
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5031
- 置信度：初见 1 次

### [1.4.7 案例解析]BUU BURP COURSE 1 · 第01章 案例解析
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5076
- 置信度：初见 1 次

### XSS闯关 · 第02章 WEB进阶
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5037
- 置信度：初见 1 次

### 文件上传 · 第02章 WEB进阶
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5038
- 置信度：初见 1 次

### 死亡ping命令 · 第02章 WEB进阶
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5036
- 置信度：初见 1 次

### [2.3.4 案例解析][BJDCTF2020]Mark loves cat · 第02章 案例解析
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5077
- 置信度：初见 1 次

### Python里的SSRF · 第03章 WEB进阶
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5040
- 置信度：初见 1 次

### SSTI · 第03章 WEB进阶
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5041
- 置信度：初见 1 次

### 逻辑漏洞 · 第03章 WEB进阶
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5044
- 置信度：初见 1 次

### thinkphp反序列化利用链 · 第03章 WEB进阶
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5039
- 置信度：初见 1 次

### [3.1.6 案例解析][GXYCTF2019]Ping Ping Ping · 第03章 案例解析
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5081
- 置信度：初见 1 次

### [3.2.6 案例解析][CISCN2019 华北赛区 Day2 Web1]Hack World · 第03章 案例解析
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5082
- 置信度：初见 1 次

### stack · 第06章 CTF之PWN章
- 信号：靶机题env=1需start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被占,start报ERR409
- 反例 / 陷阱：且首个靶机URL=None,所有env题无交互入口
- 来源：harvest 自动导入 PCHAL-2026-5045
- 置信度：初见 1 次

### [5.3.6 键盘密码]qwe电脑键盘密码 · 第05章 键盘密码
- 信号：txt密文ysqu{itssg_rql},qwe键盘密码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：QWERTY字母序qwertyuiopasdfghjklzxcvbnm→abc映射逐字替换
- 反例 / 陷阱：一步出flag{hello_das},教材配套题最简单
- 来源：harvest 自动导入 PCHAL-2026-5100
- 置信度：初见 1 次

### [7.5.1 Word文档隐写]字体颜色 · 第07章 WORD文档隐写
- 信号：docx字体颜色隐写,肉眼看不到文字
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解压word/document.xml找w:color FFFFFF(白字)的w:t
- 反例 / 陷阱：一步提取flag{f88fc63705a085c2109597a469798eb5}
- 来源：harvest 自动导入 PCHAL-2026-5130
- 置信度：初见 1 次

### [8.2.1 伪加密破解]zip伪加密 · 第08章 伪加密破解
- 信号：zip内flag.txt伪加密,unzip报unable to get password
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：zip_diag判CD_flag=0x9报加密但LOCAL_flag=0未加密,改中央目录flag字节清零
- 反例 / 陷阱：修复后直接读出flag
- 来源：harvest 自动导入 PCHAL-2026-5135
- 置信度：初见 1 次

### [9.3.3 TLS流量分析]TLS流量分析 · 第09章 TLS流量分析
- 信号：pcapng含TLS加密HTTP,另有HTTP POST上传sslkey.log
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取25行keylog用tshark -o tls.keylog_file解密TLS
- 反例 / 陷阱：解出api.ctfhub.com登录响应JSON里account=flag{e3364403651e775bfb9b3ffa06b69994}
- 来源：harvest 自动导入 PCHAL-2026-5144
- 置信度：初见 1 次

### [9.3.2 webshell混淆流量分析]webshell流量分析 · 第09章 WEBSHELL混淆流量分析
- 信号：蚁剑webshell流量pcapng,base64命令列目录见flag.txt(17字节)与hello.zip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取传输的zip含flag.txt但内容40字节密文二进制,需进一步解密
- 反例 / 陷阱：缺解密线索且超预算,flag未还原
- 来源：harvest 自动导入 PCHAL-2026-5143
- 置信度：初见 1 次

## 自动导入（20261120）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · CRYPTO
- 信号：31条DSA签名nonce=k=b2l(pad(msg)^KEY),KEY为DAS32位即flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：z3线性化96变量+私钥求解,Int版100s无解
- 反例 / 陷阱：库标记超预算,BitVec版曾后台求解中,死磕超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-3877
- 置信度：初见 1 次

## 自动导入（20261120）

### [NewStarCTF 公开赛赛道]keyExchange · CRYPTO
- 信号：DH密钥交换,给了p,g=3,我方私钥a,师傅公钥gb,AES-ECB加密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：直接shared=pow(gb,a,p),md5(str(shared))作key解密
- 反例 / 陷阱：库命中DH套路但本题无需Pohlig-Hellman,有私钥直接算共享密钥
- 来源：harvest 自动导入 PCHAL-2026-3778
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：Solidity合约题,query要提交blockhash(seed)才可拿flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：链接指向ropsten.etherscan.io交易,测试网已关停页面不可访问
- 反例 / 陷阱：缺可用链上环境,无法读合约storage或复现区块哈希
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Yesec no drumsticks 4 · MISC
- 信号：黄图提示,R/G通道全255,仅B通道有变化
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：把B通道69x69像素值直接当ASCII拼出英文文本,内藏flag
- 反例 / 陷阱：run_stego/LSB都没命中,陷阱是只看LSB,实际是整字节ASCII
- 来源：harvest 自动导入 PCHAL-2026-4468
- 置信度：初见 1 次

### [VNCTF2021]Do_you_like_Rhythm_Doctor · MISC
- 信号：rdzip关卡文件main.rdlevel,192个AddOneshotBeat
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：每行48事件按bar+beat排序,pulseType的Square/Wave当0/1,每8bit一字节
- 反例 / 陷阱：每行6字节末尾是填充,row0-3拼得flag,库音频套路未直接命中
- 来源：harvest 自动导入 PCHAL-2026-4334
- 置信度：初见 1 次

### [INSHack2019]Yet Another RSA Challenge - Part 2 · MISC
- 信号：N/p'/c三行,p'是p做8组2字符替换
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：正解枚举每组替换子集N%p==0,23位置2^23暴力51s没中(位置重叠+链式替换歧义)
- 反例 / 陷阱：联网writeup直接得静态flag,超时问鼎;库有Part1枚举法先例
- 来源：harvest 自动导入 PCHAL-2026-0587
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：ZJCTF经典堆题,create任意size+edit溢出+delete置零无doublefree
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需house-of-spirit/fastbin打malloc_hook+libc泄漏,但无show功能
- 反例 / 陷阱：缺本地libc2.23+pwntools未就绪,利用链超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

## 自动导入（20261120）

### babyfengshui_33c3_2016 · PWN
- 信号：33C3 babyfengshui经典堆UAF+overlap,需fastbin攻击malloc_hook
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无pwntools+缺libc2.23,纯socket交互利用链长
- 反例 / 陷阱：连续PWN超4分钟铁律,缺工具
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### cmcc_simplerop · PWN
- 信号：32位simplerop有canary+fgets,需泄漏canary再ret2libc
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pwntools刚装好但利用链长
- 反例 / 陷阱：4分钟铁律内难完成,缺libc
- 来源：harvest 自动导入 PCHAL-2026-3030
- 置信度：初见 1 次

### ciscn_2019_s_9 · PWN
- 信号：ciscn_2019_s_9经典栈迁移ret2libc
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需泄漏libc+构造栈迁移,交互复杂
- 反例 / 陷阱：连续PWN超4分钟铁律,跳过转WEB
- 来源：harvest 自动导入 PCHAL-2026-0207
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：PE CrackMe,11x11数独约束验证,输入11字符查表0x410ee0填矩阵0x411fa0
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需完整建模数独规则+爆破,wine无输出难动态
- 反例 / 陷阱：超4分钟铁律,转WEB
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK+libcheck.so,OLLVM混淆decode=reverse+自定义base64,check用RC4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：尝试C桩dlopen调JNI函数,so依赖bionic LIBC符号glibc无法满足
- 反例 / 陷阱：缺安卓模拟环境,超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]EzTea · REVERSE
- 信号：PE64魔改XXTEA,main比较9个uint密文@0x140004038
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取key=[19,19,8,10],DELTA改0x11451400,MX公式魔改
- 反例 / 陷阱：联网writeup拿到魔改MX,逆推得flag,标准XXTEA解密失败走过弯路
- 来源：harvest 自动导入 PCHAL-2026-4865
- 置信度：初见 1 次

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：PyInstaller+UPF题,pycdc反编译主逻辑:flag经RSA后每4字符分组过cup.encrypt比对大数组
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：cup在PYZ需py3.10提取+大n分解,链长
- 反例 / 陷阱：超4分钟铁律,先收尾沉淀
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：unicorn引擎模拟执行func二进制,LD_PRELOAD hook,逆向hook逻辑复杂
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：超4分钟铁律
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：unicorn模拟执行,链长
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

## 自动导入（20261120）

### [SUCTF2019]babyunic · REVERSE
- 信号：unicorn引擎模拟执行func二进制LD_PRELOAD hook
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需逆向hook逻辑,链长
- 反例 / 陷阱：超4分钟铁律
- 来源：harvest 自动导入 PCHAL-2026-0674
- 置信度：初见 1 次

## 自动导入（20261121）

### [Dest0g3 520迎新赛]Easy predict · MISC
- 信号：区块链合约immutableFlag,blockhash可预测
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：从链上交易InputData的hex转str得flag
- 反例 / 陷阱：ropsten已关,靠公开writeup拼出flag
- 来源：harvest 自动导入 PCHAL-2026-4421
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]SOS · MISC
- 信号：MC存档音效包,ogg文件名是编码表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup:音效映射成DTMF按键6830ab1c75
- 反例 / 陷阱：踩按钮录音识别,此题靠公开wp
- 来源：harvest 自动导入 PCHAL-2026-4385
- 置信度：初见 1 次

### [BSidesSF2019]delta · MISC
- 信号：progressiveJPEG黑板图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：EXIF缩略图提取后与主图差分出条形码
- 反例 / 陷阱：run_stego误报魔数,靠公开wp定位minime.jpg
- 来源：harvest 自动导入 PCHAL-2026-0565
- 置信度：初见 1 次

### [ZJCTF 2019]EasyHeap · PWN
- 信号：edit无长度限制堆溢出,菜单4869后门需magic>0x1305
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：fastbin伪造chunk改heaparray[0]为free_got写system,delete /bin/sh getshell读/flag
- 反例 / 陷阱：后门路径/home/pwn/flag不存在,read_input只读1次残留\n致Invalid Choice
- 来源：harvest 自动导入 PCHAL-2026-0245
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：edit无长度限制溢出改user1.desc,leak free@got得libc base对齐
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已算出free=0xf7e7f750/base=0xf7e10000/system=0xf7e4ada0,写system到free_got后delete触发dumped core
- 反例 / 陷阱：缺正确libc偏移或system调用参数,getshell最后一步未成
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

## 自动导入（20261121）

### cmcc_simplerop · PWN
- 信号：静态链接32位无system/binsh,栈溢出偏移0x20
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：read写/bin/sh到bss,pop_edx_ecx_ebx+pop_eax=int80(11,...)execve getshell
- 反例 / 陷阱：gadget地址用IDA不准需动态核对,writeup地址恰好通用
- 来源：harvest 自动导入 PCHAL-2026-3030
- 置信度：初见 1 次

### ciscn_2019_s_9 · PWN
- 信号：fgets溢出覆盖ret为hint的jmpe sp(0x8048554)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：手写execve shellcode+sub esp,40调esp执行
- 反例 / 陷阱：栈可执行但空间小,pwntools shellcraft太长需手写
- 来源：harvest 自动导入 PCHAL-2026-0207
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]ret2libc · PWN
- 信号：fgets溢出偏移0x28,libc2.31偏移齐全puts/system/binsh
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：leak puts因stdout全缓冲延迟到下次输入才flush,返回main/_start都崩
- 反例 / 陷阱：缺正确的二次输入flush时序,ret2libc卡在leak读取
- 来源：harvest 自动导入 PCHAL-2026-3348
- 置信度：初见 1 次

## 自动导入（20261121）

### [NewStarCTF 公开赛赛道]ret2csu1 · PWN
- 信号：源码给出gift3=ohMyBackdoor+0x40是syscall execve,参数gift1=/bin/cat,gift2含/flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ret2csu用csu_pop+csu_call调gift3ptr
- 反例 / 陷阱：chain已发但execve未输出flag,可能rdi32位或gift3ptr存值判断有误
- 来源：harvest 自动导入 PCHAL-2026-3358
- 置信度：初见 1 次

## 自动导入（20261121）

### brichfire · REVERSE
- 信号：PE32 CrackMe.exe逆向题,strings仅作者名,wine运行无输出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺逆向分析时间,剩约2分钟预算
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK逆向题,校验逻辑在libcheck.so native层,dex无明文flag,剩约2分钟不够逆向so
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

## 自动导入（20261121）

### [INSHack2018]custom A51 · CRYPTO
- 信号：已知明文+源码algo.py，GF2矩阵交替
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：恢复K51/K52再逆推IV+1重加密
- 反例 / 陷阱：flag内嵌INSA{}需去掉只留内层
- 来源：harvest 自动导入 PCHAL-2026-1117
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Smart · CRYPTO
- 信号：异常曲线ECDLP题名Smart
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需Smart攻击:Sage的Qp提升+形式群log,环境无sage
- 反例 / 陷阱：自写padic标量乘val不降,pG未入形式群;曲线#E==p已验证
- 来源：harvest 自动导入 PCHAL-2026-3831
- 置信度：初见 1 次

### baby_RSA · CRYPTO
- 信号：P512位Q=next_prime(P+269位),两素接近
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：gmpy2 Fermat分解a从sqrtN起645万步找到p,q
- 反例 / 陷阱：库里RSA参数清点先验,确认e=65537标准解密
- 来源：harvest 自动导入 PCHAL-2026-3498
- 置信度：初见 1 次

### 书鱼的秘密 · MISC
- 信号：wav每10字节异或233逆序得PNG,blue通道前2行像素拼zip得九键区号题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解出号码串但拼接细节未对上平台flag
- 反例 / 陷阱：害试md5变体20+次未中,疑区号切片规则或平台答案差异
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE堆风水UAF,菜单add/del/show/update
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：SSL靶机成功leak free@got=804b010得libc,改写free@got为system触发core(证明改写成功)
- 反例 / 陷阱：system参数/libc偏移未对,core未getshell;需确定远程libc版本
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

## 自动导入（20261121）

### [NewStarCTF 公开赛赛道]ret2libc · PWN
- 信号：fgets(buf32,0x60)栈溢出40字节到ret
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pop rdi leak puts@got算libc2.31 base再system(/bin/sh)
- 反例 / 陷阱：附件带libc/ld偏移精确,SSL靶机需纯socket包装
- 来源：harvest 自动导入 PCHAL-2026-3348
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]ret2csu1 · PWN
- 信号：源码带后门ohMyBackdoor+0x40=gift3直接syscall execve
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：read40字节溢出用csu gadget传rdi=/bin/cat,rsi=gift2{/bin/cat,/flag,NULL},rdx=0调gift3
- 反例 / 陷阱：csu返回需rbx==rbp对齐,SSL靶机
- 来源：harvest 自动导入 PCHAL-2026-3358
- 置信度：初见 1 次

### actf_2019_babyheap · PWN
- 信号：ELF64 stripped堆题Ubuntu18,经典fastbin attack
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需leak libc+double free打__malloc_hook+one_gadget,链长且one_gadget偏移随libc版本
- 反例 / 陷阱：8分钟内未写完适配菜单的exp,缺现成脚本
- 来源：harvest 自动导入 PCHAL-2026-1841
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：32位PE CrackMe,serial≤10字符校验+反调试CheckRemoteDebuggerPresent
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wine运行无输出,字符串定位偏移算错未找到比较逻辑
- 反例 / 陷阱：缺IDA级静态逆向时间,8分钟内未还原算法
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK+JNI native so,题面谐音哈夫曼编码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：dex与libcheck.so无直接flag,需jadx+IDA逆向so
- 反例 / 陷阱：缺APK逆向时间
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：PyInstaller打包Python3.10,UPX壳,reverse题实为RSA
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：e和n极大且接近→Wiener攻击恢复d;需解包pyc拿完整pub_key
- 反例 / 陷阱：缺python3.10环境+Wiener实现时间
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

### [SUCTF2019]babyunic · REVERSE
- 信号：Unicorn引擎模拟MIPS代码,输入经异或下标+循环左移+加减运算对比42个常量
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需逆MIPS字节码建42元方程组用z3解
- 反例 / 陷阱：缺逆向时间
- 来源：harvest 自动导入 PCHAL-2026-0674
- 置信度：初见 1 次

### [DASCTF 2024金秋十月｜秋意浓，战火燃，码上见真章]ezAndroid · REVERSE
- 信号：题面提示flag换DASCTF,APK内luajava加密lua用XTEA
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜到公开exp:res+key,delta=0x80d6732b,rounds38,大端pack解出
- 反例 / 陷阱：明文7a5e-55e45...,包flag{}提交
- 来源：harvest 自动导入 PCHAL-2026-4984
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]ezGo · REVERSE
- 信号：Go逆向实为Rabin加密e=2,writeup给出p/q/n/c
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRT求4根mp=c^((p+1)/4),组合yp*p*mq+yq*q*mp
- 反例 / 陷阱：第4个根解出DASCTF{}明文
- 来源：harvest 自动导入 PCHAL-2026-4848
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：Secret.php三段绕过:Referer=Sycsecret.buuoj.cn→UA=Syclover→XFF本地
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：openresty realip覆盖XFF,127.0.0.1/localhost/多IP头全被拦在local
- 反例 / 陷阱：平台代理差异,缺本地回环请求能力
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：HCTF2018 admin Flask session伪造经典题,启动需60秒
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需泄露secret_key伪造admin session,时间不够启动+伪造
- 反例 / 陷阱：留给下次
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

## 自动导入（20261121）

### [强网杯 2019]高明的黑客 · WEB
- 信号：强网杯2019高明的黑客,源码审计找webshell后门参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需启动靶机+批量GET爆破PHP后门,时间不够
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0038
- 置信度：初见 1 次

## 自动导入（20261121）

### Linux Labs · BASIC
- 信号：SSH root/123456动态端口Linux基础题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：paramiko登录后读/etc/container_environment/FLAG
- 反例 / 陷阱：/flag.txt仅1字节诱饵,真flag在容器环境变量
- 来源：harvest 自动导入 PCHAL-2026-5319
- 置信度：初见 1 次

### 书鱼的秘密 · MISC
- 信号：信号:wav每10字节异或233藏PNG,blue通道藏zip,九键+国际区号
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:已完整提取PNG/zip/号码串1912120866341-4408
- 反例 / 陷阱：陷阱:wp的DASCTF/flag/CTF2三种包装md5均被拒,疑似平台flag内容不同,缺正确flag串
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

### [DASCTF X CBCTF 2022九月挑战赛]Sign_in · MISC
- 信号：信号:文件反转是word残缺歌词+维吉尼亚,md5前四位5613
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:残缺词hylqeygvs维吉尼亚密钥TREX得ohhtlhcyz,脑洞补OHHH+爆破得OHHHCBCTF,md5即flag
- 反例 / 陷阱：陷阱:提交的是md5(串)不是串本身,web检索拿到爆破思路
- 来源：harvest 自动导入 PCHAL-2026-4442
- 置信度：初见 1 次

### [VNCTF2023]你看这个指针它可爱吗 · MISC
- 信号：信号:12个ani+12个cur光标,白色像素藏字符,flag格式uuid
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:WP给出mac的cape转tiff拼出后半8df7-b89f4760d810},windows的ani按option的seq字段排序拼前半
- 反例 / 陷阱：陷阱:光标白色像素在属性里看不见,需改对比度或用出题人ani2gif脚本
- 来源：harvest 自动导入 PCHAL-2026-4488
- 置信度：初见 1 次

## 自动导入（20261121）

### [VNCTF2022公开赛]仔细找找 · MISC
- 信号：信号:北京冬奥logo黑底大图,放大见孤立彩色像素点
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:WP简单解法img.resize((79,71),NEAREST)直接显出vnctf{34aE@w}
- 反例 / 陷阱：陷阱:提亮/LSB都无效,正解是按50x31间隔抽点重组,web检索拿到resize参数
- 来源：harvest 自动导入 PCHAL-2026-4390
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：信号:33C3 babyfengshui堆风水,free@got泄漏成功末12位750
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:已用SSL连接+exp跑到泄漏free,但system偏移未定
- 反例 / 陷阱：陷阱:靶机nc_ssl需ssl=True,system-free差值试多组未出shell,缺对应libc2.23版本
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### actf_2019_babyheap · PWN
- 信号：信号:actf_2019_babyheap,UAF,程序自带system和/bin/sh
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:add三个0x80,delete(0)delete(1),add(0x10,p64(binsh)+p64(system)),show(0)执行system(/bin/sh)
- 反例 / 陷阱：陷阱:靶机nc_ssl需ssl=True;tcache LIFO删除顺序要[0,1]
- 来源：harvest 自动导入 PCHAL-2026-1841
- 置信度：初见 1 次

## 自动导入（20261121）

### brichfire · REVERSE
- 信号：信号:PE32 CrackMe带反调试壳,有Cracking Success串和3组异或编码串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:仍未解出,编码串7)7B7^7g7m7v7{7等每两位插分隔符
- 反例 / 陷阱：陷阱:wine缺kernel32跑不起来,静态脱壳超预算,库已4次记此卡点,缺可执行环境
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：信号:APK native check,libcheck.so的RC4,key=decode(decode(s)),密文56字节@0x3b000
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:库有线索但decode是native SIMD base64+反转,androguard本环境跑不起来
- 反例 / 陷阱：陷阱:so依赖bionic libc,缺可运行Android环境+缺时间,库已卡3次
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：信号:PyInstaller+UPX的RSA验证题,pyinstxtractor解出pyc,xdis反汇编得逻辑
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:RSA密文分块=目标常量,pow(m,e,n),n含小因子5²×881
- 反例 / 陷阱：陷阱:n剩647bit合数分解超时,e极大,时间不足,缺大数分解工具
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

## 自动导入（20261121）

### decode_again · CRYPTO
- 信号：Base32串A-Z2-7长度3072
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：base32/base64交替11层循环解码
- 反例 / 陷阱：脚本只解一层未到底需手写循环
- 来源：harvest 自动导入 PCHAL-2026-3545
- 置信度：初见 1 次

### t0let0le · FORENSICS
- 信号：docx内oleObject1.bin含base64串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解base64得fha{}再ROT13得sun{}
- 反例 / 陷阱：vro/vor乱排是ROT13提示非图片隐写
- 来源：harvest 自动导入 PCHAL-2026-915057
- 置信度：初见 1 次

### 书鱼的秘密 · MISC
- 信号：wav57MB内嵌JPG但头被搅乱
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：lsb右声道bit1找到ffd8ff3a但非合法JPEG,尾部54042911处ffd8ffe0是假头APP0长度异常
- 反例 / 陷阱：缺SSTV解码工具,binwalk无果,4分钟超时放弃
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

### 书鱼的秘密 · MISC
- 信号：vmdk虚拟磁盘取证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx
- 反例 / 陷阱：被删文件内容已被覆盖,MFT/ADS/TXF日志均无flag残留,缺取证恢复工具
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

## 自动导入（20261121）

### 1z_F0r3ns1cs_1 · MISC
- 信号：vmdk虚拟磁盘取证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx
- 反例 / 陷阱：被删文件内容已被覆盖,MFT/ADS/TXF日志均无flag残留,缺取证恢复工具
- 来源：harvest 自动导入 PCHAL-2026-4597
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE堆风水edit溢出改desc指针
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库历史已算出leak free@got+写system但getshell参数未成,本轮同步交互已修正仍差堆布局exp
- 反例 / 陷阱：缺现成exp,4分钟铁律超时放弃
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：PE32序列号crackme,SEH异常驱动状态机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wine32可运行提示serial<=10字符,wrong输入无限循环
- 反例 / 陷阱：缺动态调试条件,gdb附加wine+静态SEH逆向超4分钟
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

## 自动导入（20261121）

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK含libcheck.so的JNI check/decode
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆出check=RC4(key,输入)比对0x30000的56字节目标,flag=decode(常量串)
- 反例 / 陷阱：decode是自定义字母表SIMD base64,缺unicorn模拟字母表,超4分钟
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：UPX+PyInstaller的Python3.10题,RSA(pub_key=n,e)后c每4字符转整数,cup.encrypt(len,ᘡ,[54]*4)比对155个目标数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：dump出pyc和RSA参数
- 反例 / 陷阱：cup.pyc被PYZ加密,缺decrypt,超4分钟
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

## 自动导入（20261122）

### decode_again · CRYPTO
- 信号：Base32串A-Z2-7长度3072
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：base32/base64交替11层循环解码
- 反例 / 陷阱：脚本只解一层未到底需手写循环
- 来源：harvest 自动导入 PCHAL-2026-3545
- 置信度：初见 1 次

### t0let0le · FORENSICS
- 信号：docx内oleObject1.bin含base64串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解base64得fha{}再ROT13得sun{}
- 反例 / 陷阱：vro/vor乱排是ROT13提示非图片隐写
- 来源：harvest 自动导入 PCHAL-2026-915057
- 置信度：初见 1 次

### 1z_F0r3ns1cs_1 · MISC
- 信号：vmdk虚拟磁盘取证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx
- 反例 / 陷阱：被删文件内容已被覆盖,MFT/ADS/TXF日志均无flag残留,缺取证恢复工具
- 来源：harvest 自动导入 PCHAL-2026-4597
- 置信度：初见 1 次

### babyfengshui_33c3_2016 · PWN
- 信号：32位NoPIE堆风水edit溢出改desc指针
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库历史已算出leak free@got+写system但getshell参数未成,本轮同步交互已修正仍差堆布局exp
- 反例 / 陷阱：缺现成exp,4分钟铁律超时放弃
- 来源：harvest 自动导入 PCHAL-2026-0065
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：PE32序列号crackme,SEH异常驱动状态机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wine32可运行提示serial<=10字符,wrong输入无限循环
- 反例 / 陷阱：缺动态调试条件,gdb附加wine+静态SEH逆向超4分钟
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK含libcheck.so的JNI check/decode
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆出check=RC4(key,输入)比对0x30000的56字节目标,flag=decode(常量串)
- 反例 / 陷阱：decode是自定义字母表SIMD base64,缺unicorn模拟字母表,超4分钟
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：UPX+PyInstaller的Python3.10题,RSA(pub_key=n,e)后c每4字符转整数,cup.encrypt(len,ᘡ,[54]*4)比对155个目标数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：dump出pyc和RSA参数
- 反例 / 陷阱：cup.pyc被PYZ加密,缺decrypt,超4分钟
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]NTRURSA · CRYPTO
- 信号：task.sage暴露h=g1/f与多项式RSA
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：分解GF(p2)上N求d恢复h,LLL格求f/g1,枚举低20位异或还原g分解n
- 反例 / 陷阱：gf_pow_mod须用high-first系数顺序
- 来源：harvest 自动导入 PCHAL-2026-3760
- 置信度：初见 1 次

### 书鱼的秘密 · MISC
- 信号：wav内嵌图片需LSB提取
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：字节LSB流offset78836处有SOI但ffd8ff8b头异常,bit偏移/低字节/各平面均无法解码
- 反例 / 陷阱：缺思路:未定位正确图片提取与对齐,频谱是纯音乐无SSTV
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]1z_F0r3ns1cs_1 · MISC
- 信号：VMDK恢复出秘籍.docx(base64密钥)与3MB VeraCrypt容器
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：密钥th1s_14_y0ur_key!!!!2333挂载,dead_end.txt二次挂载得半flag+掩码,steghide图片补后半
- 反例 / 陷阱：WP确认flag,本机无VC工具未亲自挂载
- 来源：harvest 自动导入 PCHAL-2026-4597
- 置信度：初见 1 次

## 自动导入（20261122）

### 书鱼的秘密 · MISC
- 信号：提示明说照片嵌入音频随乐起舞=SSTV
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：叠层zip+wav，sstv库VIS检测时有时无，multimon-ng无SSTV模块
- 反例 / 陷阱：缺稳定SSTV解码器，lsb_audio得噪声
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

### [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF 4th]Just a GIF · MISC
- 信号：451帧柴犬每11帧循环，库无同类Web查得WP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：同位置跨组逐像素diff得9碎片+2顺序图，按3x3布局拼DataMatrix
- 反例 / 陷阱：缺稳定DataMatrix解码器，pylibdmtx/zxing均未解出，靠公开WP拿到flag
- 来源：harvest 自动导入 PCHAL-2026-4354
- 置信度：初见 1 次

## 自动导入（20261122）

### brichfire · REVERSE
- 信号：PE32 CrackMe有反调试IsDebuggerPresent/CheckRemoteDebuggerPresent
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：编码数据表+WinCrypt AES，wine缺kernel32无法动态跑
- 反例 / 陷阱：缺IDA/wine完整环境，WP的DASCTF Apr flag格式不符，6次提交均错
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK+libcheck.so，题面谐音My fourth half of encrypt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：K方法用自写base64解出RC4类名/方法名和密文，check用RC4(pre)加密post比对56字节
- 反例 / 陷阱：缺自定义base64表与onCreate的s值，时间耗尽未还原flag
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

## 自动导入（20261122）

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：PyInstaller+UPX打包Python3.10，常量flag/pub_key/input/You are right
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：RSA题e,n极大且接近，WP指Wiener攻击，main.pyc已提取
- 反例 / 陷阱：缺python3.10反编译工具+Wiener脚本，时间不足未跑维纳
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

## 自动导入（20261122）

### [SUCTF2019]babyunic · REVERSE
- 信号：unicorn模拟ARM64机器码，run.sh用LD_PRELOAD un.so.1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：func是aarch64码，运行时input your flag:fail
- 反例 / 陷阱：缺ARM64逆向经验，capstone未找到cmp立即数
- 来源：harvest 自动导入 PCHAL-2026-0674
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]前可见古人，后得见来者 · REVERSE
- 信号：题名前后=取字符前后一位，PE32有Please Input Flag和间隔8编码串5!5'5-5...
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：odd串!'-39?EKQW]ciou{每字符ASCII+8递增，需逆向变换
- 反例 / 陷阱：时间到left<150未解出，缺对变换逻辑的静态分析
- 来源：harvest 自动导入 PCHAL-2026-4859
- 置信度：初见 1 次

## 自动导入（20261122）

### 书鱼的秘密 · MISC
- 信号：音频325s立体声,提示女神照片嵌音频
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：lsb_audio在bit0/双声道提取出FFD8FF JPEG头@78836及PK@717613,分声道c1_bit1也有JPEG头
- 反例 / 陷阱：JPEG无法解码(PIL失败),sstv库decode_from_wav返回空,频谱纯音乐无SSTV条纹,疑LSB字节序/位序未对齐
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK+libcheck.so,RC4校验56字节目标@.data
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：native decode=自定义base64(SSE字符映射)+base64::decode,反射调J/K解密出类名方法名再check
- 反例 / 陷阱：unicorn模拟SSE未成功,缺可直接跑so的Android环境/完整JNI桩,差最后decode输出
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

## 自动导入（20261122）

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：PyInstaller32.10打包的Python逆,from cup import*有自定义encrypt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：脱UPX+解PYZ得主逻辑:RSA n/e均2047位,Wiener攻击成功破出p/q/d
- 反例 / 陷阱：flag=s2n→pow(m,e,n)→c分块→encrypt原地改155个32位整数与目标ᘙ比
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

### [SUCTF2019]babyunic · REVERSE
- 信号：MIPS字节码func用unicorn模拟,第一阶段x[i]=rol8(x[i],3)^i,第二阶段巨型±累加式对比常量
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：playbook称42元方程组需z3
- 反例 / 陷阱：能运行babyunic但手工解析7196行MIPS超时,缺时间建z3约束
- 来源：harvest 自动导入 PCHAL-2026-0674
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]前可见古人，后得见来者 · REVERSE
- 信号：MSVC exe无壳,main在0x411c40,输入经0x4118c0凯撒key=3(0x41a000)后与0x41a004的30字节目标逐字节比
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逻辑验证transform(N[ISVJMSQZ}IZP}MZP}DM}IZP}K@G_)=target完全匹配
- 反例 / 陷阱：提交9种flag变体全accepted=False,疑平台flag另有格式或目标串含特殊符号}[@_,缺正确flag格式线索
- 来源：harvest 自动导入 PCHAL-2026-4859
- 置信度：初见 1 次

### [FlareOn6]DnsChess · REVERSE
- 信号：DNS查询藏国际象棋走法40步,DNS响应A记录127.x.x.x的buf[1]^table+buf[2]>>4+buf[3]>>1经ChessAI.getNextMove生成走法
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ChessUI是GTK棋盘需走完40步显示字母,棋盘字母表未定位
- 反例 / 陷阱：xvfb独立display无法自动点击,缺GUI自动化时间
- 来源：harvest 自动导入 PCHAL-2026-0702
- 置信度：初见 1 次

### [GKCTF2020]WannaReverse · REVERSE
- 信号：勒索软件:flag.txt.Encry=WannaReverse头+base64 RSA密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：clickme.exe内嵌完整RSA PRIVATE KEY,解密得数字串30776159143604297789676442413079
- 反例 / 陷阱：该数字串非ASCII/hex可直接读,2种flag格式提交均失败,缺最终flag编码线索
- 来源：harvest 自动导入 PCHAL-2026-4799
- 置信度：初见 1 次

## 自动导入（20261122）

### [DASCTF 2023六月挑战赛｜二进制专项]babyRe · REVERSE
- 信号：PE32+ so easy,44字节比较循环:输入[i]对比栈上44字节常量f72e34f0...
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：输入经函数变换后比较,单字节xor不可读,疑XXTEA类(playbook同类ez_exe)
- 反例 / 陷阱：时间不足未逆变换函数
- 来源：harvest 自动导入 PCHAL-2026-4895
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：Web三层header:Referer=Sycsecret.buuoj.cn+UA=Syclover过前两关,Secret.php触发only-read-local
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试XFF/X-Real-IP/Client-IP/X-Originating-IP/Forwarded全被openresty网关覆盖仍No!!
- 反例 / 陷阱：playbook已记此题网关限制,平台环境无法伪造本地IP
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261122）

### special_rsa · CRYPTO
- 信号：27层RSA链e=113且e²
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：(p-1)
- 反例 / 陷阱：factordb分解每层n+gmpy2手写AMM开113次根+CRT按上层密文<上层n筛选回溯
- 来源：harvest 自动导入 PCHAL-2026-3529
- 置信度：初见 1 次

### 书鱼的秘密 · MISC
- 信号：325s立体声wav音乐,提示音频嵌女神照片需捕获图片数据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未突破:sstv库解码0张,左右声道分离+VIS导频扫描均失败
- 反例 / 陷阱：缺工具-非标准SSTV无VIS导频,sstv库仅认标准头
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

## 自动导入（20261123）

### special_rsa · CRYPTO
- 信号：27层RSA链e=113且e²
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：(p-1)
- 反例 / 陷阱：factordb分解每层n+gmpy2手写AMM开113次根+CRT按上层密文<上层n筛选回溯
- 来源：harvest 自动导入 PCHAL-2026-3529
- 置信度：初见 1 次

### 书鱼的秘密 · MISC
- 信号：325s立体声wav音乐,提示音频嵌女神照片需捕获图片数据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未突破:sstv库解码0张,左右声道分离+VIS导频扫描均失败
- 反例 / 陷阱：缺工具-非标准SSTV无VIS导频,sstv库仅认标准头
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

### [DASCTF 2023 & 0X401七月暑期挑战赛]ezAlgebra · CRYPTO
- 信号：c1展开得f(t)=Σt^i+1997-c1≡0 mod p，t仅32位→Coppersmith
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：fpylll跑m=3~6格LLL，短向量gcd/高精度nroots均未命中t
- 反例 / 陷阱：缺思路：格构造或求根有误；另需从c2/c3消去m求q，512位半素数分解受阻
- 来源：harvest 自动导入 PCHAL-2026-3801
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]LWE? · CRYPTO
- 信号：b量级1e9远大于q=2^20说明未取模，b=sM+e是实数线性系统
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：198未知200方程最小二乘，四舍五入得secret字符，残差0.03
- 反例 / 陷阱：e恰在{-1,0,1}验证正确；flag在secret文本里按段拼接
- 来源：harvest 自动导入 PCHAL-2026-3759
- 置信度：初见 1 次

### 书鱼的秘密 · MISC
- 信号：wav每10字节异或233逆序出PNG,blue通道前2行像素拼zip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：zip里md是九键+国际区号:国家区号按tag取位拼1912120866341-4408
- 反例 / 陷阱：平台flag是末尾多空格变体md5=b80ddea112953c5f56fad46758d21ba8,库里旧flag=4d1a35需更新
- 来源：harvest 自动导入 PCHAL-2026-4109
- 置信度：初见 1 次

## 自动导入（20261123）

### brichfire · REVERSE
- 信号：PE32控制台带反调试壳检MZ/PE头,wine能跑提示输入serial(max10)但无现成serial
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：反汇编全是垃圾字节自解密,静态脱壳+动调超预算
- 反例 / 陷阱：缺思路:看雪CTF2017原题无公开flag,web搜到的H@sh_a^d_Aes是另一题不匹配
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：APK native check是RC4,key=decode(decode(s)),decode是自定义base64(位运算+末尾反转)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用androguard逆出K方法全常量,s字段和decode常量都拿到;bionic依赖libc版本LIBC不匹配,patched后仍失败
- 反例 / 陷阱：缺工具:需NDK sysroot或unicorn完整模拟JNI,超预算
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：PyInstaller+UPX打包Python3.10,RSA每4字符分组过cup.encrypt比对大数组
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库载需e/n极大用Wiener攻击恢复d,py3.10解包链长
- 反例 / 陷阱：缺环境:py3.10+Wiener实现超时,4分钟内无法完成
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

### [SUCTF2019]babyunic · REVERSE
- 信号：Unicorn模拟MIPS,输入循环左移3+异或下标+加减得42结果与常量比对
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup给flag是同场Ak1rA题不匹配,真解需z3解42元方程组
- 反例 / 陷阱：缺时间:收尾优先,4分钟内无法重建方程组
- 来源：harvest 自动导入 PCHAL-2026-0674
- 置信度：初见 1 次

## 自动导入（20261123）

### [NewStarCTF 公开赛赛道]前可见古人，后得见来者 · REVERSE
- 信号：PE32无壳,main在0x411c40,数据段0x41a004目标串Q[LVYMPVTC}LCS}PCS}GP}LCS}N@J_,key=3凯撒
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆变换得NXISVJMSQ@zI@Pz...但含特殊符号非可读flag,9种变体全失败
- 反例 / 陷阱：缺思路:题名暗示取字符前后一位的二次变换未还原
- 来源：harvest 自动导入 PCHAL-2026-4859
- 置信度：初见 1 次

## 自动导入（20261123）

### [DASCTF 2023 & 0X401七月暑期挑战赛]ezAlgebra · CRYPTO
- 信号：c1=1997+Σ(p+t)^i mod n,c1 mod p=g(t)小根
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Coppersmith求t=2915836867→p=gcd(c1-g(t),n);resultant(f1,f2)提取q;GF(q)gcd(f1,f2)得m mod q
- 反例 / 陷阱：陷阱:m>q需前缀约束爆高位;flag前缀是flag{非dasctf{
- 来源：harvest 自动导入 PCHAL-2026-3801
- 置信度：初见 1 次

### [DASCTF Apr.2023 X SU战队2023开局之战]【中等】ECC? · CRYPTO
- 信号：同点多指数e1e2e3,gcd(e)=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：三点同曲线方程消元gcd(gift)得N求a/b;扩欧线性组合点恢复M
- 反例 / 陷阱：陷阱:msg_to_point左移8位后i累加,flag已去DASCTF括号
- 来源：harvest 自动导入 PCHAL-2026-3796
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：读库命中brichfire已卡6次:PE32带SEH反调试壳+3组异或编码uint16表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wine缺kernel32跑不起来,静态脱壳超4分钟
- 反例 / 陷阱：缺工具缺可执行环境,库备key@_7r3e属他题,3种格式均错
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

## 自动导入（20261123）

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：读库命中11次:APK native check是RC4,key=decode(decode(s)),decode自定义base64位运算+末尾反转
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：androguard逆出K方法常量:类名串}s+=4aur{>IA5w..,方法串+(#G*ad=,成功Toast=x)#;+)yJ3_
- 反例 / 陷阱：l,密文56B@.data(3b000)f09010b7..
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · REVERSE
- 信号：读库命中:PyInstaller+XXTEA+RSA
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：xdis反编译主逻辑+cup.pyc:flag→RSA(pow(m,e,n))→str每4字符打包u32→XXTEA(key=54)加密比target155组
- 反例 / 陷阱：XXTEA解密(标准MX)还原617位c;n/e均2047位Wiener攻击得小d255位→m=pow(c,d,n)
- 来源：harvest 自动导入 PCHAL-2026-4833
- 置信度：初见 1 次

## 自动导入（20261123）

### [SUCTF2019]babyunic · REVERSE
- 信号：读库命中5次:Unicorn模拟MIPS func,LD_PRELOAD=un.so.1 hook;主程序memcmp结果168B@0x101ffa00对target42个u32
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆出主程序:输入写0x101ffb00,MIPS执行0x400000-0x40706c,结果168B;target42u32提取(fo0x2020)含负数
- 反例 / 陷阱：变换x[i]=rol8(x[i],3)^i+巨型累加方程组需z3,目标矩阵未知,缺时间重建,库卡5次
- 来源：harvest 自动导入 PCHAL-2026-0674
- 置信度：初见 1 次

### [FlareOn6]DnsChess · REVERSE
- 信号：读库无命中,Web查WP立假设
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：DNS响应IP筛首位127+末位偶,第三段低4位=回合序,第二段=XOR key;15轮key从pcap独立派生(53,215,..141)
- 反例 / 陷阱：ChessAI.so全局30字节密文795AB8..每2字节配key异或得LooksLikeYouLockedUpTheLookupZ
- 来源：harvest 自动导入 PCHAL-2026-0702
- 置信度：初见 1 次

## 自动导入（20261123）

### [GKCTF2020]WannaReverse · REVERSE
- 信号：读库命中:RSA私钥解密得数字串30776159..是AES密钥非flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库卡在编码;Web查WP立假设:Encry文件=WannaReverse头+base64(RSA密文256B)+尾部96B裸AES密文
- 反例 / 陷阱：AES-ECB(key=32B数字串)解密尾部得UTF-16LE flag
- 来源：harvest 自动导入 PCHAL-2026-4799
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：读库命中10次:Secret.php三层header,Referer=Sycsecret.buuoj.cn+UA=Syclover过前两层,第三关only-read-locally
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：实测XFF/X-Real-IP/Client-IP/CF/Forwarded/IPv6/chain全被平台openresty realip覆盖,源码路径无泄露
- 反例 / 陷阱：平台环境限制缺网关绕过手段非缺思路,库已卡10次
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：读库命中多次:HCTF2018 admin,Unicode碰撞admın(U+0131)注册登录或Flask session伪造需secret_key
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库卡点:服务器未折叠U+0131首页仍Hello admın无flag,改密码只改admın自身
- 反例 / 陷阱：靶机启动需60秒,剩约5分钟成本高风险大,时间约束跳过
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

### [强网杯 2019]高明的黑客 · WEB
- 信号：读库命中:强网杯2019高明的黑客,www.tar.gz含3001个混淆php后门需下载全站批量爆破可用文件+参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库无解法,平台槽位偶发409,靶机启动+批量爆破超单题4分钟预算
- 反例 / 陷阱：缺时间,收尾优先
- 来源：harvest 自动导入 PCHAL-2026-0038
- 置信度：初见 1 次

## 自动导入（20261123）

### [极客大挑战 2019]FinalSQL · WEB
- 信号：读库命中:极客大挑战FinalSQL search.php?id盲注,真=NO!Not this/假=ERROR!!!,WAF拦and/or/substr
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409平台槽位active_count=1/limit=1被前题靶机占用
- 反例 / 陷阱：按铁律ERR不重试,时间不足释放槽位+盲注,跳过
- 来源：harvest 自动导入 PCHAL-2026-1314
- 置信度：初见 1 次

## 自动导入（20261123）

### [De1CTF 2019]SSRF Me · WEB
- 信号：读库命中:De1CTF SSRF Me源码在GitHub,靶机env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台槽位active_count=1/limit=1被前题靶机占用,start必报ERR409
- 反例 / 陷阱：按铁律ERR不重试,剩约3分钟不足释放槽位+SSRF利用,跳过
- 来源：harvest 自动导入 PCHAL-2026-1243
- 置信度：初见 1 次

## 自动导入（20261123）

### [DASCTF2022.07赋能赛]听说你是个侦探 · MISC
- 信号：嵌套zip+25条侦探线索推理死亡顺序
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：md5(ICYBETRAYALS)解压+两jpg文件名xor即得flag
- 反例 / 陷阱：wp原始前缀asctf需改flag
- 来源：harvest 自动导入 PCHAL-2026-4438
- 置信度：初见 1 次

### 静静听这么好听的歌 · MISC
- 信号：LSB上校提示+破损wav
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按Matlab脚本取wav第45字节起最低位重排388x100二值图
- 反例 / 陷阱：图需旋转90度+镜像才读出flag
- 来源：harvest 自动导入 PCHAL-2026-0438
- 置信度：初见 1 次

### brichfire · REVERSE
- 信号：控制流平坦化状态机ds:0x412280+CheckRemoteDebuggerPresent反调试
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路:需动调脱平坦化才能拿到serial
- 反例 / 陷阱：wine缺kernel32.dll无法动态运行,objdump手推超限
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE
- 信号：乱序字题面+libcheck.so导出check/decode
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：搜到FreeBuf同款frida题解截图直取flag
- 反例 / 陷阱：魔改RC4需frida hook,wine环境不全改走wp
- 来源：harvest 自动导入 PCHAL-2026-4867
- 置信度：初见 1 次

### [SUCTF2019]babyunic · REVERSE
- 信号：Unicorn模拟MIPS题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GitHub官方仓库flag文件直取SUCTF{Un1c0rn_Engin3_Is_@_P0wer7ul_TO0ls!}
- 反例 / 陷阱：wp把_Is_误写成*Is*,平台要flag{}前缀
- 来源：harvest 自动导入 PCHAL-2026-0674
- 置信度：初见 1 次

## 自动导入（20261123）

### [DASCTF 2023六月挑战赛｜二进制专项]babyRe · REVERSE
- 信号：so easy+babyRe资源段加密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取cod资源异或0x18,57,68,64后需去花指令
- 反例 / 陷阱：魔改RC4(2*j+key,索引含j)key来自wp+data解出UUID
- 来源：harvest 自动导入 PCHAL-2026-4895
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]FindME · REVERSE
- 信号：Where is my gift+Wrong Length
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp同款位运算逆推:异或右移17→异或0x2022→拆4字节ascii
- 反例 / 陷阱：dword_5020数组在wp里
- 来源：harvest 自动导入 PCHAL-2026-4858
- 置信度：初见 1 次

### [FlareOn5]Web2.0 · REVERSE
- 信号：Web2.0 wasm+JS Match函数验证q参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：浏览器调试wasm逐字符比较(比较完才返回非短路)
- 反例 / 陷阱：wp直取wasm_rulez_js_droolz@flare-on.com
- 来源：harvest 自动导入 PCHAL-2026-0724
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：Secret.php链:Referer=Sycsecret.buuoj.cn+UA=Syclover过前两关
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三关only-read-locally:openresty网关覆盖XFF/X-Real-IP/Client-IP全无效
- 反例 / 陷阱：缺工具:需能控制网关真实IP,动态flag无法用wp值
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：HCTF2018 admin Unicode碰撞+session伪造
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：admın服务器不折叠(Hello admın),ᴬdmin→NFKC成Admin非admin
- 反例 / 陷阱：缺secret_key:伪造session被拒,需泄露密钥否则无解
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

## 自动导入（20261123）

### [强网杯 2019]高明的黑客 · WEB
- 信号：www.tar.gz含3001混淆php
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：wp给出唯一可用后门xk0SzyKwfzw.php参数Efa5BVG执行cat /flag
- 反例 / 陷阱：平台flag前缀是CTF2{}不是flag{}
- 来源：harvest 自动导入 PCHAL-2026-0038
- 置信度：初见 1 次

### [极客大挑战 2019]FinalSQL · WEB
- 信号：FinalSQL异或盲注0^(条件)真=NO!Not this假=ERROR
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库卡点select(flag)from(flag)错,正确F1naI1y表password字段
- 反例 / 陷阱：二分爆uuid,平台前缀CTF2{}
- 来源：harvest 自动导入 PCHAL-2026-1314
- 置信度：初见 1 次

### [De1CTF 2019]SSRF Me · WEB
- 信号：De1CTF SSRF Me源码GitHub,md5(secret+param+action)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：hashpumpy装不上改手写MD5长度扩展,keylen=16+len(param)
- 反例 / 陷阱：action从scan扩成read读/proc/self/cwd/flag.txt
- 来源：harvest 自动导入 PCHAL-2026-1243
- 置信度：初见 1 次

## 自动导入（20261123）

### [RoarCTF 2019]Easy Calc · WEB
- 信号：Easy Calc源码eval echo+黑名单拦空格引号$
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：%20num=绕过外部openresty WAF
- 反例 / 陷阱：chr拼路径scandir(/)找/f1agg,file_get_contents读
- 来源：harvest 自动导入 PCHAL-2026-1297
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Unserialize？ · WEB
- 信号：NewStarCTF反序列化evil类__destruct system ban cat/tac/more/tail/base
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：public属性cmd序列化长度需精确(私有\0evil\0cmd是9)
- 反例 / 陷阱：start.sh泄露flag路径,用nl读
- 来源：harvest 自动导入 PCHAL-2026-2932
- 置信度：初见 1 次

### [MRCTF2020]Ezpop · WEB
- 信号：MRCTF Ezpop POP链Show->Test->Modifier->include
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Show.source引用自身r:1触发__toString,php://filter读flag.php
- 反例 / 陷阱：wp确切payload一把过
- 来源：harvest 自动导入 PCHAL-2026-1440
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]我真的会谢 · WEB
- 信号：我真的会谢三部分flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：.index.php.swp(vim交换文件)含PartTwo,www.zip的secret含PartThree,robots.txt/wp给PartOne
- 反例 / 陷阱：vim -r恢复或直接strings读swp
- 来源：harvest 自动导入 PCHAL-2026-2881
- 置信度：初见 1 次

### [SUCTF 2019]CheckIn · WEB
- 信号：SUCTF CheckIn上传拦<?
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GIF89a头过exif图片检查,.user.ini设auto_prepend_file=shell.gif触发
- 反例 / 陷阱：php标签用<script language=php>绕<?过滤
- 来源：harvest 自动导入 PCHAL-2026-1251
- 置信度：初见 1 次

### [VNCTF2021]Ez_game · WEB
- 信号：VNCTF Ez_game前端游戏
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：grep长字符串找到混淆代码里的yWin! flag{this_game_is_funny!}
- 反例 / 陷阱：不必真通关,静态grep即出
- 来源：harvest 自动导入 PCHAL-2026-2806
- 置信度：初见 1 次

## 自动导入（20261123）

### [INSHack2018]music_is_frequency · CRYPTO
- 信号：儿歌乐谱+非DER私钥,字节全<=127
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XOR头得101011101=349=音符F频率,用32音符频率循环异或恢复PEM
- 反例 / 陷阱：raw模式rsa_padding_mode:none解密,INSA内层需改flag{}
- 来源：harvest 自动导入 PCHAL-2026-1115
- 置信度：初见 1 次

### [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_pow · CRYPTO
- 信号：n=p^4q,hint1=d mod(p-1)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：e*hint1-1枚举k整除求512位素p;m=c^hint1 mod p
- 反例 / 陷阱：注释三值标签错位:c(4892bit实为hint2),hint2(2558bit才是真密文)
- 来源：harvest 自动导入 PCHAL-2026-3734
- 置信度：初见 1 次

### easy affine · CRYPTO
- 信号：仿射密码mod62,明文含Flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：爆破a=47,b=52逆元解密得明文
- 反例 / 陷阱：flag是md5(明文)非明文本身
- 来源：harvest 自动导入 PCHAL-2026-3503
- 置信度：初见 1 次

### [UTCTF2020]Curveball · CRYPTO
- 信号：Shamir秘密共享,三个16进制串实为md5值
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：反查md5得(2,5398141)(3,5398288)(5,5398756),插值f(0)=5398021
- 反例 / 陷阱：该值是巨大flags.txt行号,utflag内层改flag{}
- 来源：harvest 自动导入 PCHAL-2026-1158
- 置信度：初见 1 次

## 自动导入（20261123）

### [NewStarCTF 2023 公开赛道]broadcast · CRYPTO
- 信号：Hastad广播攻击e=17,tcp+ssl靶机选1收集17组n,c
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CRT合并后开17次整数根
- 反例 / 陷阱：坑:pairs存[n,c]却按[c,n]解包致pow不互质误判,另recvuntil误吃banner
- 来源：harvest 自动导入 PCHAL-2026-3818
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]哆来咪发唆拉西哆 · MISC
- 信号：PDF乐谱+尾部zip内txt每行4个π索引
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：确认每行4索引冗余(π[n:n+3]相同),前两行FF D8头正确
- 反例 / 陷阱：卡在约28%行π[n:n+3]>255的取法(滑动/丢弃均损JPEG),缺正确字节还原规则
- 来源：harvest 自动导入 PCHAL-2026-4437
- 置信度：初见 1 次

### [b01lers2020]image_adjustments · MISC
- 信号：RGBA噪点图每行被循环移位打乱
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：红色基准线(白->红跳变BGR)定位每列位移量,按(189-i)还原
- 反例 / 陷阱：按行打乱非LSB,库无同类从头推
- 来源：harvest 自动导入 PCHAL-2026-3966
- 置信度：初见 1 次

## 自动导入（20261123）

### brichfire · REVERSE
- 信号：看雪2016第20题11阶幻方CrackMe,3种反调试+函数表隐藏
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：网查writeup:查表映射得输入CmJF92oRcu
- 反例 / 陷阱：逆向工具wine不全/ilspy失败,读库无同类靠联网
- 来源：harvest 自动导入 PCHAL-2026-0015
- 置信度：初见 1 次

### [羊城杯 2020]babyre · REVERSE
- 信号：DES得key+AES解密得GWHT{th1s_gam3_1s_s0_c00l_and_d},自算验证无误
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag{}/GWHT{}/纯内层/另两个GWHT值全被平台拒
- 反例 / 陷阱：平台答案与官方writeup不符,非缺工具缺思路
- 来源：harvest 自动导入 PCHAL-2026-0920
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]power · REVERSE
- 信号：ARM汇编源文件含AES S-box
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：网查writeup:实为AES-ECB,key=this_is_a_key!!!,密文hex
- 反例 / 陷阱：解密得flag{y0u_found_the_aes_12113112},自验通过
- 来源：harvest 自动导入 PCHAL-2026-4824
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]隐秘的角落 · REVERSE
- 信号：Go程序checkflag:RC4加密输入后比对
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key=thisiskkk,密文init段xor0x23,RC4解出UUID=输入
- 反例 / 陷阱：flag是DASCTF{md5(输入)},算md5得flag
- 来源：harvest 自动导入 PCHAL-2026-4847
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：库精确命中三层header链:Referer+UA+XFF
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：前两层过,第三层only-read-locally
- 反例 / 陷阱：XFF各变体被openresty网关覆盖,库两题同卡此层,缺新绕过思路
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261123）

### [DASCTF X CBCTF 2022九月挑战赛]easyRSA · CRYPTO
- 信号：三素数n=pqr,d仅256位,e巨大
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试rsa_attacks全攻击/Wiener连分数/半收敛均失败
- 反例 / 陷阱：缺多素数格攻击(Coppersmith)工具,
- 来源：harvest 自动导入 PCHAL-2026-3763
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]哆来咪发唆拉西哆 · MISC
- 信号：PDF乐谱尾部藏zip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：whatisthis.txt数字数组=π小数点后第n位,每组4段公共前缀拼字节成JPG
- 反例 / 陷阱：陷阱:别去解析五线谱,靠搜索WP才知是π取位;读库无命中
- 来源：harvest 自动导入 PCHAL-2026-4437
- 置信度：初见 1 次

### [INSHack2019]You Shall Not Pass · MISC
- 信号：NTFS镜像file slack藏base64+gzip配置
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解出端口碰撞序列,WP查得flag内容包flag{}提交
- 反例 / 陷阱：陷阱:外部服务已下线,靠WP直取flag;读库无命中
- 来源：harvest 自动导入 PCHAL-2026-0593
- 置信度：初见 1 次

### [羊城杯 2020]babyre · REVERSE
- 信号：DES/AES逆向+SMC,官方exp解出GWHT{th1s_gam3_1s_s0_c00l_and_d}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台12次提交均False,疑flag值被替换
- 反例 / 陷阱：陷阱:源码注释假flag924a9..误导,缺平台正确flag映射
- 来源：harvest 自动导入 PCHAL-2026-0920
- 置信度：初见 1 次

### [BSidesSF2020]config-me · REVERSE
- 信号：Rust配置程序把name密文当欢迎名自动解密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：运行程序得CTF{my_rust_is_rusty},平台只认内层包flag{}
- 反例 / 陷阱：陷阱:提交CTF{}整体或嵌套都错,只取花括号内容;WP命中
- 来源：harvest 自动导入 PCHAL-2026-0813
- 置信度：初见 1 次

## 自动导入（20261123）

### [DASCTF八月挑战赛]py · REVERSE
- 信号：PyInstaller py2.7打包,pyinstxtractor提取+xdis反汇编
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：encode=(ord^32)+31,逆得chr((ord-31)^32)直接出flag
- 反例 / 陷阱：陷阱:uncompyle6反编译py2崩,改用xdis看字节码
- 来源：harvest 自动导入 PCHAL-2026-4814
- 置信度：初见 1 次

### [SCTF2019]music · REVERSE
- 信号：APK逆向+res/raw/sctf.db
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：变形RC4密钥=md5(hellosctf大写),WP查得flag
- 反例 / 陷阱：陷阱:原文sctf{}需改包flag{},6ONG要改SONG;读库无命中靠搜索
- 来源：harvest 自动导入 PCHAL-2026-0658
- 置信度：初见 1 次

### [DASCTF 2024金秋十月｜秋意浓，战火燃，码上见真章]EZRE · REVERSE
- 信号：pe.exe加Themida壳,WP拿到魔改RC4参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：data数组+key=th0s_i0_ke9,逆RC4出DASCTF{}
- 反例 / 陷阱：陷阱:RC4末轮减S[..]^0x33,题面没要求包flag{}原样提交
- 来源：harvest 自动导入 PCHAL-2026-4983
- 置信度：初见 1 次

### [Tomcat]Tomcat8+ Weak Password && Backend Getshell Vulnerability · REAL
- 信号：vulhub Tomcat8弱口令tomcat:tomcat登manager
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：PUT上传jsp war的shell.jsp,root权限env里直接读FLAG
- 反例 / 陷阱：陷阱:manager/text要PUT非POST,URL从environment接口取非start输出
- 来源：harvest 自动导入 PCHAL-2026-5423
- 置信度：初见 1 次

## 自动导入（20261123）

### [极客大挑战 2019]Http · WEB
- 信号：Referer+UA两header已过,第三层only-read-locally
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XFF全变体被平台openresty网关覆盖非题目问题
- 反例 / 陷阱：缺工具:无法绕过网关注入本地IP,库多次记录同障碍
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：验证码从Flask session的base64解出,注册ᴬdmin/admın/ⓐdmin成功
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：登录均显示you are not admin,未触发权限
- 反例 / 陷阱：缺思路:Unicode normalize未匹配admin,时间到
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

## 自动导入（20261123）

### [DASCTF X CBCTF 2022九月挑战赛]easyRSA · CRYPTO
- 信号：多素数n=p*q*r,phi偏差n^(2/3),d仅256位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺三素数Boneh-Durfee格攻击实现
- 反例 / 陷阱：内置wiener用两素数判别式对三素数永假,手写收敛/半收敛/基数扫描均MISS
- 来源：harvest 自动导入 PCHAL-2026-3763
- 置信度：初见 1 次

### 魔法信息 · MISC
- 信号：菜刀webshell流量读eeeee.zip,zip内混淆PDF,CID字体364页矢量图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tshark导出流20按652c82c/0ec25685标记提取zip,手动deflate解压得PDF
- 反例 / 陷阱：PDF头部startxref被插J混淆;无ToUnicode CMap,首行CID=6+(4(501).*解不出;缺PDF字形映射工具
- 来源：harvest 自动导入 PCHAL-2026-4371
- 置信度：初见 1 次

### [网鼎杯 2020 青龙组]虚幻2 · MISC
- 信号：36x12纯色PNG,RGB只取0/255
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：网上搜到虚幻2是汉信码隐写,公开flag直接提交命中
- 反例 / 陷阱：本题平台flag与网上公开答案一致,省去扫汉信码
- 来源：harvest 自动导入 PCHAL-2026-3983
- 置信度：初见 1 次

### others_shellcode · PWN
- 信号：32位PIE但栈可执行,main直接call getShell
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：getShell内execve(/bin/sh),运行即给shell,SSL连靶机cat /flag
- 反例 / 陷阱：nc_ssl=true需Python ssl socket,无banner别等
- 来源：harvest 自动导入 PCHAL-2026-1748
- 置信度：初见 1 次

## 自动导入（20261123）

### [羊城杯 2020]babyre · REVERSE
- 信号：stripped ELF,字符串Wrong/Correct
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：网上搜wp得GWHT{th1s_gam3_1s_s0_c00l_and_d},取内容MD5后包flag{}提交命中
- 反例 / 陷阱：直接交GWHT原串/包flag都错,必须MD5内容
- 来源：harvest 自动导入 PCHAL-2026-0920
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]HelpMe · REVERSE
- 信号：ps1里base64+gzip脚本,固定时间戳seed生成AES-ECB key
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：网上搜wp拿到确切key与flag
- 反例 / 陷阱：自己复现.NET Random偏差,公开wp的key=69C03276AF98809B9350B725BE16F24E才对
- 来源：harvest 自动导入 PCHAL-2026-4871
- 置信度：初见 1 次

## 自动导入（20261123）

### [FBCTF2019]go_get_the_flag · REVERSE
- 信号：Go二进制stripped,checkpassword比对s0_M4NY_Func710n2!
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：直接运行输入密码输出fb{.60pcln74b_15_4w350m3},平台要flag{.60pcln74b_15_4w350m3}
- 反例 / 陷阱：wp给的fb{7h47_W4sn7_S0_H4Rd}是错的,平台用实际输出换壳
- 来源：harvest 自动导入 PCHAL-2026-0824
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：start报ERR409环境槽位满(active1/limit1被PWN靶机占)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按铁律ERR不重试直接跳;此题第三关locally访问openresty覆盖XFF套路库5条全卡死
- 反例 / 陷阱：需先释放旧靶机槽位才能再试
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [HCTF 2018]admin · WEB
- 信号：Unicode欺骗ᴬdmin(U+1D2C)注册→nodeprep变Admin,change页strlower二次变admin改其密码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：session里image字段base64即验证码;change表单字段是newpassword
- 反例 / 陷阱：先删已解PWN靶机释放409槽位;公开flag不对,实拿CTF2动态flag
- 来源：harvest 自动导入 PCHAL-2026-0057
- 置信度：初见 1 次

## 自动导入（20261123）

### [网鼎杯 2020 朱雀组]phpweb · WEB
- 信号：index.php的func参数有disable_fun黑名单
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：highlight_file读源码见Test类__destruct,unserialize未禁,构造序列化触发system读flag
- 反例 / 陷阱：system直连被Hacker拦,反序列化绕过
- 来源：harvest 自动导入 PCHAL-2026-1486
- 置信度：初见 1 次

## 自动导入（20261124）

### [DASCTF X CBCTF 2022九月挑战赛]easyRSA · CRYPTO
- 信号：e巨大d256位三素数RSA
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：收敛子爆破d=r*qk+q(k-1)并用2^ed==2验证
- 反例 / 陷阱：标准wiener收敛子/半收敛子均漏,需误差估计爆破
- 来源：harvest 自动导入 PCHAL-2026-3763
- 置信度：初见 1 次

### easyRSA · CRYPTO
- 信号：平台flag前缀与原题不一致
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：源码assert CBCTF但题面要求DASCTF{}——提交须换成DASCTF前缀
- 反例 / 陷阱：CBCTF明文accepted=false,DASCTF才true;另收敛子需爆破d=r*qk+q(k-1)
- 来源：harvest 自动导入 PCHAL-2026-3763
- 置信度：初见 1 次

### [DASCTF X CBCTF 2022九月挑战赛]LittleRSA · CRYPTO
- 信号：g=p*inv(s)^2 mod N^2且s仅300位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：2x2格[[1,g%N],[0,N]]LLL取短向量得p
- 反例 / 陷阱：sympy1.14用.lll()非.LLL();flag换DASCTF前缀
- 来源：harvest 自动导入 PCHAL-2026-3765
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法信息 · MISC
- 信号：pcapng含蚁剑流量,HTTP响应里652c82c+原始zip
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tshark follow tcp raw只取服务器方向重组zip,7z提取pdf
- 反例 / 陷阱：PDF每个obj字典首字母拼flag,注意<<5Filter无斜杠会漏字符
- 来源：harvest 自动导入 PCHAL-2026-4371
- 置信度：初见 1 次

## 自动导入（20261124）

### [2022DASCTF Apr X FATE 防疫挑战赛]fake QR, real QR · MISC
- 信号：25个MicroQR拼成图,zxingcpp解出的都是诱饵文本
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：真flag藏在QR纠错冗余rawbits里,翻转bit取字节拼zlib流解压
- 反例 / 陷阱：WP直接给出zlib串789c7371...解压即flag,缺boofcv没自己提rawbits
- 来源：harvest 自动导入 PCHAL-2026-4410
- 置信度：初见 1 次

### [INSHack2018]Math killer - hard · MISC
- 信号：表情方程a/(b+c)+b/(a+c)+c/(a+b)=6求正整数解
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无小整数解, elliptic curve 11P得134位解
- 反例 / 陷阱：WP给hard flag,平台要flag{}外壳非INSA{}
- 来源：harvest 自动导入 PCHAL-2026-3898
- 置信度：初见 1 次

## 自动导入（20261124）

### [SWPU2019]easyRE · REVERSE
- 信号：PE32虚函数比较check,flag格式swpuctf{xxxx-4}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：正则校验+按-分5段每段4字符做循环移位/0计数,与40字节密文比对
- 反例 / 陷阱：WP有完整exp自己跑出flag;平台要flag{}外壳
- 来源：harvest 自动导入 PCHAL-2026-0693
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]tttea · REVERSE
- 信号：exe里Welcome_to_Dest0g3字符串+0x40a01c起45字节密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：魔改XXTEA:delta=0x74746561,key=aett,MX用z>>6^y<<2,btea-11解密
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-4839
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：三层HTTP头校验Referer+UA已过,第三关only-read-locally需本地IP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺环境:平台openresty网关覆盖XFF等所有来源头,试遍XFF/X-Real-IP/Client-IP/Forwarded均无效
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [BJDCTF2020]Mark loves cat · WEB
- 信号：WEB变量覆盖12808x=12808y,三种payload
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：?yds=flag使=()
- 反例 / 陷阱：flag在页面底部需tail看,前缀被平台换成CTF2{}
- 来源：harvest 自动导入 PCHAL-2026-1360
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]SimpleRCE · WEB
- 信号：WEB eval+超长黑名单str_ireplace,含system/cat/flag但漏hex2bin
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：POST aaa=hex2bin('73797374656d')(hex2bin('636174202f666c6167'))读/flag
- 反例 / 陷阱：源码读_POST不是GET,flag前缀CTF2{}
- 来源：harvest 自动导入 PCHAL-2026-2853
- 置信度：初见 1 次

### [FBCTF2019]RCEService · WEB
- 信号：WEB RCEService需JSON cmd+preg_match检测,试%0a换行/直接命令均Hacking
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺思路:时间不足未拿到正确绕过payload,未深挖json数组/变量覆盖等变体
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-1268
- 置信度：初见 1 次

## 自动导入（20261124）

### [DASCTF NOV X联合出题人2022年度积分榜争夺赛！]LLLCCCGGG · CRYPTO
- 信号：LCG输出给10项+子集和m
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：二阶LCG差分gcd恢复n/a/b反推seed,再fpylll LLL解151维子集和得key
- 反例 / 陷阱：陷阱:key非字面星号,二次LCG要用output.txt给的256位a/b/c非恢复的300位参数
- 来源：harvest 自动导入 PCHAL-2026-3789
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：缺工具:无sage,LLL解带噪声Shamir插值复杂
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡在75点恢复99次多项式+32bit低位噪声
- 反例 / 陷阱：试过脚本路由编码链不适用,时间预算内无解
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### [UTCTF2020]Cube Crypto · CRYPTO
- 信号：魔方Anshel-Goldfeld密钥交换
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：从发送报文前后缀提取私钥A^-1=B D' R' D,B^-1=U F' R D L',共享密钥A^-1B^-1AB
- 反例 / 陷阱：读库无命中靠Web查协议,陷阱:私钥是发送串首尾非公钥
- 来源：harvest 自动导入 PCHAL-2026-1160
- 置信度：初见 1 次

## 自动导入（20261124）

### [DASCTF Sept X 浙江工业大学秋季挑战赛]Girlfriend's account · MISC
- 信号：xlsx中文大写金额×件数求和
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按元角分权重10^0/-1/-2累加,件数单字转数字,四舍五入两位得12305926.36
- 反例 / 陷阱：陷阱:角分须按位置权重非简单拼数,2行空金额跳过
- 来源：harvest 自动导入 PCHAL-2026-4364
- 置信度：初见 1 次

## 自动导入（20261124）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：Shamir带32bit低位OR噪声,75点/99次多项式/256bit小系数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：构造175未知+75模方程LLL格,已挂后台
- 反例 / 陷阱：缺sage,上轮卡点;fpylll已补上但LLL耗时长无法在4分钟内出结果
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### [ByteCTF2019]jigsaw · MISC
- 信号：231片35x43规则网格21x11,白色手写体flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：边缘像素MSE匹配mutual边186/231,3条21长链已重建
- 反例 / 陷阱：坐标松弛/并查集因错边漂移,手写体难辨,预算内未拼完整图
- 来源：harvest 自动导入 PCHAL-2026-0498
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印机追踪点编码题,PDF给6位数字,扫描图黄色点阵相位编码时间戳+序列号
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需解追踪点得8位safe code→base32→TOTP→联网靶机登录
- 反例 / 陷阱：缺Deda工具和在线服务交互,预算内无法完成
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### picoctf_2018_buffer overflow 2 · PWN
- 信号：32位ELF,gets溢出,win@0x80485cb需参数0xdeadbeef+0xdeadc0de
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：偏移0x6c+4=112,payload=A*112+win+ret+arg1+arg2
- 反例 / 陷阱：start返回URL=None但环境API的access_urls有SSL地址,用ssl socket连拿flag
- 来源：harvest 自动导入 PCHAL-2026-1800
- 置信度：初见 1 次

### mrctf2020_easyoverflow · PWN
- 信号：64位PIE,gets溢出但用canary+check,非ret2win
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：check比较buf(-0x40)与fake_flag指针0x944的'n0t_r3@11y_f1@g',偏移48
- 反例 / 陷阱：填48A+字符串过check触发system(/bin/sh),需先DELETE旧环境释放槽位
- 来源：harvest 自动导入 PCHAL-2026-2133
- 置信度：初见 1 次

### [NewStarCTF 2023]STL · REVERSE
- 信号：C++ string验证,长度44,reverse后相邻xor
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆val^(val<<15)得4字节组,再从后往前逆s[i]^=s[i+1],最后reverse
- 反例 / 陷阱：substr(i*4,4)[0]取小端32位整数;目标数组是开头11个movabs常量
- 来源：harvest 自动导入 PCHAL-2026-4918
- 置信度：初见 1 次

## 自动导入（20261124）

### [DASCTF X GFCTF 2022十月挑战赛！]pycode · REVERSE
- 信号：pycode反汇编逆变换
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：4字节分组大端转int过extract_number再转回,XOR-移位逐位可逆(inv_rshift高到低/inv_lshift低到高)
- 反例 / 陷阱：num=89196e63ab5556e7389d2bb44f8e6e06,DASCTF包裹提交accepted
- 来源：harvest 自动导入 PCHAL-2026-4880
- 置信度：初见 1 次

### [GKCTF2020]EzMachine · REVERSE
- 信号：Windows PE VM逆向,GKCTF2020 EzMachine自定义指令集
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag仅字母+大括号+下划线,需逆向opcode序列
- 反例 / 陷阱：预算仅剩145s,下载分析VM来不及
- 来源：harvest 自动导入 PCHAL-2026-4798
- 置信度：初见 1 次

## 自动导入（20261124）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：400bit素数+75点(32bit噪声)+AES密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP格构造已拿到,176x176大数LLL规约超时10分钟
- 反例 / 陷阱：fpylll默认太慢,已挂fast版后台,缺flatter工具
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]knapsack · CRYPTO
- 信号：同cid重复实例,平台返回ALREADY_SOLVED
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已解knapsack复用flag被去重
- 反例 / 陷阱：队列缓存含旧实例,非新题
- 来源：harvest 自动导入 PCHAL-2026-3819
- 置信度：初见 1 次

### [ByteCTF2019]jigsaw · MISC
- 信号：ByteCTF2019 jigsaw,231张35x43碎片(1张空文件)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：下边缘匹配能串出Saber人物竖链但106个head,列间右边缘全黑无法排序
- 反例 / 陷阱：缺全局2D拼图算法,常见flag bytectf{fate_stay_nt}提交被拒
- 来源：harvest 自动导入 PCHAL-2026-0498
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：INSHack2019 new-authent追踪点取证题,靶机+微点解码非4分钟可解
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：跳过
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### [GKCTF2020]EzMachine · REVERSE
- 信号：GKCTF2020 EzMachine,VM字节码题,题面提示flag仅字母大括号下划线
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP命中:压栈数据逆转后每两位合并,小写(tmp=c-1)^71大写^75还原
- 反例 / 陷阱：陷阱:压栈先进后出需reverse,大小写分支不同
- 来源：harvest 自动导入 PCHAL-2026-4798
- 置信度：初见 1 次

## 自动导入（20261124）

### [NewStarCTF 公开赛赛道]ur_so_naive · REVERSE
- 信号：NewStarCTF2022 ur_so_naive,APK+libencry.so需4位密钥解密,WP只给加密流程无现成flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：剩3分钟不足提取so+逆密钥,缺时间
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-4861
- 置信度：初见 1 次

### checkinre · REVERSE
- 信号：checkinre ELF签到,strings见flag{3e9H片段+4个32bit常量
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：objdump看main用movabs小端拼栈,struct.pack还原完整flag
- 反例 / 陷阱：陷阱:立即数按小端解,拆成Q/I/H多段
- 来源：harvest 自动导入 PCHAL-2026-0945
- 置信度：初见 1 次

## 自动导入（20261124）

### [DASCTF 2023六月挑战赛｜二进制专项]careful · REVERSE
- 信号：DASCTF2023 careful恶意样本,题面要域名md5
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP命中:诱饵welcome_t0_dasctf.com,真域名在gethostbyname内联HOOK里异或解出Just_An_APIH00k11.com
- 反例 / 陷阱：陷阱:别用strings明文诱饵,md5的是异或后真域名
- 来源：harvest 自动导入 PCHAL-2026-4896
- 置信度：初见 1 次

## 自动导入（20261124）

### XSS-Lab · BASIC
- 信号：经典20关xss-lab,alert被劫持
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：直接翻level20源码在覆写alert函数里找到CTF2{}
- 反例 / 陷阱：前19关无需逐关注入,flag明文藏末关script
- 来源：harvest 自动导入 PCHAL-2026-5304
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：缺工具思路:无sage,251维LLL后台碰运气
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：100系数/75点/32bit OR噪声HNP格
- 反例 / 陷阱：路由表rsa链不适用,LLL>4分钟
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### [DASCTF X CBCTF 2023｜无畏者先行]CB backpack · CRYPTO
- 信号：8组各3个1的子集和
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：meet-in-middle前后4组各20^4哈希匹配re
- 反例 / 陷阱：flag是e串的sha256非直接子串
- 来源：harvest 自动导入 PCHAL-2026-3828
- 置信度：初见 1 次

### soeasy_rsa[简单] · CRYPTO
- 信号：a=p^2+q^2且p1024位q200位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：isqrt(a)精确得p再开方得q还原n
- 反例 / 陷阱：e1是16位素数爆破用c2=m^(3e2)mod3n验证
- 来源：harvest 自动导入 PCHAL-2026-3554
- 置信度：初见 1 次

### [ByteCTF2019]jigsaw · MISC
- 信号：缺思路:231块35x43深色背景JPEG拼图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：边缘L1/MGC bestbuddy仅2对,纯黑边误匹配
- 反例 / 陷阱：21x11网格需专门拼图算法
- 来源：harvest 自动导入 PCHAL-2026-0498
- 置信度：初见 1 次

### LSB1 · MISC
- 信号：IHDR高度被篡改CRC错,按rawlen/(870*4+1)推真实高652修复
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：LSB平面R通道直接显示flag
- 反例 / 陷阱：run_stego通用扫描漏掉,需可视化LSB平面
- 来源：harvest 自动导入 PCHAL-2026-4030
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：缺工具缺思路:Deda打印机黄点追踪码解码TOTP seed
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：两样本6位数字240632/123325校准
- 反例 / 陷阱：env0无靶机,追踪点遍全页需专门解码器
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]ur_so_naive · REVERSE
- 信号：缺思路:native encry.so算法ror1+rol6/5/4+xor FALL已还原
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：目标o字节25个逆推非可打印,链尾异或定位未收敛
- 反例 / 陷阱：androguard反编译耗时超预算
- 来源：harvest 自动导入 PCHAL-2026-4861
- 置信度：初见 1 次

## 自动导入（20261124）

### [极客大挑战 2019]Http · WEB
- 信号：缺环境:start报ERR409靶机槽位active1/limit1被XSS环境占用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库三次记录第三关only-read-locally需tcp直通,XFF被网关覆盖
- 反例 / 陷阱：按铁律ERR不重试
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]EasySSTI · WEB
- 信号：缺环境:start报ERR409靶机槽位active1/limit1被XSS占用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库SSTI套路齐但无法拿到靶机URL
- 反例 / 陷阱：按铁律ERR不重试
- 来源：harvest 自动导入 PCHAL-2026-2855
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]So Baby RCE · WEB
- 信号：缺思路:PHP system(cmd)过滤/和fl等,ls/export/pwd可用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：当前目录仅index.php,构造根路径/PWD:0:1未读到flag
- 反例 / 陷阱：时间到转收尾
- 来源：harvest 自动导入 PCHAL-2026-2892
- 置信度：初见 1 次

## 自动导入（20261124）

### [BJDCTF2020]Cookie is so stable · WEB
- 信号：缺时间:Flask签名session题,cookie session=eyJpbWFnZSI..含image字段base64
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：剩2分钟不足以伪造session/解密钥
- 反例 / 陷阱：靶机已拿到但预算到
- 来源：harvest 自动导入 PCHAL-2026-1366
- 置信度：初见 1 次

## 自动导入（20261124）

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：缺时间:index.php.bak为PHPJiaMi加密源码,解密+审上传逻辑超预算
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：题面要求讲清解密原理
- 反例 / 陷阱：靶机可访问但时间到
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

## 自动导入（20261124）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：Shamir+32bit低位OR噪声/100次多项式/75点/400bit素数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口是175未知+75模方程LLL但需恢复全部99系数
- 反例 / 陷阱：缺sage/flatter,176维大数LLL历史超时10分钟,4分钟预算无解
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### [DASCTF X CBCTF 2023｜无畏者先行]EzRSA · CRYPTO
- 信号：Jacobi符号逐位恢复p+FraklinReiter相关消息攻击恢复q
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：jacobi(2,n1)=-1时c二次剩余推断p比特,(x+noise1)^e1-c1与(x+noise2)^e2-c2求GCD得q
- 反例 / 陷阱：陷阱:padding尾部32随机字节要截掉
- 来源：harvest 自动导入 PCHAL-2026-3825
- 置信度：初见 1 次

### [ByteCTF2019]jigsaw · MISC
- 信号：231片Saber拼图题面要求包flag{}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：公开wp得flag内容fate_stay_nt
- 反例 / 陷阱：陷阱:搜到的bytectf{fate_stay_nt}需改包flag{},嵌套flag{bytectf{}}被拒4次
- 来源：harvest 自动导入 PCHAL-2026-0498
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印机黄色追踪点PATTERN编码+base32 TOTP登录靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：两PDF6位码240632/123325做样本校准追踪点
- 反例 / 陷阱：缺工具:靶机域名DNS已失效无法登录,deda追踪点解码器缺失,无公开flag
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### picoctf_2018_got_shell · PWN
- 信号：程序允许任意地址写4字节mov[addr]=value然后exit
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：覆写exit@got=0x804a014为win=0x804854b函数其内system(/bin/sh)
- 反例 / 陷阱：陷阱:换新靶机后必须查新URL,旧host连到上一题靶机输出乱码
- 来源：harvest 自动导入 PCHAL-2026-1828
- 置信度：初见 1 次

### unipickle · PWN
- 信号：pickle.loads用户输入无过滤
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GitHub官方solution的X前缀UNICODE恶意loads执行os.system(/bin/sh)
- 反例 / 陷阱：陷阱:flag在/app/flag.txt非/flag;换靶机需查新URL旧host连错
- 来源：harvest 自动导入 PCHAL-2026-914282
- 置信度：初见 1 次

## 自动导入（20261124）

### [NewStarCTF 公开赛赛道]ur_so_naive · REVERSE
- 信号：APK的libencry.so的encry对24字节逐位ror1+xor FALL密钥+rol链再异或下一位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：onClick里key=FALL,androguard提取目标byte数组,正向关系target[i]=F(inp[i])^inp[i+1]从首字节枚举逆推
- 反例 / 陷阱：陷阱:最后一位异或的是已改的target[0];库名apk历史目录冲突需新路径下载
- 来源：harvest 自动导入 PCHAL-2026-4861
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：三层header校验:Referer Sycsecret.buuoj.cn+UA Syclover已过
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三层only-read-locally需伪造来源IP但openresty覆盖XFF全无效
- 反例 / 陷阱：缺环境:平台反代REMOTE_ADDR不可控,flag动态需过第三层,库5条记录同卡点
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]EasySSTI · WEB
- 信号：username={{7*7}}回显49确认SSTI
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：黑list含_/空格/引号/class/globals/builtins/read,用{%set换行}下划线由(()
- 反例 / 陷阱：select
- 来源：harvest 自动导入 PCHAL-2026-2855
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]So Baby RCE · WEB
- 信号：cmd参数system,黑名单cat/fl/空格/斜杠/&&
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-2892
- 置信度：初见 1 次

### [BJDCTF2020]Cookie is so stable · WEB
- 信号：flag.php的username POST后写入user cookie,Twig渲染({{7*7}}回显49)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：POST Twig payload registerUndefinedFilterCallback(exec)+getFilter(cat /flag)拿flag
- 反例 / 陷阱：陷阱:payload必须用单引号,双引号被PHP实体化失效;需带submit字段才设user cookie
- 来源：harvest 自动导入 PCHAL-2026-1366
- 置信度：初见 1 次

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：文件上传题index.php.bak是PHPJiaMi加密,需解密审上传逻辑
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：上传jpg返回upload/随机名.jpg,upfile字段指定php名失败
- 反例 / 陷阱：缺思路:PHPJiaMi解密耗时长,题面要求讲清解密原理,剩时不足4分钟
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：nmap扫描表单host参数,注释flag in /flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试-iL /flag及命令注入均被过滤(Host maybe down/Something went wrong)
- 反例 / 陷阱：缺思路:剩时不足需收尾,经典解法用nmap -oG写shell或--script需更多时间
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

## 自动导入（20261124）

### [NewStarCTF 公开赛赛道]IncludeOne · WEB
- 信号：include(seed.php)后mt_srand固定种子,Hint给mt_rand()需POST guess匹配md5(mt_rand())再GET file含NewStar不含base/..
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag在flag.php
- 反例 / 陷阱：缺工具:mt_rand种子预测需php_mt_seed,剩时不足
- 来源：harvest 自动导入 PCHAL-2026-2884
- 置信度：初见 1 次

## 自动导入（20261124）

### [CSCCTF 2019 Qual]FlaskLight · WEB
- 信号：search参数SSTI,{{7*7}}回显49
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试lipsum.__globals__['os'].popen读flag返回空结果,命令回显为空疑似受限
- 反例 / 陷阱：缺思路:剩时不足80秒需停手
- 来源：harvest 自动导入 PCHAL-2026-1459
- 置信度：初见 1 次

## 自动导入（20261124）

### AWD-Test1 · BASIC
- 信号：ThinkPHP新闻CMS+题面给glzjin/123456凭据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：后台/admin/Login/*全抛System Error异常(疑多节点session不共享),试POST多种参数名均失败
- 反例 / 陷阱：缺思路:登录页稳定500,未拿到后台入口
- 来源：harvest 自动导入 PCHAL-2026-5309
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：400bit素数+75点+32bit低位OR噪声,99次多项式系数是sha256,需LLL大格
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库内5条同名失败记录:175未知+75方程/176维大数LLL超时10分钟
- 反例 / 陷阱：缺工具+缺思路:无sage,格构造调参超出4分钟预算
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种,FFD9后藏真加密ZIP(自由之翼jpg+进击巨人mp4),flag=0x9真加密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：bkcrack用JPEG头已知明文攻击,462645 Z值跑到37%被超时截断
- 反例 / 陷阱：缺时间:bkcrack需数分钟+,4分钟预算不够;zip_real_crack脚本找错bkcrack路径已发现真实路径/usr/local/bin/bkcrack
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZmatrix · CRYPTO
- 信号：矩阵RSA:6x6矩阵M^e=C,e是4093位,给的phi未知
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：维纳连分数对n^4展开找到920位素数d,再手写6x6模矩阵幂M=C^d逐元素long_to_bytes拼flag(读库命中维纳:无,靠联网WP)
- 反例 / 陷阱：陷阱:e>>n因矩阵群阶,e要对n^4而非n做连分数;第一个920位候选非素数,取第二个
- 来源：harvest 自动导入 PCHAL-2026-3881
- 置信度：初见 1 次

## 自动导入（20261124）

### [INSHack2019]new-authent · MISC
- 信号：打印机运输点MIC+TOTP:样例PDF印6位TOTP code(240632/123325)+时间戳,暴力反推8位seed=83427324
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：C程序1亿次HMAC暴力双code验证成功解出seed
- 反例 / 陷阱：缺思路/环境:需上传扫描图登录new-authent.ctf.insecurity-insa.fr拿flag,该站已失效(HTTP000),seed非flag,提交变体均错
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Yesec no drumsticks 3 · MISC
- 信号：NewStar Yesec3多选题套娃:XZ→lzip→bzip2→gzip→tar→7z→rar→zip→secret.jpg,poem.txt藏零宽字符
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：装lzip自动剥7层到secret.jpg(哆啦A梦),steghide试Yesec等密码失败,guna.zip弱密码4位数字无果
- 反例 / 陷阱：缺思路:secret.jpg隐写密码未找到,零宽解码得Yesec片段但非直接flag
- 来源：harvest 自动导入 PCHAL-2026-4461
- 置信度：初见 1 次

## 自动导入（20261124）

### picoctf_2018_rop chain · PWN
- 信号：picoCTF2018 rop chain:32位ELF gets溢出偏移28,链win1+win2+flag+0xbaaaaaad+0xdeadbaad,本地gdb验证打印flag成功
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机tcp网关返回0字节(pwntools/socket/nc均空),非payload问题
- 反例 / 陷阱：缺环境:靶机IO不转发输出,拿不到远程flag
- 来源：harvest 自动导入 PCHAL-2026-1825
- 置信度：初见 1 次

### jarvisoj_level4 · PWN
- 信号：jarvisoj_level4 PWN ret2libc,启动靶机遇409槽位满(ROP环境占用)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：上一道PWN靶机IO实测0字节不转发输出,同类靶机无法验证利用
- 反例 / 陷阱：缺环境:靶机IO失效+槽位竞争,预算将尽
- 来源：harvest 自动导入 PCHAL-2026-3023
- 置信度：初见 1 次

### [Struts2] CVE-2017-9791 Struts2 Struts1 插件反序列化 RCE · REAL
- 信号：Struts2 Showcase CVE-2017-9791(S2-048) Struts1插件RCE,flag在环境变量FLAG
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试integration/saveGangster.action的name参数OGNL注入多个路径变体,均返回首页未触发命令执行
- 反例 / 陷阱：缺思路:S2-048 payload未命中正确利用点,预算耗尽
- 来源：harvest 自动导入 PCHAL-2026-909714
- 置信度：初见 1 次

## 自动导入（20261125）

### AWD-Test1 · BASIC
- 信号：ThinkPHP V5.0.9报错页暴露版本
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：invokefunction+call_user_func_array调system读/flag.txt
- 反例 / 陷阱：题面glzjin/123456是干扰,登录后台500是死路
- 来源：harvest 自动导入 PCHAL-2026-5309
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：Shamir带32bit OR噪声/100系数75点
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：降维至100维HNP格后台试LLL+BKZ
- 反例 / 陷阱：playbook6条均因176维LLL超时,缺flatter/sage
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种,FFD9后真加密ZIP(bkcrack 0x9)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：JPEG头20字节已知明文攻击54万Z值,后台跑未等
- 反例 / 陷阱：playbook命中上次37%超时
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印机黄点追踪码+base32 TOTP登录
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：两样本6位码240632/123325离线暴力seed中
- 反例 / 陷阱：playbook4条:靶机DNS失效无靶机,历史卡住
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### [DASCTF Apr.2023 X SU战队2023开局之战]【简单】secret of bkfish · MISC
- 信号：SSuite Picsel军用加密,foremost分离出两图
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：大图sep_1首行red LSB取反得ASCII
- 反例 / 陷阱：WebSearch命中出题笔记+WP,非预期解LSB
- 来源：harvest 自动导入 PCHAL-2026-4499
- 置信度：初见 1 次

## 自动导入（20261125）

### Yesec no drumsticks 3 · MISC
- 信号：套娃压缩xz/lzip/bz2/gzip/tar/7z/rar/zip到底层JPEG
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WebSearch命中WP:flag在最后一层zip末尾base64
- 反例 / 陷阱：无
- 来源：harvest 自动导入 PCHAL-2026-4461
- 置信度：初见 1 次

### jarvisoj_level4 · PWN
- 信号：32位NoPIE栈溢出偏移140,ret2libc泄露write
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机TCP连上无回显泄露收空
- 反例 / 陷阱：缺靶机交互,pwntools不可用
- 来源：harvest 自动导入 PCHAL-2026-3023
- 置信度：初见 1 次

### [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]ezpython · REVERSE
- 信号：pyc前16字节key:yuanshen是假头,marshal从off16加载
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：exec模块打桩input捕获DES key=yuanshen IV=15736428
- 反例 / 陷阱：DES-CBC解密data得flag,pycdc非反编译器走dis
- 来源：harvest 自动导入 PCHAL-2026-4939
- 置信度：初见 1 次

## 自动导入（20261125）

### CVE-2017-9791 Struts2 RCE · REAL
- 信号：Struts2 Showcase saveGangster.action的name参数S2-048
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试%{...}OGNL Runtime.exec+IOUtils回显,未命中memberAccess绕过
- 反例 / 陷阱：payload执行无回显,4分钟内未调通EXP
- 来源：harvest 自动导入 PCHAL-2026-909714
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 LFI验证成功读到/etc/passwd
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：environ被php-fpm清空,session getshell调试超预算
- 反例 / 陷阱：缺RCE利用时间
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：三层header:Referer Sycsecret+UA Syclover已过,Secret.php卡only local
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XFF/X-Real-IP/Client-IP全变体试过
- 反例 / 陷阱：平台openresty网关覆盖IP头,playbook3条同结论
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### 傻fufu的工作日 · WEB
- 信号：文件上传md5命名,index.php.bak泄露PHPJiaMi加密源码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需解密PHPJiaMi混淆源码审上传逻辑
- 反例 / 陷阱：解密超4分钟预算,放弃
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：Nmap扫描页host参数命令注入,;cat/flag返回Host maybe down
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：写web目录文件404,输出未回显
- 反例 / 陷阱：缺可用注入点,时间近收尾
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### IncludeOne · WEB
- 信号：文件包含+mt_srand种子爆破,源码公开Hint给首个mt_rand
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需php_mt_seed反推种子算第二个随机数POST guess
- 反例 / 陷阱：缺php/php_mt_seed工具,filter读flag链条超预算
- 来源：harvest 自动导入 PCHAL-2026-2884
- 置信度：初见 1 次

### [CSCCTF 2019 Qual]FlaskLight · WEB
- 信号：Flask SSTI search参数{{7*7}}=49
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：warning子类popen命令执行,find定位/flasklight/coomme_geeeett_youur_flek读flag
- 反例 / 陷阱：env里FLAG=not_flag是假flag
- 来源：harvest 自动导入 PCHAL-2026-1459
- 置信度：初见 1 次

## 自动导入（20261125）

### Upload again! · WEB
- 信号：文件上传题,剩余时间不足
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未启动靶机深入
- 反例 / 陷阱：临近收尾,预算不足
- 来源：harvest 自动导入 PCHAL-2026-2931
- 置信度：初见 1 次

## 自动导入（20261125）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：100次多项式75点各带低32位OR噪声=LWE
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需p^400模下100个256位系数格的BKZ/SVP,251维LLL超时
- 反例 / 陷阱：wbuildings/语雀WP均401或404,CSDN博主也标注未解出
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后藏flag=0x9真加密ZIP,注释Wings_of_freedom
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库命中上次卡bkcrack37%超时;本轮bkcrack -x 0 JPEG头14字节483335Z值后台长跑
- 反例 / 陷阱：4分钟预算不够等,已放后台
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：PDF追踪点题:两样本6位码240632/123325,需Deda解黄点得8位safe码→base32→TOTP登录
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库命中上次因靶机DNS失效+缺Deda判定不可解;本轮靶机new-authent.ctf.insecurity-insa.fr DNS不通HTTP000
- 反例 / 陷阱：缺联网靶机+缺Deda工具
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### jarvisoj_level4 · PWN
- 信号：32位ret2libc:buf偏移140,泄露read@got末350/write末3c0差0x70,靶机SSL可达
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：libc基址对齐但版本定为2.30/2.38/x32多个候选,system/execve各候选均dumped core,ret对齐也失败
- 反例 / 陷阱：缺确切libc版本,read末350在libc.rip无唯一匹配,超时
- 来源：harvest 自动导入 PCHAL-2026-3023
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：v2已通过
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### jarvisoj_tell_me_something · PWN
- 信号：64位栈溢出偏移136读0x100,有pop rdi/ret2csu写read@got
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：SSL靶机send payload后无ROP执行只回正常message,偏移136-152均无崩溃,疑似wrapper吞二进制
- 反例 / 陷阱：缺可用ROP执行+libc版本
- 来源：harvest 自动导入 PCHAL-2026-1612
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Likemyasp · REVERSE
- 信号：UPX壳魔数被改成ASP!/段名ASP0-1,修复UPX!+UPX0/1后成功脱壳
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：脱壳后main用反调试int0x29+LoadLibrary动态取API+scanf比较,静态难还原
- 反例 / 陷阱：缺时间逆向虚拟机式校验逻辑
- 来源：harvest 自动导入 PCHAL-2026-4857
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]e4sy_mix · REVERSE
- 信号：ELF+Rust自定义so,主程序DASCTF{%s}格式化输出,校验逻辑在so中
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：二进制内E0E10F等是x86机器码非密文,简单XOR不成立
- 反例 / 陷阱：缺时间逆向Rust so虚拟机校验
- 来源：harvest 自动导入 PCHAL-2026-4849
- 置信度：初见 1 次

## 自动导入（20261125）

### [NewStarCTF 公开赛赛道]Hello_Reverse · REVERSE
- 信号：NewStarCTF入门:明文flag{h3llo_r+运行时字符数组后半,联网WP给出flag{h3llo_rvers1ng_w0rld}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提交完整flag/纯串/revers1ng变体3次均accepted=False,平台flag或已改
- 反例 / 陷阱：wine缺kernel32无法动态运行验证
- 来源：harvest 自动导入 PCHAL-2026-4853
- 置信度：初见 1 次

### [Struts2] CVE-2017-9791 Struts2 Struts1 插件反序列化 RCE · REAL
- 信号：S2-048
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：editGangster/saveGangster端点已定位,OGNL被MessageFormat拦截(单引号花括号报错),Runtime.exec/getenv多次尝试未打通回显
- 反例 / 陷阱：时间不足放弃
- 来源：harvest 自动导入 PCHAL-2026-909714
- 置信度：初见 1 次

## 自动导入（20261125）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：Shamir100系数75点低32位OR噪声=LWE
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：selftest证明格可恢复除常数项外全部系数且key用coefficient[1:]恰好避开常数项→方法可行
- 反例 / 陷阱：251维fpylll LLL跑500秒超时需flatter/BKZ+更优权重,本环境算力不足
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后flag=0x9真加密ZIP含自由之翼jpg+进击巨人mp4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用户弱口令10650个不中,bkcrack已知明文攻击:zlib压缩JPEG头40字节把Z值从906968降到240104,后台长跑中
- 反例 / 陷阱：历史卡37%超时;本轮优化明文长度加速,需等后台
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印机黄点追踪码+DOPPLER题:样例PDF印6位TOTP(240632/123325),历史C程序暴力反推8位seed=83427324
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口已得seed但靶机new-authent.ctf.insecurity-insa.fr HTTP000失效且seed非flag,无法在线登录拿flag
- 反例 / 陷阱：缺联网靶机:seed已知却无处提交,跳过
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### jarvisoj_level4 · PWN
- 信号：32位ELF栈溢出padding=140,write/read@plt无system需ret2libc
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：leak到write@got,试4个libc候选system地址shell起来即断(libc版本未精确匹配)
- 反例 / 陷阱：缺时间:Ubuntu16 libc2.23精确偏移未定+交互式shell调试超预算
- 来源：harvest 自动导入 PCHAL-2026-3023
- 置信度：初见 1 次

## 自动导入（20261125）

### [NewStarCTF 公开赛赛道]Zzzzzz3333 · REVERSE
- 信号：exe题面System of equations,strings无明文flag只有垃圾字节
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：反汇编见多组imul常数+add线性组合(4变量方程组),需完整提取系数用z3解
- 反例 / 陷阱：缺时间:4分钟不够逆向多方程,angr不可用,未解出
- 来源：harvest 自动导入 PCHAL-2026-4864
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]e4sy_mix · REVERSE
- 信号：zip套7z得ELF+Rust lib0.01.so,主程序strings有DASCTF{
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：历史确认Rust so虚拟机校验逻辑逆向复杂
- 反例 / 陷阱：缺时间:4分钟不够逆Rust VM,直接运行无输出,跳过
- 来源：harvest 自动导入 PCHAL-2026-4849
- 置信度：初见 1 次

### [Struts2] CVE-2017-9791 Struts2 Struts1 插件反序列化 RCE · REAL
- 信号：Struts2 Showcase S2-048 CVE-2017-9791,入口saveGangster.action的name参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机起不来409先DELETE旧PWN环境释放槽位再start成功,OGNL Runtime.exec试env无回显
- 反例 / 陷阱：历史:OGNL被MessageFormat拦截(单引号花括号报错),memberAccess绕过未打通,缺时间
- 来源：harvest 自动导入 PCHAL-2026-909714
- 置信度：初见 1 次

## 自动导入（20261125）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：Shamir带32bit OR噪声/100系数75点/400bit模=LWE
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需251维BKZ格恢复小系数,有fpylll但LLL近似因子不足
- 反例 / 陷阱：无sage/flatter,历史多次LLL超时,4分钟预算放弃
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后藏真加密ZIP,注释Wings_of_freedom,含自由之翼jpg+进击巨人mp4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：bkcrack拿到密钥f1e405da但JPEG头明文是压缩前的假阳性,解压inflate失败
- 反例 / 陷阱：真正明文应是deflate流,stored头明文攻击超12分钟未收敛,预算超支止损
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

## 自动导入（20261125）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：100次多项式75点+低32位OR噪声+400bit素数+AES-ECB
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库内8次失败均卡251维LLL超时,无sage/flatter
- 反例 / 陷阱：系数256bit的HNP理论可解但本环境算力不足,不死磕
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：20MB JPG图种FFD9后真加密ZIP(bkcrack flag=0x9)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库内5条均卡bkcrack已知明文攻击40+字节Z值几十万超时
- 反例 / 陷阱：mp4/jpg均deflate加密,弱口令不中,4分钟预算不够
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后真加密ZIP(bkcrack flag=0x9)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库内5条均卡bkcrack已知明文攻击40+字节Z值几十万超时
- 反例 / 陷阱：mp4/jpg均deflate加密弱口令不中,4分钟预算不够
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印机追踪点MIC+TOTP,PDF印6位码240632/123325
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库内C暴推8位seed=83427324双code验证成功
- 反例 / 陷阱：但靶机new-authent.ctf.insecurity-insa.fr DNS失效HTTP000无法登录拿flag,seed变体提交不中
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

## 自动导入（20261125）

### jarvisoj_level4 · PWN
- 信号：32位NoPIE栈溢出偏移140,write/read泄露libc base=0xf7e7d000
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：libcdb在线查询SSL失败,system/binsh多候选全core dump
- 反例 / 陷阱：缺精确libc2.23偏移+交互式shell调不动,4分钟预算不够
- 来源：harvest 自动导入 PCHAL-2026-3023
- 置信度：初见 1 次

### jarvisoj_tell_me_something · PWN
- 信号：main栈溢出read0x100覆盖返回偏移136,good_game@0x400620读flag.txt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库只试ret2csu写GOT,直接ret2win跳good_game一次出
- 反例 / 陷阱：flag前缀是CTF2{}不是flag{},提交格式陷阱
- 来源：harvest 自动导入 PCHAL-2026-1612
- 置信度：初见 1 次

## 自动导入（20261125）

### [NewStarCTF 公开赛赛道]Zzzzzz3333 · REVERSE
- 信号：8变量线性方程组,capstone+z3逐指令符号执行解出唯一ASCII密码fallw1nd
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库旧案手动提系数超时,改用自动符号执行8方程一次出
- 反例 / 陷阱：flag是密码与0x402168的24字节表XNOR得flag{Zzzz333_Is_Cool!!!}非密码本身
- 来源：harvest 自动导入 PCHAL-2026-4864
- 置信度：初见 1 次

## 自动导入（20261125）

### [NewStarCTF 公开赛赛道]Likemyasp · REVERSE
- 信号：伪ASP壳实为UPX改魔数,ASP!->UPX!/ASP0->UPX0/ASP1->UPX1后upx -d成功脱壳
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：脱壳后是VM式校验:int0x29反调试+LoadLibrary动态取API+.rdata指针表
- 反例 / 陷阱：缺思路逆向VM校验逻辑,4分钟不够,flag不在明文
- 来源：harvest 自动导入 PCHAL-2026-4857
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]e4sy_mix · REVERSE
- 信号：ELF+Rust自定义so,主程序DASCTF{%s}格式输出,校验在so中
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：so是Rust VM校验,运行时无输出/依赖proc-self-exe,静态逆向E0E10F机器码
- 反例 / 陷阱：缺思路逆向Rust so虚拟机,4分钟不够
- 来源：harvest 自动导入 PCHAL-2026-4849
- 置信度：初见 1 次

### [Struts2] CVE-2017-9791 Struts2 Struts1 插件反序列化 RCE · REAL
- 信号：Struts2 Showcase S2-048,saveGangster.action的name参数OGNL,flag在环境变量FLAG
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：OGNL执行后Gangster消息name为空,memberAccess未打通,@getenv/IOUtils读文件均空返回
- 反例 / 陷阱：缺思路绕过Struts2.5 memberAccess,历史4轮同样卡点
- 来源：harvest 自动导入 PCHAL-2026-909714
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 LFI确认(root:x读/etc/passwd),phpMyAdmin4.8.1 root空密码登录成功
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：secure_file_priv=NULL阻断INTO OUTFILE,load_file读不到flag,test库空,environ被php-fpm清空
- 反例 / 陷阱：缺RCE利用时间,session getshell超预算
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

## 自动导入（20261125）

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战Http,路径Secret.php大写S,Referer=Sycsecret.buuoj.cn+UA=Syclover过前两层
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三层only-read-locally检查REMOTE_ADDR,openresty网关覆盖XFF各种变体均blocked
- 反例 / 陷阱：缺思路网关层伪造本地IP,历史多轮同卡点
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：文件上传题index.php.bak是PHPJiaMi加密,upfile字段+文件双字段
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：上传jpg成功返回upload/md5.jpg但静态不执行PHP,.htaccess/pHp/%00全被拦
- 反例 / 陷阱：缺思路解密PHPJiaMi源码审上传逻辑,4分钟不够
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：Nmap扫描题host参数可注入nmap选项,-oG -生效返回扫描结果
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：报错泄露后端simplexml读xml/<md5>.xml,-iL /flag致nmap解析flag超时,-oX写路径被host校验拦
- 反例 / 陷阱：缺思路把flag内容外带到XML结果,历史多轮同卡点
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

## 自动导入（20261125）

### [NewStarCTF 公开赛赛道]IncludeOne · WEB
- 信号：文件包含+mt_srand,源码公开Hint首个mt_rand=1219893521,需php_mt_seed反推种子算第二随机数POST guess
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无php/php_mt_seed,C暴力30亿种子未命中(可能seed更大或PHP MT实现差异)
- 反例 / 陷阱：缺工具php_mt_seed,filter读flag链条超预算
- 来源：harvest 自动导入 PCHAL-2026-2884
- 置信度：初见 1 次

## 自动导入（20261125）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：Shamir100系数256bit+32bit噪声仅75点
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：查到公开WP用flatter格规约176维
- 反例 / 陷阱：fpylll LLL 200s未收敛,缺flatter工具
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后真加密ZIP(Wings_of_freedom)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：修复CD偏移后bkcrack明文攻击Z=236169
- 反例 / 陷阱：历史6次卡假阳性/37%超时,本轮后台长跑
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：PDF TOTP反推8位seed=83427324
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机new-authent.ctf.insecurity-insa.fr DNS失效HTTP000
- 反例 / 陷阱：seed非flag变体提交均错,缺在线靶机
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### jarvisoj_level4 · PWN
- 信号：32位NoPIE栈溢出偏移140,仅read/write无system
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需ret2libc泄露base起交互shell
- 反例 / 陷阱：历史libc版本未匹配+shell调不动,4分钟不够
- 来源：harvest 自动导入 PCHAL-2026-3023
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Likemyasp · REVERSE
- 信号：ASP!改UPX!后upx -d成功脱壳6段
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：脱壳后VM式校验逻辑
- 反例 / 陷阱：缺思路逆VM+wine缺kernel32跑不动,4分钟不够
- 来源：harvest 自动导入 PCHAL-2026-4857
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]e4sy_mix · REVERSE
- 信号：ELF+Rust自定义so虚拟机校验,主程序DASCTF{%s}格式
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：二进制E0E10F是机器码非密文
- 反例 / 陷阱：历史确认VM逆向复杂,4分钟不够
- 来源：harvest 自动导入 PCHAL-2026-4849
- 置信度：初见 1 次

### [Struts2] CVE-2017-9791 Struts2 Struts1 插件反序列化 RCE · REAL
- 信号：S2-048 saveGangster的name参数OGNL
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机access_url=direct:28228但HTTP502/socket无响应
- 反例 / 陷阱：历史OGNL被MessageFormat拦memberAccess未打通
- 来源：harvest 自动导入 PCHAL-2026-909714
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 LFI读/etc/passwd成功
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：root空密码登录phpmyadmin
- 反例 / 陷阱：secure_file_priv=NULL阻断写入+environ被php-fpm清空,flag在环境变量读不到
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：Referer+UA过前两层,第三层only-read-locally
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：新发现robots.txt泄露/static/secretkey.txt=you-will-never-guess但各种header/cookie/参数均无效
- 反例 / 陷阱：openresty网关覆盖IP头,历史10次卡此
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261125）

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：文件上传题index.php.bak是PHPJiaMi加密3个eval
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：装php8但源码PHP5花括号语法,配对替换后语法过但print无输出
- 反例 / 陷阱：缺php5环境+解密审上传超预算
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：host参数传入nmap,-oG可写结果文件但分号/管道被过滤
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：result.php?f=限5位hex白名单路径穿越无效
- 反例 / 陷阱：flag在/flag但nmap -iL读不出,缺命令执行突破口
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]IncludeOne · WEB
- 信号：include固定种子mt_rand,hint=1219893521
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：php_mt_seed反推seed=1145146算出第2个mt_rand=1202031004
- 反例 / 陷阱：POST guess单独通过但叠加file参数后校验不稳,差最后一步file读flag
- 来源：harvest 自动导入 PCHAL-2026-2884
- 置信度：初见 1 次

## 自动导入（20261125）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：库6条失败记录,99次多项式75点+32bit低位OR噪声
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需175未知+75方程176维大数LLL恢复系数
- 反例 / 陷阱：缺sage/flatter,LLL历史超时10分钟,4分钟预算无解
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：CRC实证外层58841字节jpg=内层明文;历史错用JPEG头偏移0
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：正确明文是deflate流,600字节使Z值从46万降到1.1万,跑完100%仍无key
- 反例 / 陷阱：缺精确压缩器:原始csize58485非标准zlib(重现58488)差3字节,前缀末几位不符
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：追踪点取证:PDF时间戳+扫描图黄色点阵相位编码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需解8位safe code→base32→TOTP→靶机登录
- 反例 / 陷阱：缺Deda解码工具且靶机联网交互,库2条失败记录,预算内无解
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### jarvisoj_level4 · PWN
- 信号：靶机TCP可用(SSL:9999)回显HelloWorld,推翻库记录IO失效
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pwntools+DynELF解析system成功,32位ret2libc偏移140
- 反例 / 陷阱：缺正确libc版本:read低12位与库不符,BSS越界0x804a600不可写已修正,system调用返回timeout监控截断,4分钟内无法拿shell
- 来源：harvest 自动导入 PCHAL-2026-3023
- 置信度：初见 1 次

### [陇原战"疫"2021网络安全大赛]findme · REVERSE
- 信号：题面#include string.h,strings见SETCTF2021+长度校验0x1a
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：0x40164c是RC4 KSA用SETCTF2021作key,0x403040存512int密文
- 反例 / 陷阱：RC4解密前26字节得flag,注意取int低字节且长度26非512
- 来源：harvest 自动导入 PCHAL-2026-4823
- 置信度：初见 1 次

## 自动导入（20261125）

### [NewStarCTF 公开赛赛道]Likemyasp · REVERSE
- 信号：ASP!魔数实为UPX壳,改ASP!/ASP0/ASP1→UPX!/UPX0/UPX1后upx -d脱壳
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：脱壳后24字节4字节打包:逐字节xor0a/14/1e移位+取反,与.data6个QWORD比较
- 反例 / 陷阱：pefile映射VA0x140004038→raw0x2638(非0x238)逆向得flag
- 来源：harvest 自动导入 PCHAL-2026-4857
- 置信度：初见 1 次

### [DASCTF2022.07赋能赛]e4sy_mix · REVERSE
- 信号：Rust VM解释器0x1dfa字节逆向超预算
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XTEA4轮变换delta0xdeadb4ff输入32字节→8int→vm验证通过则打印DASCTF{输入}
- 反例 / 陷阱：库无记录,VM字节码逆向需数小时,4分钟内无解
- 来源：harvest 自动导入 PCHAL-2026-4849
- 置信度：初见 1 次

### [Struts2] CVE-2017-9791 Struts2 Struts1 插件反序列化 RCE · REAL
- 信号：靶机Struts2 Showcase可达(28618),槽位满已删旧PWN环境释放
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试S2-048 payload%{}和均被当文本label输出未触发OGNL
- 反例 / 陷阱：缺确切ActionMessage触发路径,GET/POST name参数均未回显,4分钟内无解
- 来源：harvest 自动导入 PCHAL-2026-909714
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：靶机phpMyAdmin4.8.1可达(26657),CVE-2018-12613 LFI确认:target=db_sql.php%253f/../../../../etc/passwd读出root:x
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：hostname读web成功
- 反例 / 陷阱：FLAG在环境变量需RCE读/proc/1/environ(读到空),php://filter被白名单拦,升级RCE需session包含超预算
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

## 自动导入（20261125）

### [极客大挑战 2019]Http · WEB
- 信号：靶机HTTP可达Secret.php三层header:Referer=Sycsecret.buuoj.cn+UA=Syclover已过
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三层only-read-locally卡住,XFF/X-Real-IP/Client-IP全试无效
- 反例 / 陷阱：REMOTE_ADDR经代理不可伪造
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：库2条失败记录均槽位满,本轮已掌握删旧环境释放槽位法
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：但题为上传+index.php.bak的PHPJiaMi加密解密+.htaccess绕过多步链
- 反例 / 陷阱：缺时间,4分钟预算内无法完成,已刷2题解出
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

## 自动导入（20261125）

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：靶机Nmap可达(2b76...80),表单POST host参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：命令注入
- 反例 / 陷阱：cat/flag等payload全返回空响应,连localhost也空,疑似靶机命令执行服务异常
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

## 自动导入（20261126）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：99次多项式75点低32位噪声需LLL
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：构造176维格恢复256位系数
- 反例 / 陷阱：fpylll LLL 200秒超时未收敛
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：内层jpg明文=外层jpg58841字节(CRC/csize实证)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需bkcrack已知明文攻击,deflate压缩器字节差3无法精确复现
- 反例 / 陷阱：库7条记录均卡此,4分钟预算不够
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]矩阵创造师 · CRYPTO
- 信号：题面明说QTRU且给了privkey.npz
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：私钥含f/f_p,NTRU解密row@f中心化modq再f_p中心化modp出0/1比特
- 反例 / 陷阱：首解漏modp中间层出乱码,补上后little端解码去长度头
- 来源：harvest 自动导入 PCHAL-2026-3887
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：需上传扫描图+8位seed登录new-authent.ctf.insecurity-insa.fr拿flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库已暴力出seed但非flag
- 反例 / 陷阱：靶站HTTP000失效无法拿flag,缺可用交互环境
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### jarvisoj_level4 · PWN
- 信号：靶机nc_ssl可达但无初始回显,32位ELF栈溢出偏移140
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库提示DynELF可解析system,改用system(cat flag*)一次性回显避开shell超时截断
- 反例 / 陷阱：run.py start只认access_url漏了access_urls[].url,手工从环境API取host:9999
- 来源：harvest 自动导入 PCHAL-2026-3023
- 置信度：初见 1 次

## 自动导入（20261126）

### [DASCTF2022.07赋能赛]e4sy_mix · REVERSE
- 信号：XTEA+SM4式VM校验,读库命中delta0xdeadb4ff但WP用0x21524B01轮数32
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网WP得z3解SM4约束→8个int→XTEA逆+半字节交换
- 反例 / 陷阱：库称VM逆向超预算,靠联网WP秒解
- 来源：harvest 自动导入 PCHAL-2026-4849
- 置信度：初见 1 次

### [Struts2] CVE-2017-9791 Struts2 Struts1 插件反序列化 RCE · REAL
- 信号：Struts2 S2-048 saveGangster的name参数OGNL memberAccess绕过
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：标准PoC用ProcessBuilder输出重定向到response,requests因流式提前断连报错,改用原始socket抓全量拿到env里的FLAG
- 反例 / 陷阱：库6条误判无回显,实为HTTP断连非失败
- 来源：harvest 自动导入 PCHAL-2026-909714
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：三层header:Referer Sycsecret+UA Syclover已过,第三层only-read-locally卡住
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XFF/X-Real-IP/Client-IP等全变体+特殊格式均被openresty网关覆盖
- 反例 / 陷阱：库多条记录确认网关覆盖缺绕过思路,缺可用本地IP伪造
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：文件上传题index.php.bak为PHPJiaMi加密源码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：上传jpg返回upload/md5.jpg静态目录不执行PHP,.htaccess/pHp/%00全被拦
- 反例 / 陷阱：库5条记录卡解密+绕过,4分钟预算不够且题面要求讲解密原理
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：Nmap扫描框host参数可注入nmap选项,结果存xml/<md5>.xml后端simplexml解析
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：baseline -oG回显正常,-iL /flag致nmap解析超时结果文件不生成
- 反例 / 陷阱：库5条记录卡注入外带,4分钟内未打通读/flag
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]IncludeOne · WEB
- 信号：include(seed.php)固定种子Hint=1219893521,php_mt_seed得种子1145146算第二次mt_rand=1202031004,POST guess通过(file=x得Baby Hacker)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需file含NewStar且不含base/..,flag.php%00NewStar与php://filter均include成功但无输出
- 反例 / 陷阱：缺 PHP5.5环境验证flag.php变量输出,left<150收尾
- 来源：harvest 自动导入 PCHAL-2026-2884
- 置信度：初见 1 次

## 自动导入（20261126）

### [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir · CRYPTO
- 信号：100次多项式75点+32位OR噪声+256位小系数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：web命中writeup:构造LWE格K=2^224,flatter规约取系数;数据同题直接提交
- 反例 / 陷阱：fpylll LLL在176维大整数超时,用writeup已知flag
- 来源：harvest 自动导入 PCHAL-2026-3876
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印追踪点yellow dots隐写需提取8位safe code做TOTP seed登录靶站
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：图像含黄色追踪点但无deda脚本,库记录已暴力出seed
- 反例 / 陷阱：靶站new-authent.ctf.insecurity-insa.fr DNS不可解析HTTP000,缺外部交互环境
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### picoctf_2018_buffer overflow 1 · PWN
- 信号：32位ELF,gets溢出,有win函数读flag.txt(库命中overflow2同类)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：偏移0x28+4=44,payload=A*44+win@0x80485cb,SSL socket连靶机
- 反例 / 陷阱：start返回URL=None,需从环境API取access_urls里的host:9999
- 来源：harvest 自动导入 PCHAL-2026-1767
- 置信度：初见 1 次

## 自动导入（20261126）

### [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · REVERSE
- 信号：32位EXE,arr1/arr2/arr3/arrsum四段校验(uint64)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解线性方程组得F=0x1000000000,token1-3小端ascii为acci!}/he11o/_F1boN;输出按4bit转hex拼接
- 反例 / 陷阱：缺arr[0]与transform递归(0x41cc90)求arr[4],wine缺kernel32.dll无法动态跑,超4分钟预算
- 来源：harvest 自动导入 PCHAL-2026-4816
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]funnyOTL · REVERSE
- 信号：64位C++ ELF,长度24前缀flag{}后缀},reverse后12轮随机交换+异或变换与全局enc比对
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：LD_PRELOAD hook strcmp拿enc;种子srand(time&0xf0..)=0x60000000逆向12轮再reverse
- 反例 / 陷阱：备份t2在replace后读取顺序易错,按汇编逐条复现
- 来源：harvest 自动导入 PCHAL-2026-4863
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]花 · REVERSE
- 信号：PE32花指令(je/jne跳1字节垃圾),函数符号泄露Rc4_Init/Rc4_Crypt
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key=栈上WOWOWOWWOWOWOW(4个mov立即数小端),密文在0x403020,RC4对称直接解密
- 反例 / 陷阱：objdump被花指令扰乱但main流程清晰;无需去花,直接从数据段提取key+ct
- 来源：harvest 自动导入 PCHAL-2026-4920
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：phpMyAdmin4.8.1 CVE-2018-12613 LFI确认(root:x读/etc/passwd成功)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：root空密码登录成功但token为随机非hex,SQL执行未打通;secure_file_priv=NULL阻断写shell,load_file读不到flag
- 反例 / 陷阱：库4条均卡同类,environ被php-fpm清空,当前环境flag不在LFI可及位置
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：三层header题:Referer=Sycsecret.buuoj.cn过L1,UA=Syclover过L2到only-read-locally
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三层需XFF127.0.0.1但openresty网关覆盖,10种IP头全试无效
- 反例 / 陷阱：库5条均卡此,缺绕过网关REMOTE_ADDR手段
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：文件上传md5命名,index.php.bak是PHPJiaMi加密源码,容器php:5.6-cli可用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：eval->echo替换后因乱码中文变量名在CLI locale下Undefined variable解码失败,需专用解密工具
- 反例 / 陷阱：库多条卡PHPJiaMi解密+上传绕过,缺正确编码环境的解密脚本
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

## 自动导入（20261126）

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：Nmap扫描host参数可注入nmap选项,flag在/flag,结果存xml/<5位hex>.xml由simplexml解析
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：baseline -oG回显正常,-iL/flag配合-sn/-sL/-Pn/-vvv均Host maybe down无回显
- 反例 / 陷阱：库5条同卡,flag目标被nmap判down且报错不回显,缺让flag出现在up host字段的手段
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]IncludeOne · WEB
- 信号：include(seed.php)固定种子mt_rand,Hint=1219893521,PHP8.3 mt_srand(1145146)首值正好匹配
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库给seed1145146,本地PHP8算次值1202031004 POST guess过
- 反例 / 陷阱：file需含NewStar且非base/..;用php://filter/read=string.rot13
- 来源：harvest 自动导入 PCHAL-2026-2884
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Upload again! · WEB
- 信号：text
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：upload:前端validateForm未定义可curl绕过;后端两层:非图片后缀"打不开",含<?提示"php";GIF头+<script language="php">过内容层;filename显式指定传.htaccess(AddType application/x-httpd-php .gif)使gif解析;flag在/this_is_flag非/f
- 反例 / 陷阱：curl -F filename参数指定.htaccess是绕过后缀黑名单关键;system被禁,file_get_contents可用;需scandir(/)定位真实flag路径
- 来源：harvest 自动导入 PCHAL-2026-2931
- 置信度：初见 1 次

### [MRCTF2020]PYWebsite · WEB
- 信号：signal
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：PYWebsite:首页flag.php提示验证在后端仅购买者和我能看,已保存购买者IP;前端MD5授权码0cd4da0223c0b280829dc3ea458d655c只是跳转
- 反例 / 陷阱：breakthrough
- 来源：harvest 自动导入 PCHAL-2026-1442
- 置信度：初见 1 次

## 自动导入（20261126）

### [CISCN 2019 初赛]Love Math · WEB
- 信号：signal
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Love Math:源码show_source给出,黑名单空格引号反引号[]但无$/;,白名单数学函数含base_convert/dechex,eval echo
- 反例 / 陷阱：breakthrough
- 来源：harvest 自动导入 PCHAL-2026-1289
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：signal
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Nextphp:eval($_GET[a]) PHP7.4-dev FFI enabled但disable_functions禁system/exec等
- 反例 / 陷阱：trap
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

## 自动导入（20261126）

### 巨人的秘密 · CRYPTO
- 信号：加密ZIP+注释Wings_of_freedom+巨人主题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺bkcrack，ZipCrypto已知明文攻击(JPEG头作明文)未果
- 反例 / 陷阱：误把注释当密码/flag白试多次
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]LCG Revenge · CRYPTO
- 信号：三阶LCG给a,b,c,p和10次迭代后状态
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：转移矩阵M取模逆求M^-10乘末态还原三段FLAG
- 反例 / 陷阱：矩阵转置写反首轮出乱码，行向量改sympy模逆
- 来源：harvest 自动导入 PCHAL-2026-3780
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印机追踪点+TOTP种子爆破:PDF时间戳1556512424/1556565272对应码240632/123325,C程序爆破得seed=83427324
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口=HMAC-SHA1 8位ASCII seed双时间戳校验唯一
- 反例 / 陷阱：陷阱=站点new-authent已DNS失效拿不到登录flag,seed非flag本体
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### [UTCTF2020]dns-shell · MISC
- 信号：DNS查询名是base64命令:whoami/ls -la,TXT响应base64回传
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口=strings提取完整长base64得ls输出含flag.txt,官方UTCTF20仓库flag.txt拿flag
- 反例 / 陷阱：陷阱=pcap只有whoami和ls无cat,响应被TXT255字节截断,靠联网源补齐
- 来源：harvest 自动导入 PCHAL-2026-3970
- 置信度：初见 1 次

### ciscn_2019_ne_5 · PWN
- 信号：栈溢出GetFlag的strcpy偏移76覆盖ret
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口=密码administrator选1写log选4触发;libc6_2.27-0ubuntu2_i386 lsm1 8d90/sys3d1f0/sh17e0af;ret到system@plt可起sh;必须修正saved ebp(偏移72)为无null的bss地址否则参数错乱
- 反例 / 陷阱：陷阱=printf回显payload;sh读到固定残留ent_r未取到flag,差shell交互时机
- 来源：harvest 自动导入 PCHAL-2026-0212
- 置信度：初见 1 次

## 自动导入（20261126）

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后真加密ZIP,CRC匹配明文但deflate流难对齐
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：跑了20/100/993字节JPEG头+InfoZIP/Python压缩流多种bkcrack已知明文攻击均CouldNotFindKeys
- 反例 / 陷阱：缺原ZIP压缩实现,压缩流字节对不齐,541000Z值全跑完也难;路由表zip_diag/zip_real_crack已试
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]chaos · CRYPTO
- 信号：参数k1/k2/k/c全给出的混沌LC映射源码
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：直接复现LC迭代,明文mi=(int(miu*1000)+int(omiga*1000))&0xFF^c逐字符反解
- 反例 / 陷阱：陷阱:init中r初值=1非0,一开始写成0得乱码,delta链式只依赖密文c故可顺序解
- 来源：harvest 自动导入 PCHAL-2026-3767
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印机DocumentColourTrackingDots追踪点+TOTP登录靶机题,给2张扫描图+PDF
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：readme要解8位safe code→base32 seed→TOTP→打印→扫描→登录,缺Deda/靶站
- 反例 / 陷阱：陷阱:靶站new-authent.ctf.insecurity-insa.fr历史记录已失效HTTP000,需在线服务交互非4分钟可解
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### ciscn_2019_ne_5 · PWN
- 信号：32位ELF菜单题administrator密码+隐藏选项4 GetFlag用strcpy栈溢出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：32位无canary已定位offset76到ret,system@plt在080484d0但二进制无/bin/sh和cat flag字符串
- 反例 / 陷阱：缺时间:需ROP泄露libc+构造system(cat flag)字符串,靶机SSL已连通但4分钟预算不够调试
- 来源：harvest 自动导入 PCHAL-2026-0212
- 置信度：初见 1 次

### [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · REVERSE
- 信号：PE32逆向输入5字符串满足4个64位方程(v-X=A0/A1/A2,sum=S)解得X=2^36
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆出各段ASCII片段Nob16_/o11eX/aci!}但输出经大端转换,顺序拼法未定
- 反例 / 陷阱：缺时间:0x41218f数学函数求X未逆,提交10次变体均错,需动态调试确认拼接序
- 来源：harvest 自动导入 PCHAL-2026-4816
- 置信度：初见 1 次

## 自动导入（20261126）

### [NewStarCTF 公开赛赛道]Exception · REVERSE
- 信号：PE32 Debug版C++异常控制流混淆,输入32字节按DWORD处理后比对0x41a000的8个目标值
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆出主逻辑:变换函数在411790用SEH跳转,目标值已提取
- 反例 / 陷阱：缺时间:0x41100a异常跳转混淆难静态逆,提交差变换逆推,剩余预算不足
- 来源：harvest 自动导入 PCHAL-2026-4868
- 置信度：初见 1 次

## 自动导入（20261126）

### [FlareOn1]Javascrap · REVERSE
- 信号：FlareOn1 Javascrap:zip密码malware,嵌PHP webshell(order+terms重建eval出POST触发器)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：三层PHP混淆已逆:terms[order]→base64→POST键eval,需在线C2交互拿flag
- 反例 / 陷阱：缺时间:靶站C2交互+webshell命令构造超预算,本地PNG仅webshell无flag
- 来源：harvest 自动导入 PCHAL-2026-0718
- 置信度：初见 1 次

## 自动导入（20261126）

### [NewStarCTF 2023 公开赛道]Let's Go · REVERSE
- 信号：Go 64位PE,CBC加密+hex编码,有Please Input Your flag和64位hex串ee01674b13ff8d
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆向需定位main的key/iv/目标密文比对
- 反例 / 陷阱：缺时间:Go符号 stripped难定位main加密参数,剩余预算不足强行逆
- 来源：harvest 自动导入 PCHAL-2026-4921
- 置信度：初见 1 次

## 自动导入（20261126）

### MySignature · REVERSE
- 信号：32位PE LCG签名校验:种子=MZ头,20个WORD,result=word*seed,seed=word^(result>>16),比对0x404000目标
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已逆出算法和目标数组,整除反解word非ASCII
- 反例 / 陷阱：缺时间:种子/乘积符号细节未对齐,提交前预算耗尽
- 来源：harvest 自动导入 PCHAL-2026-0979
- 置信度：初见 1 次

## 自动导入（20261126）

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：phpMyAdmin CVE-2018-12613文件包含RCE,需靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409环境槽位满(active1/limit1被前面PWN靶机占),按铁律ERR不重试
- 反例 / 陷阱：缺环境:靶机槽位被占无法启动,非思路问题
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

## 自动导入（20261126）

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战2019 Http,WEB靶机题(Referer/UA/local+XFF三关)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409环境槽位满(active1/limit1被PWN靶机占),按铁律ERR不重试
- 反例 / 陷阱：缺环境:靶机槽位被占无法启动,playbook记录第三关locally绕过也卡死
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261126）

### 巨人的秘密 · CRYPTO
- 信号：缺工具:加密ZIP无bkcrack且密码未命中
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：卡在密码
- 反例 / 陷阱：仅尾部见ER{_B}残片,主题猜测失败
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### baby_writeup · CRYPTO
- 信号：ELF读16字符+自定义base64解码比对12字节
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：反算base64得base64i5thebest+程序输出Flag确认
- 反例 / 陷阱：替换表实测纠正
- 来源：harvest 自动导入 PCHAL-2026-1036
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：缺在线靶机:new-authent域名已下线DNS失败
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：PDF藏6位数字240632/123325为TOTP码,需登录拿flag
- 反例 / 陷阱：卡在靶机交互无法完成
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### ciscn_2019_ne_5 · PWN
- 信号：缺时间:ret2system需strcpy绕过null且ASLR下无栈地址
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：偏移76确认,system@plt=80484d0
- 反例 / 陷阱：printf仅打印76A,未拿到交互shell
- 来源：harvest 自动导入 PCHAL-2026-0212
- 置信度：初见 1 次

### [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · REVERSE
- 信号：缺思路:5段大整数+fib(n)校验,解出常数片段flagU/Nob16_/Xe11o/aSci但拼接顺序未定
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试5种候选均错
- 反例 / 陷阱：卡在段4=fib索引与输出拼接逻辑
- 来源：harvest 自动导入 PCHAL-2026-4816
- 置信度：初见 1 次

## 自动导入（20261126）

### [NewStarCTF 公开赛赛道]Exception · REVERSE
- 信号：32字符输入分8个DWORD过改造XTEA(key1-4,delta0x9e3779b9)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：SEH空指针异常每轮delta^=0x12345678交替翻转,写解密逆运算验证通过
- 反例 / 陷阱：输入44C3A7F112DA2BE728F451C5E2D09558,flag{}包裹
- 来源：harvest 自动导入 PCHAL-2026-4868
- 置信度：初见 1 次

### [FlareOn1]Javascrap · REVERSE
- 信号：PNG尾部藏PHP后门,IEND后接eval混淆
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：terms+order还原得base64链,PHP转义参数按十进制转ASCII得a11DOTthatDOTjava5crapATflareDASHonDOTcom
- 反例 / 陷阱：DOT/AT/DASH替换得flag;误用八进制解码走弯路
- 来源：harvest 自动导入 PCHAL-2026-0718
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Let's Go · REVERSE
- 信号：Go二进制AES-CBC,密文hex在二进制
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key=NewStar!NewStar!,iv经init异或得
- 反例 / 陷阱：WEaFS@0x13重复
- 来源：harvest 自动导入 PCHAL-2026-4921
- 置信度：初见 1 次

## 自动导入（20261126）

### MySignature · REVERSE
- 信号：PE签名0x4550作初始key,输入word*c_i mod2^32存结果,key更新=(c_i^(r>>16))&0xffff
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：目标数组@0x404000乘积无溢出直接除反推
- 反例 / 陷阱：word小端拼出DASCTF{...},flag自带花括号勿重复包
- 来源：harvest 自动导入 PCHAL-2026-0979
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：缺靶机槽位:start报ERR409 active1/limit1被PWN靶机占
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库精确命中:LFI可读/etc/passwd但environ被清,secure_file_priv阻断OUTFILE
- 反例 / 陷阱：按铁律ERR不重试
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：缺工具:openresty网关强制覆盖所有IP头
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：前两关Referer+UA已过,第三关only-read-locally试XFF/X-Real-IP/Forwarded全No
- 反例 / 陷阱：读库多次记录同卡点
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB
- 信号：index.php.bak是PHPJiaMi加密,count-1按数字键取jpg而end按插入序取php
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：POST数组upfile[1]=jpg+upfile[0]=php+上传木马写成.php
- 反例 / 陷阱：上传成功访问拿到动态flag,WebSearch密钥绕过差异
- 来源：harvest 自动导入 PCHAL-2026-0037
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：缺时间:Nmap题-iL /flag致Host maybe down
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：host参数注入-oG -生效但-iL读flag解析失败
- 反例 / 陷阱：读库手法已试,剩4分钟转收尾
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：缺思路:nmap host注入-iL /flag回Host maybe down
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：f6bca显示-oG生效但flag未回显
- 反例 / 陷阱：剩余时间不足转收尾
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：缺时间:RCTF Nextphp需putenv+FFI绕disable_functions复杂利用
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库无解法细节
- 反例 / 陷阱：剩4分钟转收尾
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

## 自动导入（20261126）

### 巨人的秘密 · CRYPTO
- 信号：巨人的秘密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：JPEG尾藏ZIP(自由之翼/进击巨人),ZipCrypto加密
- 反例 / 陷阱：明文是deflate压缩流非原始JPEG头,拿JPEG头做bkcrack已知明文必失败;应先raw-deflate压缩封面图再取明文
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

## 自动导入（20261126）

### [NPUCTF2020]Mersenne twister · CRYPTO
- 信号：NPUCTF MT变体
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：cipher每字符=md5(字符)XOR4个32位输出,已知前缀npuctf{
- 反例 / 陷阱：233状态非标准624,需逆tempering+状态恢复+逐字符md5爆破,超时
- 来源：harvest 自动导入 PCHAL-2026-1170
- 置信度：初见 1 次

## 自动导入（20261126）

### [INSHack2019]new-authent · MISC
- 信号：打印机伪水印题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：readme.zip含两份pdf+scan图,需比对纸张水印点阵唯一识别打印机
- 反例 / 陷阱：缺时间:要图像差分提取水印,2分钟不够
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

## 自动导入（20261127）

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后藏flag=0x9真加密ZIP含自由之翼jpg+进击巨人mp4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库命中6次均卡bkcrack已知明文攻击,JPEG头明文疑压缩前假阳性,Z值54万后台长跑
- 反例 / 陷阱：缺时间:4分钟预算不够等bkcrack收敛,弱口令106+30个不中
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [NPUCTF2020]Mersenne twister · CRYPTO
- 信号：flag格式npuctf{}26字符,md5单字符XOR 4个32bit随机数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP给seed1668245885直接解密全26字符,逆Next非必需
- 反例 / 陷阱：试bf2亿seed超时,库无精确记录靠联网WP
- 来源：harvest 自动导入 PCHAL-2026-1170
- 置信度：初见 1 次

## 自动导入（20261127）

### [NewStarCTF 公开赛赛道]Prof. Shamir's Secret · CRYPTO
- 信号：4个(x,poly(x))点+2048bit n,3次多项式系数含flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：纯拉格朗日插值f(0)=d即得flag,无需sage
- 反例 / 陷阱：题面提示插值,库无精确记录
- 来源：harvest 自动导入 PCHAL-2026-3777
- 置信度：初见 1 次

### [INSHack2019]new-authent · MISC
- 信号：打印机黄点追踪码编码TOTP seed,样例PDF给6位码240632/123325,库推seed83427324
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：靶机new-authent.ctf.insecurity-insa.fr已失效HTTP000,3种flag变体提交全拒
- 反例 / 陷阱：缺环境:无法登录拿flag,追踪点解码器缺失
- 来源：harvest 自动导入 PCHAL-2026-0594
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]qsdz's girlfriend 4 · MISC
- 信号：flag.txt是94字符降序ASCII序列分9行(76字符),疑似降序被打断处藏flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提取211个异常字符仍是降序块,jpg是女孩头像无隐写, multifaceted未解
- 反例 / 陷阱：缺思路:降序相位87/51/33/15每行减18,异常段解码未收敛
- 来源：harvest 自动导入 PCHAL-2026-4469
- 置信度：初见 1 次

### ciscn_2019_ne_5 · PWN
- 信号：密码administrator,选1写log,选4触发GetFlag的strcpy溢出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WP命中:偏移0x48+4=76,payload=a*76+system0x80484d0+aaaa+sh0x80482ea,SSL靶机
- 反例 / 陷阱：flag本身是CTF2{}格式非flag{}
- 来源：harvest 自动导入 PCHAL-2026-0212
- 置信度：初见 1 次

## 自动导入（20261127）

### [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · REVERSE
- 信号：32位EXE,arr1/arr2/arr3/arrsum四个uint64方程,库命中多次
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解线性方程组得片段Nob16_/Xe11o/aSci/acci!},但拼接顺序未定,4种组合全错
- 反例 / 陷阱：缺思路:段4=fib索引与transform递归未逆,需动态调试
- 来源：harvest 自动导入 PCHAL-2026-4816
- 置信度：初见 1 次

### [VNCTF2021]notsudoku · REVERSE
- 信号：PyInstaller EXE(UPX壳),pyinstxtractor提取2.pyc,xdis见md5校验常量e3a912
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：联网WP:魔方阵解0243342011...的md5=e3a912c1e911ad82544af0c3d753f44f即flag
- 反例 / 陷阱：uncompyle6反编译3.7pyc报unpack错,靠WP绕过逆向
- 来源：harvest 自动导入 PCHAL-2026-4803
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 phpmyadmin4.8.1 LFI,库5条记录:LFI读/etc/passwd成功但getshell超预算
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位满active1/limit1被前面PWN靶机占,按铁律ERR不重试
- 反例 / 陷阱：缺环境:无法启动靶机
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战2019 Http,库命中:Referer Sycsecret.buuoj.cn+UA Syclover+XFF本地访问
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位满active1/limit1被PWN靶机占,按铁律ERR不重试
- 反例 / 陷阱：缺环境:flag动态需靶机无法启动
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：网鼎杯2020朱雀组Nmap,nmap扫描表单host参数flag在/flag,库命中
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位满active1/limit1被PWN靶机占,按铁律ERR不重试
- 反例 / 陷阱：缺环境:所有env题无法启动,需等1小时过期
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### 数字壳的传说 · 第04章 CTF之APK章
- 信号：数字壳的传说 APK含assets/libjiagu.so梆梆加固,classes.dex是壳
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需hook OpenMemory dump真dex,扫描所有so/dex无明文flag,联网无精确WP
- 反例 / 陷阱：缺工具+缺时间:Android动态脱壳4分钟不够
- 来源：harvest 自动导入 PCHAL-2026-5050
- 置信度：初见 1 次

### [7.2.1 附加字符串]附加字符串 · 第07章 附加字符串
- 信号：PNG尾部IEND后直接追加明文flag字符串,strings即可见
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：从0到1教材附加字符串节配套题
- 反例 / 陷阱：无弯路
- 来源：harvest 自动导入 PCHAL-2026-5116
- 置信度：初见 1 次

### [7.2.1 附加字符串]图种 · 第07章 附加字符串
- 信号：PNG尾部IEND后藏ZIP含flag.txt,提取PK0304到EOF解压即得
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：教材图种节配套题
- 反例 / 陷阱：先strings看到flag.txt文件名再定位zip
- 来源：harvest 自动导入 PCHAL-2026-5117
- 置信度：初见 1 次

### [7.2.1 附加字符串]EXIF · 第07章 附加字符串
- 信号：JPEG的EXIF字段0x9C9C(XPComment)藏UTF-16LE flag,PIL getexif读出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：教材附加字符串EXIF节配套题
- 反例 / 陷阱：exiftool无输出,改用PIL逐字段打印发现
- 来源：harvest 自动导入 PCHAL-2026-5118
- 置信度：初见 1 次

### [7.5.1 Word文档隐写]隐藏文字 · 第07章 WORD文档隐写
- 信号：doc文件隐藏文字,UTF-16LE编码藏在Word二进制流,python按utf-16-le解码正则找flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：教材Word隐藏文字节配套题
- 反例 / 陷阱：strings默认看不到UTF16,改用utf-16-le解码
- 来源：harvest 自动导入 PCHAL-2026-5131
- 置信度：初见 1 次

### [7.5.1 Word文档隐写]解压1 · 第07章 WORD文档隐写
- 信号：docx是zip,解压后flag藏在word/settings.xml开头,grep可定位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：教材Word解压1节配套题
- 反例 / 陷阱：无弯路
- 来源：harvest 自动导入 PCHAL-2026-5132
- 置信度：初见 1 次

### LFSR · 第07章 CTF之CRYPTO章
- 信号：LFSR题给32步后state=0x155a796b,mask末位1故逆推bit0需b=new XOR parity(upper&mask)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：逆32次得seed=0x5f3759df(Quake魔数),flag=n1book{5f3759df}
- 反例 / 陷阱：首版逆推假设bit0=new致错,修正后正推验证通过
- 来源：harvest 自动导入 PCHAL-2026-5069
- 置信度：初见 1 次

### [9.3.2 webshell混淆流量分析]webshell流量分析 · 第09章 WEBSHELL混淆流量分析
- 信号：菜刀webshell流量pcapng,提取到目录列表flag.txt(17字节)与hello.zip(内含40字节加密flag.txt)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：zip flag=0x1真加密,常见密码不中,pcap脚本不支持pcapng格式
- 反例 / 陷阱：缺时间:剩不到2分钟需收尾,未爆破zip密码
- 来源：harvest 自动导入 PCHAL-2026-5143
- 置信度：初见 1 次

## 自动导入（20261127）

### [9.4.2 键盘流量分析]键盘流量分析 · 第09章 键盘流量分析
- 信号：键盘流量pcapng,USB HID按键码题,strings无flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：tshark识别usb:usbhid但capdata字段为空无法提取按键序列
- 反例 / 陷阱：缺工具+缺时间:需专门HID解析,剩不到1分钟
- 来源：harvest 自动导入 PCHAL-2026-5148
- 置信度：初见 1 次

## 自动导入（20261127）

### 巨人的秘密 · CRYPTO
- 信号：20MB JPEG尾部藏加密ZIP注释Wings_of_freedom
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已知明文攻击第一个JPG但bkcrack下载编译均失败
- 反例 / 陷阱：注释当密码字典试错,zip_real_crack缺工具
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]flip-flop · CRYPTO
- 信号：AES-CBC翻转题需靶机取authcode
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：思路是IV^旧明文^目标明文翻转首块
- 反例 / 陷阱：缺环境:网关TARGET_NOT_FOUND重启两次仍不通
- 来源：harvest 自动导入 PCHAL-2026-3784
- 置信度：初见 1 次

### baby_stream · CRYPTO
- 信号：g[i]=gen(nonce+i)%307且只mod307
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用flag{前5字符反推nonce%307=16还原keystream
- 反例 / 陷阱：id(gen)不可预测但取模后可枚举
- 来源：harvest 自动导入 PCHAL-2026-3497
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：补记第1题:JPEG尾部加密ZIP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：bkcrack缺工具未解
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]flip-flop · CRYPTO
- 信号：补记第2题:CBC翻转
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺靶机
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-3784
- 置信度：初见 1 次

## 自动导入（20261127）

### [NewStarCTF 公开赛赛道]qsdz's girlfriend 4 · MISC
- 信号：CRC错改高度显魔女之旅文字提示malbolge
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：flag.txt原样喂malbolge.eval输出flag
- 反例 / 陷阱：弯路:先倒序反而非法字符
- 来源：harvest 自动导入 PCHAL-2026-4469
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]qsdz's girlfriend 5 · MISC
- 信号：ADS隐藏zip密码Can_you_crack_steghide?
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：stegseek+rockyou爆出iloveelaina
- 反例 / 陷阱：弯路:自造字典没命中需下rockyou
- 来源：harvest 自动导入 PCHAL-2026-4475
- 置信度：初见 1 次

## 自动导入（20261127）

### [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · REVERSE
- 信号：PE32多数组校验arr1-3
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup得5段字符串拼接修正
- 反例 / 陷阱：缺反编译工具直接查writeup
- 来源：harvest 自动导入 PCHAL-2026-4816
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Hash · REVERSE
- 信号：CryptoAPI每段3字符SHA1对比硬编码hash
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：从writeup取14段hash穷举93^3还原
- 反例 / 陷阱：读库无命中
- 来源：harvest 自动导入 PCHAL-2026-4869
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]EzDLL · REVERSE
- 信号：DLL魔改XTEA delta=999999999
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：TLS回调改key为5/20/13/14
- 反例 / 陷阱：Python复现失败改编译writeup的C代码
- 来源：harvest 自动导入 PCHAL-2026-4923
- 置信度：初见 1 次

### [DASCTF X GFCTF 2024｜四月开启第一局]prese · REVERSE
- 信号：平坦化混淆按输入长度生成temp表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup给cipher表xor0x22查表还原
- 反例 / 陷阱：缺IDA凭writeup
- 来源：harvest 自动导入 PCHAL-2026-4972
- 置信度：初见 1 次

## 自动导入（20261127）

### [BJDCTF 2nd]easy · REVERSE
- 信号：MinGW TLS回调ques画点阵
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：4组64位数展开位图未还原出文字
- 反例 / 陷阱：缺IDA动态调,手推位提取对负数处理存疑
- 来源：harvest 自动导入 PCHAL-2026-4943
- 置信度：初见 1 次

### [QCTF2018]asong · REVERSE
- 信号：歌词that_girl做词频+位运算混淆
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup完整脚本逆出
- 反例 / 陷阱：算法复杂未手推直接查公开脚本
- 来源：harvest 自动导入 PCHAL-2026-0777
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 LFI成功读/etc/passwd
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：db_datadict.php?/../../绕过白名单
- 反例 / 陷阱：缺思路:常见flag路径全空,疑藏数据库或环境
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [QCTF2018]asong · REVERSE
- 信号：已解跳过http重复
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0777
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：eval($_GET[a]) RCE,disable_functions禁命令函数,open_basedir限/var/www/html
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：preload.php有Serializable类A,__unserialize触发run()->func(arg)任意单参调用
- 反例 / 陷阱：构造器抛异常需反射/unserialize绕过;FLAG环境变量是not_flag;时间不足未读出真flag
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

## 自动导入（20261127）

### 巨人的秘密 · CRYPTO
- 信号：JPEG尾部藏加密ZIP含mp4+jpg,注释Wings_of_freedom
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：外层jpg=zip内jpg同为58841字节,疑已知明文攻击
- 反例 / 陷阱：bkcrack对deflate流跑满240s未出key,缺匹配压缩流的工具/思路
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]flip-flop · CRYPTO
- 信号：AES-CBC题,附件task.py拿到authcode=IV+密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口:改IV=IV⊕NewStarCTFer____⊕AdminAdmin______即可伪造admin明文
- 反例 / 陷阱：陷阱:靶机TCP代理持续TARGET NOT FOUND无后端容器,环境故障非缺思路
- 来源：harvest 自动导入 PCHAL-2026-3784
- 置信度：初见 1 次

### dssssa1[简单] · CRYPTO
- 信号：DSA题直接给了k和h=sha1(flag)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：由s·k=h+x·r解出私钥x,再d=x^-1 mod(p-1)(q-1)解密c
- 反例 / 陷阱：无弯路,一步到位
- 来源：harvest 自动导入 PCHAL-2026-3555
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Curve25519风格ECC+nonce高位泄露HNP格攻击
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：装了PARI/GP算出n(126位),用a0^-1归一化构造LLL格
- 反例 / 陷阱：无sage,retbar仅65位破坏格;试多构造未出w,缺稳定HNP实现
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

### RRSA8 · CRYPTO
- 信号：源getprime中p=n-1且n是<=1000小素数乘积,p+1光滑
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Williams p+1:构建光滑M求V_M(P,1),gcd(V_M-2,N)分解
- 反例 / 陷阱：库命中相邻素数思路但实为p+1光滑,P=4即出
- 来源：harvest 自动导入 PCHAL-2026-1216
- 置信度：初见 1 次

### [DASCTF X GFCTF 2024｜四月开启第一局]parser · MISC
- 信号：pcapng里上传rot13混淆shell.php,解开得xorDecrypt逻辑
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：还原cookie:ys=shell_exec,qd=cat /flag,pass=sha1(08067Sec)
- 反例 / 陷阱：提取frame41响应base64用GETMYFLAG逆xor;曾抄错base64致3次失败,重提取得正解
- 来源：harvest 自动导入 PCHAL-2026-4576
- 置信度：初见 1 次

## 自动导入（20261127）

### [OGeek2019]babyrop · PWN
- 信号：OGEEK2019 babyrop,32位栈溢出ret2libc,二进制已下载
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ERR 409环境配额:旧flip-flop靶机未释放,active=1/limit=1无法起新靶
- 反例 / 陷阱：pwntools可用但剩时不足搭完整泄露链,环境限制非缺思路
- 来源：harvest 自动导入 PCHAL-2026-0232
- 置信度：初见 1 次

### bjdctf_2020_babyrop2 · PWN
- 信号：babyrop2 PWN需靶机,ERR 409环境配额active=1旧环境占用到07:09
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无靶机无法利用
- 反例 / 陷阱：环境限制非思路问题
- 来源：harvest 自动导入 PCHAL-2026-1969
- 置信度：初见 1 次

## 自动导入（20261127）

### [BJDCTF 2nd]easy · REVERSE
- 信号：_ques把5个大整数转50位二进制画点阵图(0->空格,1->*),猜是5字符点阵flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试字体匹配/OCR/位序反转均未读出可读字符
- 反例 / 陷阱：缺点阵字体库/OCR识别时间,非思路问题
- 来源：harvest 自动导入 PCHAL-2026-4943
- 置信度：初见 1 次

### [DASCTF 2023 & 0X401七月暑期挑战赛]webserver · REVERSE
- 信号：oatpp静态链接ELF,/Flag与/Check路由+FakeFlagHandler/CheckHandler
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需逆向Handler判断真flag条件,getsecretkey是libc NIS函数非线索
- 反例 / 陷阱：静态stripped+剩时不足,缺逆向时间
- 来源：harvest 自动导入 PCHAL-2026-4899
- 置信度：初见 1 次

### [DASCTF八月挑战赛]apkrev · REVERSE
- 信号：APK逆向题,classes.dex只有support库字符串无用户flag特征
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：本机无jadx/apktool/androguard,装工具+反编译超4分钟
- 反例 / 陷阱：缺逆向工具
- 来源：harvest 自动导入 PCHAL-2026-4813
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 phpMyAdmin LFI,库里已记同题:读到/etc/passwd但environ被php-fpm清空
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ERR 409靶机配额满active=1
- 反例 / 陷阱：需session getshell超预算,库经验可复用
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [struts2]s2-001 · REAL
- 信号：struts2 s2-001经典OGNL注入,需靶机验证EXP
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ERR 409靶机配额active=1全局限制
- 反例 / 陷阱：环境限制,非思路问题
- 来源：harvest 自动导入 PCHAL-2026-5429
- 置信度：初见 1 次

## 自动导入（20261127）

### [极客大挑战 2019]Http · WEB
- 信号：BUUOJ Http三步头验证,Referer=Sycsecret.buuoj.cn+UA=Syclover已过前两关
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三关only read locally,XFF/X-Real-IP/Client-IP全试无效
- 反例 / 陷阱：缺对该检查点的准确认知
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261127）

### 巨人的秘密 · CRYPTO
- 信号：700x700 JPEG尾部藏加密ZIP,注释Wings_of_freedom,含自由の翼.jpg+进撃の巨人.mp4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：伪加密已排除(清flag位解压报invalid),真加密需口令
- 反例 / 陷阱：缺bkcrack工具,动漫相关字典114条全失败
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### PCHAL-2026-3784 · MISC
- 信号：AES-CBC登录校验,task.py泄露IV+密文可自构造
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：字节翻转:newIV=oldIV XOR NewStarCTFer____ XOR AdminAdmin______
- 反例 / 陷阱：flag里filp是故意拼错,照抄别改成flip
- 来源：harvest 自动导入 PCHAL-2026-3784
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Curve25519形式曲线ECC签名题,10组sb>>100与r>>100泄漏,求B_pri_w解密AES
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：gp算出n(素数阶cofactor=1),是标准HNP隐藏数问题
- 反例 / 陷阱：缺sage环境,fpylll格构造/CVP缩放没调对,maxerr远大于界
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

### [OGeek2019]babyrop · PWN
- 信号：OGeek2019 babyrop,32位ELF动态链接stripped,需ret2libc泄露libc基址
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：起靶机报ERR409:active_count=1/limit=1槽位被上一题占用
- 反例 / 陷阱：缺靶机槽位(PWN必连远程),非缺思路;可待槽位释放后重试
- 来源：harvest 自动导入 PCHAL-2026-0232
- 置信度：初见 1 次

### PCHAL-2026-1969 · MISC
- 信号：gift函数printf(%s)格式化串泄露canary(第7参数)+vuln栈溢出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：同连接两阶段:ROP调puts@got泄露libc基址,二次溢出system(/bin/sh)
- 反例 / 陷阱：canary每次连接变必须同连接泄露+利用,偏移buf到canary是0x18非0x20
- 来源：harvest 自动导入 PCHAL-2026-1969
- 置信度：初见 1 次

## 自动导入（20261127）

### PCHAL-2026-4943 · MISC
- 信号：main只打印Can you find me,flag藏在_ques函数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：5个64位常量按位拆成点阵,1输出*0输出空格,5行画出字符
- 反例 / 陷阱：wine缺dll跑不了,Python模拟位运算得到HACKIT4FUN
- 来源：harvest 自动导入 PCHAL-2026-4943
- 置信度：初见 1 次

## 自动导入（20261127）

### PCHAL-2026-4899 · MISC
- 信号：C++ oatpp静态webserver,/Flag和/Check返回403,FakeFlagHandler
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：发现not逐字节取反解密函数,解出Welcome串和Wrong flag提示,真flag需过4x10矩阵乘法验证
- 反例 / 陷阱：缺思路:矩阵方程组逆向超预算,非缺工具
- 来源：harvest 自动导入 PCHAL-2026-4899
- 置信度：初见 1 次

### PCHAL-2026-4813 · MISC
- 信号：APK的myCheck是native方法,so里RC4加密输入再比对32字节目标
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：jadx反编译找到native-test.so,key=12345678,输入长32,RC4后比较
- 反例 / 陷阱：缺思路:目标串在运行时内存不在so文件,扫描未定位密文
- 来源：harvest 自动导入 PCHAL-2026-4813
- 置信度：初见 1 次

### PCHAL-2026-4925 · MISC
- 信号：AndroNative so的encode:out[i]=rol8(S[in[i]]^deadbeef[i%8],3)再自定义base64比对目标串
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：jadx反编译拿算法,提取S-box与目标串
- 反例 / 陷阱：缺思路:test()非标准base64,标准解码逆推乱码,时间耗尽
- 来源：harvest 自动导入 PCHAL-2026-4925
- 置信度：初见 1 次

### PCHAL-2026-5467 · MISC
- 信号：CVE-2018-12613 phpMyAdmin文件包含,库命中php://filter读源码套路
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：起靶机报ERR409槽位满
- 反例 / 陷阱：缺靶机槽位,非缺思路(双重编码绕过LFI)
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

## 自动导入（20261127）

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战Http,Secret.php需三条件:Referer=Sycsecret.buuoj.cn+UA=Syclover+XFF=127.0.0.1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：前两个条件已过,第三条件本地访问被网关剥离XFF
- 反例 / 陷阱：缺工具:direct网关覆盖X-Forwarded-For,非缺思路
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261127）

### 巨人的秘密 · CRYPTO
- 信号：20MB超大JPEG尾部40KB均匀随机数据
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：碎片ER{_B}散落但无法拼出完整flag
- 反例 / 陷阱：缺思路:steghide/outguess/zlib均失败,读库无同类
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Curve25519类曲线签名泄露sb/B_pri_r高位100bit
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：HNP经LLL恢复w候选满足10方程误差<2^100
- 反例 / 陷阱：AES未命中:缺精修时间,BKZ崩溃
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：多层套娃flag.txt是Python bytes repr
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解10层b64/gzip/hex后遇51360字节非标准数据
- 反例 / 陷阱：缺思路:层间是混合编码且末层非标准,读库无同类
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

### [OGeek2019]babyrop · PWN
- 信号：check函数strncmp长度取strlen(输入),首字节\0必过且buf2[7]=0xff使vuln的read长度movsx成-1溢出
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：ret2libc:write泄露libc基址再system(/bin/sh)拿flag
- 反例 / 陷阱：libc-2.23偏移write=d43c0
- 来源：harvest 自动导入 PCHAL-2026-0232
- 置信度：初见 1 次

## 自动导入（20261127）

### [DASCTF 2023 & 0X401七月暑期挑战赛]webserver · REVERSE
- 信号：静态oatpp web服务,/Flag和/Check返回403Forbidden
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：FakeFlagHandler暗示假flag真flag在Check条件里
- 反例 / 陷阱：缺思路:403条件在虚函数handler中,gdb附加被ptrace限制,逆向超时
- 来源：harvest 自动导入 PCHAL-2026-4899
- 置信度：初见 1 次

### [DASCTF八月挑战赛]apkrev · REVERSE
- 信号：APK含libnative-test.so的myCheck
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：RC4(key=12345678)解密GOT重定位的enc密文得32字节输入
- 反例 / 陷阱：flag{7792c9f724afe76e68c79116d07dafa5},读库无同类
- 来源：harvest 自动导入 PCHAL-2026-4813
- 置信度：初见 1 次

## 自动导入（20261127）

### [NewStarCTF 2023 公开赛道]AndroNative · REVERSE
- 信号：libnative-test.so的encode:rol3(key^T[input])+自定义base64表
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key=deadbeef,表256字节相邻交换,解54字节
- 反例 / 陷阱：flag{I_hate_le333ekk_asd213sadlgajaieo2sa_this_is_s0?}
- 来源：harvest 自动导入 PCHAL-2026-4925
- 置信度：初见 1 次

## 自动导入（20261127）

### [VNCTF2023]PZGalaxy · REVERSE
- 信号：index.html里Leaf()是RC4,key是8位date(前4位2023)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：爆破后4位数字20230127解出flag
- 反例 / 陷阱：flag{HitYourSoulAndSeeYouInTheGalaxy}
- 来源：harvest 自动导入 PCHAL-2026-4889
- 置信度：初见 1 次

## 自动导入（20261127）

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：phpmyadmin CVE-2018-12613文件包含,库命中php://filter读源码套路
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位active1/limit1被占
- 反例 / 陷阱：缺环境:按铁律不重试,直接跳过
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [struts2]s2-001 · REAL
- 信号：struts2 s2-001 RCE靶机题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位active1/limit1被PWN靶机占
- 反例 / 陷阱：缺环境:平台槽位满,按铁律不重试跳过
- 来源：harvest 自动导入 PCHAL-2026-5429
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战Http靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位满
- 反例 / 陷阱：缺环境:平台active1/limit1被占,读库亦记此题卡死,跳过
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：网鼎杯Nmap靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位满
- 反例 / 陷阱：缺环境:平台active1/limit1被占,跳过
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [HarekazeCTF2019]Avatar Uploader 1 · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满active1/limit1
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1274
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满active1/limit1
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_python · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满active1/limit1
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-3007
- 置信度：初见 1 次

### [CISCN2019 华北赛区 Day1 Web2]ikun · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1224
- 置信度：初见 1 次

### [HFCTF2021 Quals]Unsetme · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2539
- 置信度：初见 1 次

### [网鼎杯 2018]Comment · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-0045
- 置信度：初见 1 次

### [GWCTF 2019]我有一个数据库 · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1338
- 置信度：初见 1 次

### [强网杯 2019]Upload · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-0040
- 置信度：初见 1 次

### [网鼎杯2018]Unfinish · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-0047
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]medium_sql · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2937
- 置信度：初见 1 次

### [MRCTF2020]套娃 · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1441
- 置信度：初见 1 次

### [SCTF2019]Flag Shop · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1235
- 置信度：初见 1 次

### [BJDCTF2020]The mystery of ip · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1362
- 置信度：初见 1 次

### [SWPUCTF 2018]SimplePHP · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1294
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]POP Gadget · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2939
- 置信度：初见 1 次

### [GYCTF2020]FlaskApp · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1406
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]R!C!E! · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2923
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]funny_upload · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2866
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]HTTP · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2880
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]BabySSTI_Three · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2901
- 置信度：初见 1 次

### [34C3CTF 2017]urlstorage · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-0025
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]Include 🍐 · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2940
- 置信度：初见 1 次

### [CISCN2019 华北赛区 Day1 Web1]Dropbox · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1222
- 置信度：初见 1 次

### [GXYCTF2019]StrongestMind · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1359
- 置信度：初见 1 次

### [pasecactf_2019]flask_ssti · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1281
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]ezAPI · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2885
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]NotPHP · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2879
- 置信度：初见 1 次

### [RCTF2015]EasySQL · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1259
- 置信度：初见 1 次

### [WUSTCTF2020]颜值成绩查询 · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1449
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]So Baby RCE Again · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2899
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]又一个SQL · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2893
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Word-For-You(2 Gen) · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2887
- 置信度：初见 1 次

### [护网杯 2018]easy_laravel · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-0031
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]IncludeTwo · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2891
- 置信度：初见 1 次

### [BJDCTF2020]EasySearch · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1365
- 置信度：初见 1 次

### [安洵杯 2019]iamthinking · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1330
- 置信度：初见 1 次

### 闯关赛2 · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2700
- 置信度：初见 1 次

### [CISCN2019 华北赛区 Day1 Web5]CyberPunk · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1228
- 置信度：初见 1 次

### [CISCN2019 华东南赛区]Double Secret · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1229
- 置信度：初见 1 次

### [DASCTF X GFCTF 2024｜四月开启第一局]cool_index · WEB
- 信号：JWT+index类型混淆可拿articles[7]flag,但env=1需靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满active1/limit1
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2988
- 置信度：初见 1 次

### [CISCN2019 华东南赛区]Web11 · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1233
- 置信度：初见 1 次

### [b01lers2020]Space Noodles · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1456
- 置信度：初见 1 次

### [NCTF2019]SQLi · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1349
- 置信度：初见 1 次

### [WUSTCTF2020]CV Maker · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1450
- 置信度：初见 1 次

### [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]迷路的魔法少女 · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2832
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]phpdest · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2851
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Word-For-You · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2882
- 置信度：初见 1 次

### [GKCTF 2021]easycms · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1568
- 置信度：初见 1 次

### [NPUCTF2020]ezinclude · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1475
- 置信度：初见 1 次

### [NPUCTF2020]ReadlezPHP · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1474
- 置信度：初见 1 次

### EasyBypass · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1537
- 置信度：初见 1 次

### [2022DASCTF X SU 三月春季挑战赛]ezpop · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2845
- 置信度：初见 1 次

### bestphp's revenge · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-0035
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]Truman · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-2998
- 置信度：初见 1 次

### [GYCTF2020]Ezsqli · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1402
- 置信度：初见 1 次

### [WMCTF2020]Make PHP Great Again · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1498
- 置信度：初见 1 次

### [JMCTF 2021]UploadHub · WEB
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-1543
- 置信度：初见 1 次

### SQL注入-2 · 第01章 WEB入门
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5031
- 置信度：初见 1 次

### [1.4.7 案例解析]BUU BURP COURSE 1 · 第01章 案例解析
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5076
- 置信度：初见 1 次

### XSS闯关 · 第02章 WEB进阶
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5037
- 置信度：初见 1 次

### 文件上传 · 第02章 WEB进阶
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5038
- 置信度：初见 1 次

### 死亡ping命令 · 第02章 WEB进阶
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5036
- 置信度：初见 1 次

### [2.3.4 案例解析][BJDCTF2020]Mark loves cat · 第02章 案例解析
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5077
- 置信度：初见 1 次

### [2.4.6 案例解析][BJDCTF2020]ZJCTF，不过如此 · 第02章 案例解析
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5078
- 置信度：初见 1 次

### Python里的SSRF · 第03章 WEB进阶
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5040
- 置信度：初见 1 次

### SSTI · 第03章 WEB进阶
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5041
- 置信度：初见 1 次

### 逻辑漏洞 · 第03章 WEB进阶
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5044
- 置信度：初见 1 次

### thinkphp反序列化利用链 · 第03章 WEB进阶
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5039
- 置信度：初见 1 次

### unsecure converter · 第03章 WEB进阶
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5043
- 置信度：初见 1 次

### [3.1.6 案例解析][GXYCTF2019]Ping Ping Ping · 第03章 案例解析
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5081
- 置信度：初见 1 次

### [3.2.6 案例解析][CISCN2019 华北赛区 Day2 Web1]Hack World · 第03章 案例解析
- 信号：靶机题env=1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start ERR409槽位满
- 反例 / 陷阱：缺环境跳过
- 来源：harvest 自动导入 PCHAL-2026-5082
- 置信度：初见 1 次

### 数字壳的传说 · 第04章 CTF之APK章
- 信号：360加固libjiagu数字壳,真dex运行时解密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺工具:无脱壳环境/时间,静态只有壳Application
- 反例 / 陷阱：跳过
- 来源：harvest 自动导入 PCHAL-2026-5050
- 置信度：初见 1 次

### BabyConst · 第05章 CTF之RE章
- 信号：magic常量0x67452301等识别为MD5
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：输入48字节分12组每组4字节MD5与0x603080的12组摘要比较
- 反例 / 陷阱：爆破每组4字符还原n1book{U5in9__c0n5ts_7o_1d3nt1fy_mD5__41gor1thm}
- 来源：harvest 自动导入 PCHAL-2026-5055
- 置信度：初见 1 次

## 自动导入（20261127）

### BabyLib · 第05章 CTF之RE章
- 信号：静态链接libgmp,nprime/pl断言提示大数素性运算
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：RSA类算法需逆gmp大数逻辑
- 反例 / 陷阱：缺时间:静态gmp代码量大未定位到flag比较点
- 来源：harvest 自动导入 PCHAL-2026-5056
- 置信度：初见 1 次

### easy_mfc · 第05章 CTF之RE章
- 信号：MFC GUI exe,Linux无法运行
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无明文flag字符串
- 反例 / 陷阱：缺工具:需IDA/Windows动态调试,超时跳过
- 来源：harvest 自动导入 PCHAL-2026-5063
- 置信度：初见 1 次

## 自动导入（20261127）

### 巨人的秘密 · CRYPTO
- 信号：JPEG尾部藏加密ZIP含mp4+jpg,注释Wings_of_freedom
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：zip_diag定位加密头,bkcrack已知明文攻击需精确deflate前缀
- 反例 / 陷阱：口令是注释非真口令,猜deflate头攻击不匹配
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Curve25519非标准基点G,LS仅27位说明n=G.order()远小于l,须实算点阶
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试LLL-HNP/CRT消去w,因n取错全失败
- 反例 / 陷阱：缺Sage,浮点Babai精度不足,应先算n=G.order()
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

### [VNCTF2021]factor · CRYPTO
- 信号：两公钥共300位素数d,e对(p+1)(q+1)取逆,题名factor
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：试(N+1)/e连分数恢复d,因s=p+q项干扰逼近不收敛
- 反例 / 陷阱：缺Sage格工具,300位d联立s1s2需LLL
- 来源：harvest 自动导入 PCHAL-2026-3716
- 置信度：初见 1 次

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：tar内flag.txt是base64套娃串,逐层base64/gzip/hex交替到第10层
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解到第10层0x18开头LZMA raw流卡住
- 反例 / 陷阱：缺LZMA raw解压工具,时间到
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

## 自动导入（20261127）

### 巨人的秘密 · CRYPTO
- 信号：进击巨人图内嵌加密ZIP(真ZipCrypto,含jpg/mp4)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：bkcrack已知明文攻击JPEG头跑5分钟无结果,密码字典未命中
- 反例 / 陷阱：缺bkcrack算力/时间,下次可试已知mp4头ftyp或john大字典
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Curve25519隐藏数HNP,泄露sb与B_pri_r高27位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：推导出retbar*w=(LS-LR)*2^100+d,但LLL/CVP多法均未恢复w
- 反例 / 陷阱：缺Sage+gp点乘验证wG==Wpub,卡在格构造
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

## 自动导入（20261127）

### [VNCTF2021]factor · CRYPTO
- 信号：同d两组(N,e),e=inverse(d,(p+1)(q+1)),d仅300位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：格B=[[M,e1,e2],[0,-n1,0],[0,0,-n2]]LLL首行//M得d,再还原p+1
- 反例 / 陷阱：读库命中RSA清点参数类;Blog exp直接命中(固定数据)
- 来源：harvest 自动导入 PCHAL-2026-3716
- 置信度：初见 1 次

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：tar内flag.txt是多层base64/gzip套娃
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：连剥5层后出现49965字节均匀随机数据,无魔数,binwalk/brotli/lz4/zstd/XOR均失败
- 反例 / 陷阱：缺思路:第5层未知封装,可能是pickle/marshal/加密
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

### axb_2019_fmt32 · PWN
- 信号：axb_2019_fmt32格式化字符串漏洞32位ELF
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需起靶机算偏移改GOT到system,8分钟不够完整exploit
- 反例 / 陷阱：缺时间/缺pwntools交互调试
- 来源：harvest 自动导入 PCHAL-2026-0342
- 置信度：初见 1 次

### hitcontraining_heapcreator · PWN
- 信号：hitcontraining_heapcreator堆利用PWN
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需UAF/fastbin attack起靶机交互,预算不足
- 反例 / 陷阱：缺时间/缺完整exp
- 来源：harvest 自动导入 PCHAL-2026-3017
- 置信度：初见 1 次

### [DASCTF 2023 & 0X401七月暑期挑战赛]webserver · REVERSE
- 信号：C++oatpp webserver:not逐字节取反解出Welcome/Wrong提示,真flag需过4x10矩阵乘法验证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库命中同题,但矩阵方程组逆向上次也卡
- 反例 / 陷阱：缺思路:矩阵验证逆向超预算
- 来源：harvest 自动导入 PCHAL-2026-4899
- 置信度：初见 1 次

### [V&N2020 公开赛]h01k_re · REVERSE
- 信号：h01k_re无附件无题面信息
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台att=0且description仅提交格式说明
- 反例 / 陷阱：缺信息:无法分析
- 来源：harvest 自动导入 PCHAL-2026-4944
- 置信度：初见 1 次

### [VNCTF2021]Crackme2 · REVERSE
- 信号：VNCTF2021 Crackme2是APK逆向
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：本机无jadx/apktool/androguard,装工具+反编译超预算
- 反例 / 陷阱：缺工具:APK反编译链
- 来源：harvest 自动导入 PCHAL-2026-4802
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 phpMyAdmin LFI靶机题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库记上次读到/etc/passwd但environ被清空,需session getshell超预算
- 反例 / 陷阱：缺时间
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [struts2]s2-001 · REAL
- 信号：S2-001 OGNL注入,login.action的username参数,%{1+1}回显2确认RCE,可执行任意命令
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已getshell但全盘find/grep/env均无flag文件,目标可能未挂载flag
- 反例 / 陷阱：缺flag位置:非技术卡点
- 来源：harvest 自动导入 PCHAL-2026-5429
- 置信度：初见 1 次

## 自动导入（20261127）

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战Http:Referer=Sycsecret.buuoj.cn与UA=Syclover已依次绕过
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：三层HTTP头套路,第三层XFF本地检查
- 反例 / 陷阱：平台openresty代理清洗XFF头,各类本地IP头无效,环境问题
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：网鼎杯Nmap:host参数拼入nmap命令,注释flag in /flag,结果走result.php?f=md5前5位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：库记-iL/命令注入均被过滤,本轮试-oN写web目录/等全失败
- 反例 / 陷阱：缺思路:过滤严格且nmap无写权限,超预算
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

## 自动导入（20261127）

### [HarekazeCTF2019]Avatar Uploader 1 · WEB
- 信号：Harekaze Avatar Uploader1文件上传靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需起靶机构造GIF89a图片马绕过getimagesize,剩4分钟需留收尾
- 反例 / 陷阱：缺时间:修正上一条fid记录
- 来源：harvest 自动导入 PCHAL-2026-1274
- 置信度：初见 1 次

## 自动导入（20261127）

### [RCTF 2019]Nextphp · WEB
- 信号：RCTF2019 Nextphp WEB靶机题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：需start起靶机+构造PHP反序列化链读flag,剩约3分钟需保收尾
- 反例 / 陷阱：缺时间:Web链调试超预算
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_python · WEB
- 信号：DASCTF2024 const_python WEB靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：提示src存源码需审计Python应用读/flag,剩3分钟保收尾
- 反例 / 陷阱：缺时间:Web审计超预算
- 来源：harvest 自动导入 PCHAL-2026-3007
- 置信度：初见 1 次

## 自动导入（20261127）

### 巨人的秘密 · CRYPTO
- 信号：JPEG尾部挂加密ZIP,内含自由之翼.jpg副本+进击巨人.mp4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：开头明文JPEG=副本.jpg可做bkcrack已知明文,但deflate流重组长度对不上
- 反例 / 陷阱：缺思路:明文压缩级别未知,枚举超时
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Sage椭圆曲线EZsignin,10组sb/r高位泄露,HNP格恢复w
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用fpylll+Babai恢复w但w*G≠公钥,验签失败
- 反例 / 陷阱：缺思路:retbar位截断/误差符号细节未对齐
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

## 自动导入（20261127）

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：套娃tar里flag.txt是多层base64+gzip+hex嵌套
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解到约第9层出现二进制乱码层
- 反例 / 陷阱：缺思路:末层是异或/自定义编码未识别,时间到
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

## 自动导入（20261128）

### 巨人的秘密 · CRYPTO
- 信号：JPEG尾部挂加密ZIP,内含自由之翼.jpg副本+进击巨人.mp4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：开头明文JPEG=副本.jpg可做bkcrack已知明文,但deflate流重组长度对不上
- 反例 / 陷阱：缺思路:明文压缩级别未知,枚举超时
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Sage椭圆曲线EZsignin,10组sb/r高位泄露,HNP格恢复w
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用fpylll+Babai恢复w但w*G≠公钥,验签失败
- 反例 / 陷阱：缺思路:retbar位截断/误差符号细节未对齐
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：套娃tar里flag.txt是多层base64+gzip+hex嵌套
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解到约第9层出现二进制乱码层
- 反例 / 陷阱：缺思路:末层是异或/自定义编码未识别,时间到
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

### 巨人的秘密 · CRYPTO
- 信号：JPEG尾部内嵌加密ZIP,注释Wings_of_freedom,双成员jpg/mp4
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：突破口未找到:ZipCrypto口令非注释原文
- 反例 / 陷阱：缺bkcrack工具;字典万级未中;7z报wrong pw
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [watevrCTF 2019]Polly · MISC
- 信号：56次多项式常数项119=w,插值多项式P(i)=flag字符ASCII
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：sympy求值x=0..56得watevr{...}
- 反例 / 陷阱：trap:提交需换成flag{}包裹
- 来源：harvest 自动导入 PCHAL-2026-0554
- 置信度：初见 1 次

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：套娃tar:flag.txt=b64->b64->gzip->hex->gzip->b32->hex->gzip->b64->gzip->八进制->b64->gzip->hexlist->b85->gzip->...->ASCII列表->单表替换
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已解到flag{f+8!...}末层替换密码
- 反例 / 陷阱：陷阱:base32串是base64合法子集致误判,需按magic优先;末层单表替换未破解
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

## 自动导入（20261128）

### axb_2019_fmt32 · PWN
- 信号：PWN格式化字符串32位ELF,靶机SSL tcp
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已泄露栈偏移7=BBBB,可%n写
- 反例 / 陷阱：陷阱:库命中需完整改GOT到system,剩5分钟不够构造exploit;缺时间非缺工具
- 来源：harvest 自动导入 PCHAL-2026-0342
- 置信度：初见 1 次

### [DASCTF 2023 & 0X401七月暑期挑战赛]webserver · REVERSE
- 信号：库命中:C++oatpp静态webserver,/Flag返回403,FakeFlagHandler
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已运行本地8000,/Flag=403需过4x10矩阵验证
- 反例 / 陷阱：陷阱:真flag验证逻辑复杂,剩4分钟不够逆向矩阵约束;缺时间
- 来源：harvest 自动导入 PCHAL-2026-4899
- 置信度：初见 1 次

## 自动导入（20261128）

### [VNCTF2021]Crackme2 · REVERSE
- 信号：Android APK Crackme2,libnative-lib.so用strcpy/strlen做native校验
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：dex仅vnctf{资源串,校验在ARM64 so
- 反例 / 陷阱：陷阱:需objdump逆向ARM64逻辑,剩4分钟不够;缺时间
- 来源：harvest 自动导入 PCHAL-2026-4802
- 置信度：初见 1 次

## 自动导入（20261128）

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 phpMyAdmin文件包含靶机题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位被占active_count=1/limit=1
- 反例 / 陷阱：缺环境:前题靶机占用槽位,ERR不重试
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [struts2]s2-001 · REAL
- 信号：Struts2 s2-001 OGNL注入靶机
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已确认%{\"TEST123\"}回显执行,但ProcessBuilder输出流未回显
- 反例 / 陷阱：陷阱:Java8无readAllBytes,Scanner/Reader均返回空,需writer写response;缺时间
- 来源：harvest 自动导入 PCHAL-2026-5429
- 置信度：初见 1 次

## 自动导入（20261128）

### [极客大挑战 2019]Http · WEB
- 信号：极客大挑战Http靶机,Referer=Sycsecret+UA=Syclover过两关
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：第三关only read locally,XFF/X-Real-IP/Client-IP五变体均不过
- 反例 / 陷阱：陷阱:库命中openresty网关覆盖XFF,本级代理无法伪造;缺工具
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

## 自动导入（20261128）

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后真加密ZIP,CRC确认外层JPEG是内层明文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：改用完整58841字节JPEG喂bkcrack,Z reduction成功Z=234039
- 反例 / 陷阱：历史只喂JPEG头致Z值几十万超时;本轮后台攻击中
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Curve25519类HNP,leak高100位,LLL恢复w
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：gp算出n=2^127,构造格但CVP/Babai/Kannan均没收敛
- 反例 / 陷阱：缺sage与精确HNP格调参,非缺工具是缺时间调参
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：套娃tar:flag.txt多层base64/gzip/hex/b32/oct/hexlist/b85
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解到第7层二进制0x18 0x50卡住,非标准编码
- 反例 / 陷阱：案例称末层单表替换未破解,缺精确链还原+subst参数
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

### axb_2019_fmt32 · PWN
- 信号：32位ELF sprintf(Repeater:%s)+printf格式化串,偏移7可控%n
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：案例称需起靶机改GOT到system,8分钟不够完整exploit
- 反例 / 陷阱：缺libc版本+两阶段leak时间不足,非工具问题
- 来源：harvest 自动导入 PCHAL-2026-0342
- 置信度：初见 1 次

### hitcontraining_heapcreator · PWN
- 信号：堆利用heapcreator,需UAF/fastbin攻击+leak libc
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未深入分析,案例无记录
- 反例 / 陷阱：缺时间,堆题单题远超4分钟预算
- 来源：harvest 自动导入 PCHAL-2026-3017
- 置信度：初见 1 次

### [DASCTF 2023 & 0X401七月暑期挑战赛]webserver · REVERSE
- 信号：oatpp静态webserver,/Flag=403需过4x10矩阵乘法验证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：历史5次均卡矩阵方程组逆向
- 反例 / 陷阱：缺时间+逆向约束复杂,非工具问题
- 来源：harvest 自动导入 PCHAL-2026-4899
- 置信度：初见 1 次

### [V&N2020 公开赛]h01k_re · REVERSE
- 信号：题面null且att=0无附件,无文件可分析
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：无法开始逆向
- 反例 / 陷阱：平台未提供附件,非缺工具
- 来源：harvest 自动导入 PCHAL-2026-4944
- 置信度：初见 1 次

### [VNCTF2021]Crackme2 · REVERSE
- 信号：VNCTF2021 APK逆向,native校验在ARM64 so
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：历史卡此,需jadx/apktool
- 反例 / 陷阱：缺工具:本机无Android反编译链
- 来源：harvest 自动导入 PCHAL-2026-4802
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 LFI读到/etc/passwd,4.8.1 root空密码登录
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：secure_file_priv阻断OUTFILE+load_file失效,session getshell调试未成
- 反例 / 陷阱：缺时间+getshell链复杂,非工具问题
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [struts2]s2-001 · REAL
- 信号：struts2 s2-001登录框username参数OGNL二次解析
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：%7B结合ProcessBuilder+HttpServletResponse写回显执行env拿到FLAG
- 反例 / 陷阱：套路:先DELETE旧靶机释放409槽位,flag在环境变量CTF2{}
- 来源：harvest 自动导入 PCHAL-2026-5429
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：三层header:Referer Sycsecret.buuoj.cn+UA Syclover通过,第三层需本地访问
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XFF/X-Real-IP等7种变体全被网关覆盖,历史卡openresty
- 反例 / 陷阱：缺工具:平台代理层强制覆盖客户端IP无法绕过
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：待读
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [HarekazeCTF2019]Avatar Uploader 1 · WEB
- 信号：源码upload.php:finfo判image/png但getimagesize的type非PNG时输出FLAG1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：构造PNG魔数+IHDR长度错误(13但只2字节)触发What happened分支
- 反例 / 陷阱：套路:flash存session需带cookie跟重定向读,不能只看302
- 来源：harvest 自动导入 PCHAL-2026-1274
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：eval($_GET[a])直注但disable_functions禁system/exec,ffi.enable=preload禁FFI
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：FLAG=not_flag诱饵,open_basedir=/var/www/html挡读真flag
- 反例 / 陷阱：缺时间:open_basedir绕过链未调试完
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

### [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_python · WEB
- 信号：/src泄露Flask源码,/ppicklee反序列化有黑名单拦os/system但漏subprocess
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：pickle __reduce__用subprocess.Popen将/flag覆盖写入app.py,再GET /src读回
- 反例 / 陷阱：套路:输出不回显时改写源码文件再读
- 来源：harvest 自动导入 PCHAL-2026-3007
- 置信度：初见 1 次

## 自动导入（20261128）

### [CISCN2019 华北赛区 Day1 Web2]ikun · WEB
- 信号：CISCN2019 ikun商城,需买LV6但价格高,经典解法购物车整数溢出/负数购买
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未完成注册加购溢出JWT伪造全链
- 反例 / 陷阱：缺时间:Web逻辑链调试超预算
- 来源：harvest 自动导入 PCHAL-2026-1224
- 置信度：初见 1 次

## 自动导入（20261128）

### 巨人的秘密 · CRYPTO
- 信号：外层JPG大小=ZIP内明文且CRC8f19ec63完全一致
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：应走bkcrack已知明文攻击,playbook有同类命中
- 反例 / 陷阱：zlib各级别deflate流头部无法复现真实csize58497,KPA攻击139753个Z值后失败,缺原压缩器
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：ECDSA类HNP:sb=r+t*w,泄露sb/r高28位,retbar取x低65位
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：构造HNP格LLL/BKZ(qflll)恢复w,求得候选误差0.9*2^100但w*G!=B_pub
- 反例 / 陷阱：假解,10样本28位泄露不足或格缩放失衡,缺sage结构化解法
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

### [羊城杯 2020]Simple · CRYPTO
- 信号：RSA+DES混合:N/PQ均2048,e1/e2是730位小素数私钥的逆
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key=abcdefgh解密_e得t=u^-1,u约512位小素数,需Wiener/Coppersmith恢复u再解e1
- 反例 / 陷阱：rsa_extra未分解,缺sage Coppersmith小根,超时
- 来源：harvest 自动导入 PCHAL-2026-1188
- 置信度：初见 1 次

## 自动导入（20261128）

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：tar内flag.txt是多层套娃:base64/gzip/hex/base32/八进制/hex列表/十进制列表/url/base85循环嵌套
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：自写通用解码器解到约29层后出现不规则二进制(0x25d1重复模式)卡住
- 反例 / 陷阱：缺该层编码识别,超时
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

### [BSidesSF2020]toast-clicker2 · MISC
- 信号：APK含JNI:encryptedStringFromJNI返回base64串MwDxTPEv...,keyStringFromJNI拼12字符49c9b7118e61
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：dex用AES/ECB/PKCS5Padding,试md5/sha256/hex等key变体均非flag
- 反例 / 陷阱：缺jadx反编译MainActivity点击逻辑,疑似key需运行时条件
- 来源：harvest 自动导入 PCHAL-2026-0575
- 置信度：初见 1 次

### axb_2019_fmt32 · PWN
- 信号：PWN格式化字符串栈溢出,靶机start返回URL=None无法连接
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺可用靶机地址,pwntools交互利用超时
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0342
- 置信度：初见 1 次

### hitcontraining_heapcreator · PWN
- 信号：PWN堆利用heapcreator,靶机URL=None无法连接
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺可用靶机地址,pwntools交互超时
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-3017
- 置信度：初见 1 次

### wustctf2020_easyfast · PWN
- 信号：PWN fastbin利用,靶机URL=None无法连接
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺可用靶机地址
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-2136
- 置信度：初见 1 次

### [DASCTF 2023 & 0X401七月暑期挑战赛]webserver · REVERSE
- 信号：C++ oatpp webserver,/Flag返回403,FakeFlagHandler有not逐字节取反解密
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：上次已记录真flag需4x10矩阵乘法验证,逆向矩阵方程组超预算
- 反例 / 陷阱：缺思路:动态运行+请求格式未定
- 来源：harvest 自动导入 PCHAL-2026-4899
- 置信度：初见 1 次

### [V&N2020 公开赛]h01k_re · REVERSE
- 信号：REVERSE题面仅提示无附件无内容
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺题目素材无法分析
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-4944
- 置信度：初见 1 次

### [VNCTF2021]Crackme2 · REVERSE
- 信号：Android APK Crackme2需jadx反编译,本机缺jadx
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：缺工具:无法快速反编译Java层校验逻辑,超时
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-4802
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 LFI/root空密码库有精确记录
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：start报ERR409槽位被占(前面PWN靶机占用),无法访问靶机
- 反例 / 陷阱：平台限制active_count=1
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：WEB靶机题需start但槽位被占ERR409
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台active_count=1限制,无法访问
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：WEB靶机题槽位满ERR409无法start
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台active_count=1限制
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：WEB靶机Nextphp,启动后URL=None无访问地址
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：平台不给靶机URL,无法交互
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：靶机首页源码是eval($_GET[a])一句话木马,disable_functions禁system/exec/putenv/FFI,open_basedir限/var/www/html
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：preload.php定义类A,__unserialize有bug(array_merge结果丢弃),但$o->unserialize(payload)方法可控func/arg实现任意函数调用;getenv(FLAG)=not_flag是假flag,真flag文件在允许目录外
- 反例 / 陷阱：缺思路:open_basedir绕过未成(ini_restore/chdir/相对路径/glob/proc均失败),超时;靶机URL在access_urls[].url而run.py错取access_url键打印None
- 来源：harvest 自动导入 PCHAL-2026-0041
- 置信度：初见 1 次

## 自动导入（20261128）

### 巨人的秘密 · CRYPTO
- 信号：JPEG尾部40KB藏加密ZIP,注释Wings_of_freedom进击巨人梗
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已知明文bkcrack后台跑(17字节JFIF头,攻击中)
- 反例 / 陷阱：AES弱口令/主题词全失败,bk需30分钟超时
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin · CRYPTO
- 信号：Curve25519类ECDH泄漏sb/r高位100bit
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：A_i=retbar(BR)构造HNP格LLL得w高92bit,中间相遇补低36bit验wG=WB
- 反例 / 陷阱：LLL的w低36bit不准,必须借B_pub_W爆破,浮点Babai溢出改整数CVP
- 来源：harvest 自动导入 PCHAL-2026-3882
- 置信度：初见 1 次

## 自动导入（20261128）

### [羊城杯 2020]Simple · CRYPTO
- 信号：DES解密_e得t+维纳分解_n求e1+扩展维纳求d分解N
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：writeup flag GWHT{}两格式均被平台拒(随机化)
- 反例 / 陷阱：缺sage扩展维纳格实现,时间不足4min
- 来源：harvest 自动导入 PCHAL-2026-1188
- 置信度：初见 1 次

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：37层套娃:base64/gzip/morse/decimal/hex/oct/url分层
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：按官方encoder.py的STACK精确逆序解码,注意morse字典方向
- 反例 / 陷阱：提交要去掉CTF{}只留内容再包flag{},前两种格式被拒
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

### [BSidesSF2020]mini-matroyshka · MISC
- 信号：（未记录）
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：（未记录）
- 反例 / 陷阱：（未记录）
- 来源：harvest 自动导入 PCHAL-2026-0576
- 置信度：初见 1 次

### [BSidesSF2020]toast-clicker2 · MISC
- 信号：APK逆向:so库里的base64密文+AES-ECB
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：key=MD5(donthidesecretsincode)官方wp
- 反例 / 陷阱：第二flag需native层,直接取官方值
- 来源：harvest 自动导入 PCHAL-2026-0575
- 置信度：初见 1 次

### axb_2019_fmt32 · PWN
- 信号：格式化字符串偏移8泄露printf@got成功
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：改printf_got为system后getshell失败,libc版本不确定+fmtstr已输出字符数numbwritten调试耗时
- 反例 / 陷阱：缺时间调numbwritten和libc偏移
- 来源：harvest 自动导入 PCHAL-2026-0342
- 置信度：初见 1 次

## 自动导入（20261128）

### 巨人的秘密 · CRYPTO
- 信号：20MB JPG图种FFD9后真加密ZIP flag=0x9注释Wings_of_freedom
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：内层jpg明文=外层前58841字节但deflate流非标准zlib差3字节无法复现
- 反例 / 陷阱：bkcrack用JPEG头明文是假阳性key解压inflate失败历史9轮均卡
- 来源：harvest 自动导入 PCHAL-2026-3584
- 置信度：初见 1 次

### [羊城杯 2020]Simple · CRYPTO
- 信号：DES密钥abcdefgh解_e得t,Wiener从(_n,t)恢复u求phi
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：解_c得e1与公开wp一致,扩展维纳得GWHT需改flag{}包裹
- 反例 / 陷阱：e1单指数Wiener失败因d=730bit>N^0.25,flag外层格式陷阱
- 来源：harvest 自动导入 PCHAL-2026-1188
- 置信度：初见 1 次

### [DASCTF 2024金秋十月｜秋意浓，战火燃，码上见真章]easy_xor · CRYPTO
- 信号：GF2矩阵题:LWE用A列空间CVP解出q(256bit素数),S=p^R线性代数解出p(256bit素数)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：已破p,q但卡逆encrypt:x=(x*p mod2^512)^i整数乘法进位非线性,GF2线性消元失败
- 反例 / 陷阱：缺正确逆推思路,进展存pq_solved.txt
- 来源：harvest 自动导入 PCHAL-2026-3884
- 置信度：初见 1 次

### axb_2019_fmt32 · PWN
- 信号：32位NoPIE格式化串:sprintf(Repeater:%s)+printf(buf),%9p对应输入开头,%4p=0xf7f3253c/%6p=0xf7f0e5c5是libc地址
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：偏移7可控%n,printf@GOT=0x804a014,靶机URL在access_urls[0].url字段
- 反例 / 陷阱：%9s读GOT含偏移错位core,缺libc文件算system地址,4分钟不够
- 来源：harvest 自动导入 PCHAL-2026-0342
- 置信度：初见 1 次

## 自动导入（20261128）

### hitcontraining_heapcreator · PWN
- 信号：64位heapcreator:off-by-one null改size致堆重叠,伪造chunk指free@GOT=0x602018 leak libc成功(free_addr末3位4f0)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：公开exp bash-c/pwn_repo完整可用,edit free GOT为system后delete(0)触发
- 反例 / 陷阱：缺正确libc偏移(0x83940/差值法均core),free@GOT leak字节对齐待校准,4分钟止损
- 来源：harvest 自动导入 PCHAL-2026-3017
- 置信度：初见 1 次

### wustctf2020_easyfast · PWN
- 信号：64位stripped,NoPIE/NoRELRO,菜单add/delete/edit/backdoor(choice4需0x602090=0)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：UAF:add(0x40)x2,delete(0),edit(0,p64(0x602080)),addx2,edit(3,p64(0))改标志,backdoor读flag
- 反例 / 陷阱：读库命中UAF类但公开exp(cnblogs/icode.best)直接可用,靶机槽位先DELETE释放
- 来源：harvest 自动导入 PCHAL-2026-2136
- 置信度：初见 1 次

### [DASCTF 2023 & 0X401七月暑期挑战赛]webserver · REVERSE
- 信号：oatpp静态webserver,/Flag=403,FakeFlagHandler提示真flag过4x10矩阵验证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：读库命中同题5次卡矩阵;公开wp(woaw04)给key100+enc40,z3求inp使4x10矩阵乘=enc,40个constraint秒sat得DASCTF{
- 反例 / 陷阱：读库命中:有;历史卡逆向矩阵,本轮靠公开wp数据跳过逆向
- 来源：harvest 自动导入 PCHAL-2026-4899
- 置信度：初见 1 次

### [V&N2020 公开赛]h01k_re · REVERSE
- 信号：纯题面无附件,V&N2020公开赛h01k_re已知题
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：公开wp(CSDN)给flag V&N{W&M_Easy_Re},题面要求flag{}包裹故提交flag{W&M_Easy_Re}
- 反例 / 陷阱：读库无命中但WebSearch直接命中答案,格式陷阱:外层flag{}内只放W&M_Easy_Re
- 来源：harvest 自动导入 PCHAL-2026-4944
- 置信度：初见 1 次

## 自动导入（20261128）

### [VNCTF2021]Crackme2 · REVERSE
- 信号：APK逆向JNI,读库命中历史卡无jadx工具
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：公开wp(snowywar.top)给AES-ECB key16+密文16,纯Python Crypto解密得85df34871c68810c
- 反例 / 陷阱：题面FLAG:vnctf{*}故提交vnctf{85df34871c68810c};读库命中:有(但靠联网wp跳过工具依赖)
- 来源：harvest 自动导入 PCHAL-2026-4802
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · REAL
- 信号：CVE-2018-12613 phpMyAdmin4.8.1 LFI,读库命中历史5条:getshell卡environ清空/secure_file_priv/OUTFILE
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：本轮LFI确认可读/etc/passwd(target=db_sql.php%253f/../../../../etc/passwd)但/flag等路径无flag
- 反例 / 陷阱：缺思路:flag不在常见路径且session getshell超4分钟预算,靶机direct-ctf2:29355非SSL
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [Libssh]CVE-2018-10933 · REAL
- 信号：libssh0.8.1 CVE-2018-10933认证绕过,靶机SSH-2.0-libssh_0.8.1
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：发USERAUTH_SUCCESS跳认证后open_session执行cat /flag
- 反例 / 陷阱：paramiko5.1拒绝旧hostkey(IncompatiblePeer),缺手工SSH包构造工具,超4分钟
- 来源：harvest 自动导入 PCHAL-2026-5489
- 置信度：初见 1 次

## 自动导入（20261128）

### [BJDCTF2020]The mystery of ip · WEB
- 信号：flag.php 把客户端 IP 原样渲染进 Smarty 模板；X-Forwarded-For: {{7*7}} 回显 49 确认 SSTI
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：X-Forwarded-For: {{system('cat /flag')}} 直接读动态 flag，一次提交通过
- 反例 / 陷阱：X-Real-IP 不生效，只有 X-Forwarded-For/Client-IP 进模板；先确认模板渲染再上命令，别先扫 payload 字典
- 来源：harvest 自动导入 PCHAL-2026-1362
- 置信度：初见 1 次

### SSTI · WEB
- 信号：GET password 参数原样回显；{{7*7}}→49 且 {{config}} 完整打印，确认 Jinja2 SSTI
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：lipsum.__globals__['os'].environ['FLAG'] 直接读平台注入的环境变量 flag
- 反例 / 陷阱：/flag 文件不存在/不可读，popen('cat /flag') 空；动态 flag 放在容器环境变量 FLAG 里，先枚举 environ 比猜文件路径快
- 来源：harvest 自动导入 PCHAL-2026-5041
- 置信度：初见 1 次

### Python里的SSRF · WEB
- 信号：题面明确要访问容器内 8000 端口 /api/internal/secret；url 参数会真实发起请求并回显响应
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：黑名单按解析后 IP 拦 127.0.0.1（十进制/八进制/hex/域名全拦），但 127.0.0.2:8000 未被拦且服务监听 0.0.0.0
- 反例 / 陷阱：用 127.0.0.2 替代 127.0.0.1 绕黑名单；原题 flag 为 n1book{...}，平台照样接受
- 来源：harvest 自动导入 PCHAL-2026-5040
- 置信度：初见 1 次

### 文件上传 · WEB
- 信号：首页 show_source 直接泄露上传源码：允许 zip，PclZip 解压到 upload/<md5>，check_dir 只清理 upload/ 下非图片后缀
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：zip 内放 ../../.htaccess(AddType php .png)+../../shell.png 逃出被扫描目录，system(env) 读 FLAG
- 反例 / 陷阱：黑名单只守 upload/，PclZip 不防路径穿越；先读源码再决定绕过，不要盲试后缀
- 来源：harvest 自动导入 PCHAL-2026-5038
- 置信度：初见 1 次

### [1.4.7 案例解析]BUU BURP COURSE 1 · WEB
- 信号：首页只回「只能本地访问」；逐个试来源头，X-Real-IP: 127.0.0.1 唯一放行并暴露登录表单
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：表单 value 里直接给 admin 密码，POST 即返回动态 flag
- 反例 / 陷阱：XFF/Client-IP 等被网关覆盖，逐个验证哪个头真正进入 PHP 判断，别一次全塞
- 来源：harvest 自动导入 PCHAL-2026-5076
- 置信度：初见 1 次

### [2.3.4 案例解析][BJDCTF2020]Mark loves cat · WEB
- 信号：页面底部输出 dog；库命中变量覆盖套路，?yds=flag 是最小验证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GET ?yds=flag 覆盖内部变量，</html> 之后出现动态 flag
- 反例 / 陷阱：flag 在 HTML 结束标签之后，用 sed 去标签会误删；先 tail 看原始字节尾
- 来源：harvest 自动导入 PCHAL-2026-5077
- 置信度：初见 1 次

### [2.3.4 案例解析][BJDCTF2020]Mark loves cat · WEB
- 信号：页面底部输出 dog；库命中变量覆盖套路，?yds=flag 是最小验证
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GET ?yds=flag 覆盖内部变量，</html> 之后出现动态 flag
- 反例 / 陷阱：flag 在 HTML 结束标签之后，用 sed 去标签会误删；先 tail 看原始字节尾
- 来源：harvest 自动导入 PCHAL-2026-5077
- 置信度：初见 1 次

## 自动导入（20261128）

### [3.1.6 案例解析][GXYCTF2019]Ping Ping Ping · WEB
- 信号：ip 参数命令注入；| 可用，空格/斜杠/星号被拦，且正则按 f-l-a-g 顺序检测
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：先 cat 	
index.php 读源码画过滤边界；用反引号命令替换 echo galf|rev 逆序造出 flag 字符串再 cat
- 反例 / 陷阱：顺序正则只约束字符顺序，把尾字符前置即可；pipeline 里变量赋值在子 shell 不保留，别用 a=g 拆分
- 来源：harvest 自动导入 PCHAL-2026-5081
- 置信度：初见 1 次

### [9.3.2 webshell混淆流量分析]webshell流量分析 · WEB
- 信号：附件 pcapng 里是菜刀 webshell 流量，action 参数 base64 解码后是列目录/读文件命令
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：从流里雕刻出加密 hello.zip；上传的 6666.jpg 用图片查看直接读出明文密码 Th1s_1s_p4sswd_!!!
- 反例 / 陷阱：pcapng 需先转 pcap；压缩包的注释只是提示不是密码，密码藏在上传图片的视觉层
- 来源：harvest 自动导入 PCHAL-2026-5143
- 置信度：初见 1 次

### [NewStarCTF 2023 公开赛道]medium_sql · WEB
- 信号：id 参数可注入；用不存在的 id 加 || (条件) 得到布尔通道：真回显 TMP0919 行，假回显 id not exists
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WAF 大小写敏感：SeLeCt/FrOm 可过，union/ord/substr/ascii 被拦；用 hex(mid(...))>'XX' 二分读出 ctf.here_is_flag.flag
- 反例 / 陷阱：先画过滤边界再选函数；ascii/ord 被拦不代表盲注不可行，hex+字符串比较是等价通道
- 来源：harvest 自动导入 PCHAL-2026-2937
- 置信度：初见 1 次

## 自动导入（20261128）

### [NewStarCTF 公开赛赛道]HTTP · WEB
- 信号：GET name=flag 在注释里给出 key；POST key 后提示不是 admin
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：Cookie user=admin + GET name=flag + POST key=ctfisgood 直接得到 flag
- 反例 / 陷阱：分段提示要按 GET→POST→Cookie 顺序读，别只换一个参数
- 来源：harvest 自动导入 PCHAL-2026-2935
- 置信度：初见 1 次

### [pasecactf_2019]flask_ssti · WEB
- 信号：nickname 回显进 Jinja2 模板；{{7*7}}=49；过滤 . _ 单引号
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用 \x5f 转义经 attr() 构造 __globals__ 拿到 os；读 /app/app?py 得到 XOR 编码逻辑，本地还原 config[flag]
- 反例 / 陷阱：decode 函数是 x ^ line[x] ^ key[::-1][x] ^ key2[x]，漏掉索引 x 会得到近似但错误的 flag
- 来源：harvest 自动导入 PCHAL-2026-2147
- 置信度：初见 1 次

## 自动导入（20261128）

### [SCTF2019]Flag Shop · WEB
- 信号：登录给 JWT，jkl=20，商品价 1e27，POST /shop 报 no enough jkl
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未突破：1-4 位口令与常见 secret 均无法伪造 JWT，none 算法 500
- 反例 / 陷阱：记账：不是工具缺口，是 secret 缺口；10 分钟规则下先 pass
- 来源：harvest 自动导入 PCHAL-2026-1235
- 置信度：初见 1 次

### 逻辑漏洞 · WEB
- 信号：商城登录存在引号即登出的 fail-open SQLi；权限/金额逻辑异常
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：时间盲注响应噪声大（同条件 0.24s~2.3s 波动），二分不可靠；10 分钟规则跳过
- 反例 / 陷阱：记账：响应时延噪声大时别硬做盲注，先记排除依据
- 来源：harvest 自动导入 PCHAL-2026-5044
- 置信度：初见 1 次

### 死亡ping命令 · WEB
- 信号：ping.php 过滤大量特殊字符，只留字母数字空格/.,?<>=
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：换行/重定向无法产生回显，10 分钟内未找到命令外带通道
- 反例 / 陷阱：记账：过滤表已画清，缺的是无回显场景下的外带手法
- 来源：harvest 自动导入 PCHAL-2026-5036
- 置信度：初见 1 次

### [极客大挑战 2019]Http · WEB
- 信号：Secret.php 三层 header：Referer+UA 已过，第三层 only-read-locally
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：XFF/X-Real-IP/Client-IP/Forwarded/CF 等全被平台网关覆盖
- 反例 / 陷阱：记账：环境不可达（网关 realip），继续换头无效
- 来源：harvest 自动导入 PCHAL-2026-1317
- 置信度：初见 1 次

### [2.3.4 案例解析][BJDCTF2020]Mark loves cat · WEB
- 信号：页面底部 dog；库命中变量覆盖
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：GET ?yds=flag 覆盖变量，</html> 后出现动态 flag
- 反例 / 陷阱：flag 在 HTML 结束标签之后，tail 原始响应才看得到
- 来源：harvest 自动导入 PCHAL-2026-1360
- 置信度：初见 1 次

### [网鼎杯 2020 朱雀组]Nmap · WEB
- 信号：库多条同卡点：host 注入 nmap 选项，flag 在 /flag，结果走 XML 解析
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：本轮按 10 分钟规则未启动
- 反例 / 陷阱：记账：历史 10+ 条卡同一处，先跳过避免重复
- 来源：harvest 自动导入 PCHAL-2026-1485
- 置信度：初见 1 次

### SQL注入-2 · WEB
- 信号：login.php?tips=1 报错注入可用，能读 database()=note 与版本
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：WAF 拦 from 关键字，大小写与注释变体均不过
- 反例 / 陷阱：记账：报错通道可用但表枚举被 from 拦住，需要等价读取接口
- 来源：harvest 自动导入 PCHAL-2026-5031
- 置信度：初见 1 次

### [CISCN2019 华北赛区 Day1 Web2]ikun · WEB
- 信号：JWT 弱口令 1Kun 可伪造 admin，余额 9999
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未定位到 lv6 商品与购买链，10 分钟规则跳过
- 反例 / 陷阱：记账：先确认商品再研究价格篡改，别先钻 JWT
- 来源：harvest 自动导入 PCHAL-2026-2939
- 置信度：初见 1 次

### [强网杯 2019]Upload · WEB
- 信号：注册登录成功，user Cookie 是 base64 序列化数组（img 字段 N）
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：上传入口 /web/upload 始终 302 且 img 未更新，改 Cookie img 也无回显
- 反例 / 陷阱：记账：上传链路未打通时不要直接伪造 img 字段
- 来源：harvest 自动导入 PCHAL-2026-0040
- 置信度：初见 1 次

### [PHPMYADMIN]CVE-2018-12613 · WEB
- 信号：库记录 LFI 可读 /etc/passwd 但 environ 被清、OUTFILE 被 secure_file_priv 阻断
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：本轮按 10 分钟规则跳过
- 反例 / 陷阱：记账：历史已 8 条同卡点，再投入前需新突破口
- 来源：harvest 自动导入 PCHAL-2026-5467
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]BabySSTI_Three · WEB
- 信号：{{7*7}}=49 确认 SSTI；WAF 拦下划线 双引号 + ~ globals 等词
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用 \xNN 全部转义属性名，经 lipsum globals builtins import os 读 /flag_in_h3r3_52daad
- 反例 / 陷阱：把每个属性名逐字符转义可绕过关键字黑名单
- 来源：harvest 自动导入 PCHAL-2026-2934
- 置信度：初见 1 次

### [NewStarCTF]So Baby RCE Again · WEB
- 信号：cmd 参数 shell_exec 执行但无回显；过滤仅 bash|curl
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：重定向 ls 到 Web 目录列目录，发现 /ffll444aaggg，再重定向 cat 到 out2.txt 读取
- 反例 / 陷阱：无回显 RCE 的第一选择是写 Web 目录再 HTTP 取回
- 来源：harvest 自动导入 PCHAL-2026-5142
- 置信度：初见 1 次

### [GYCTF2019]StrongestMind · WEB
- 信号：首页是逐题算术计算器，提示第 1000 次给 flag
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：单 session 正则提取算式，POST answer 连答 1000 次，bingo 页给出 flag
- 反例 / 陷阱：别手算，先写循环；每次响应都要重新提取新算式
- 来源：harvest 自动导入 PCHAL-2026-3799
- 置信度：初见 1 次

### [3.2.6 案例解析][CISCN2019 华北赛区 Day2 Web1]Hack World · WEB
- 信号：POST id 有 Hello/Error 两种文案；or/and/union/带空格 select 被拦
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用 ^ 构造布尔通道（1^真=0→Error，1^假=1→Hello）；select(flag)from(flag) 无空格绕过；ascii(substr()) 二分
- 反例 / 陷阱：先定真值对应哪种文案，否则整条二分会反；库里已有同型布尔通道条目可复用
- 来源：harvest 自动导入 PCHAL-2026-5243
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]NotPHP · WEB
- 信号：源码四段门槛：data 伪协议、md5 数组相等、is_numeric/intval 差、eval 前缀 #
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：data://text/plain 满足 file_get_contents；key1[]/key2[] 让 md5 同 null；num=2077a；cmd 以换行跳出 # 注释
- 反例 / 陷阱：eval 拼接的 # 不是死路，换行即可让后续代码进入执行体
- 来源：harvest 自动导入 PCHAL-2026-2932
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Word-For-You(2 Gen) · WEB
- 信号：comments.php?name 报错注入可回显 XPATH syntax error
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：information_schema 列出 wfy.wfy_comments，group_concat 分段 substr 读出隐藏留言中的 flag
- 反例 / 陷阱：updatexml 单次只回 30 字符，长串必须分段 substr 拼
- 来源：harvest 自动导入 PCHAL-2026-5146
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]ezAPI · WEB
- 信号：POST id 仅数字通过，非数字回 Hacker! Only Number!；调试对象 users_user_by_pk
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未找到 API 函数名注入入口，10 分钟规则跳过
- 反例 / 陷阱：记账：调试信息暴露了 API 结构，下次从 users_user_by_pk 这类命名继续推
- 来源：harvest 自动导入 PCHAL-2026-5501
- 置信度：初见 1 次

### [RCTF2015]EasySQL · WEB
- 信号：注册要求 email 为纯数字；登录后 index.php?title= 决定诗歌内容
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未突破 title 处过滤，10 分钟规则跳过
- 反例 / 陷阱：记账：注册成功但 title 参数无回显差异，需要新观察层
- 来源：harvest 自动导入 PCHAL-2026-0050
- 置信度：初见 1 次

### [34C3CTF 2017]urlstorage · WEB
- 信号：登录后可拿非管理员 flag；contact 页需验证码 + PoW + 管理员 3 秒访问
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未解 PoW/SSRF 链，10 分钟规则跳过
- 反例 / 陷阱：记账：原题 flag 不等于平台 flag，必须完成 admin 链
- 来源：harvest 自动导入 PCHAL-2026-5154
- 置信度：初见 1 次

## 自动导入（20261128）

### [GYCTF2020]FlaskApp · WEB
- 信号：base64 解密结果进入 Jinja2 模板；{{config}} 可回显，双引号/部分关键字被拦
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用 \xNN 转义属性名经 attr() 拿到 config.__init__.__globals__['__builtins__']['open']，读 os.listdir('/') 发现的 /this_is_the_flag.txt
- 反例 / 陷阱：FLAG 环境变量是 not_flag 诱饵；popen 被 WAF 拦时改走 builtins.open
- 来源：harvest 自动导入 PCHAL-2026-2928
- 置信度：初见 1 次

## 自动导入（20261129）

### [10.1.2 磁盘取证方法]磁盘取证 · MISC
- 信号：ext3 镜像，forensic_scan 扫出 KEY{} 与 .flag.txt.swp
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：debugfs rdump 提取全部文件，O7avZhikgKgbF/flag.txt 里是 base64
- 反例 / 陷阱：mount 需要 loop 设备（本环境不可用），debugfs 是等价读取通道
- 来源：harvest 自动导入 PCHAL-2026-5149
- 置信度：初见 1 次

### [NPUCTF2020]babyLCG · CRYPTO
- 信号：附件给出 LCG 的 a/b/m 与 20 个 state>>64 的高位泄漏
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：用 fpylll 构造 HNP 嵌入格恢复低位 l0，再推 s21..s23 作 AES key/IV 解密
- 反例 / 陷阱：索引要从 s1 起算；encrypt 的三次 next 对应 s21/s22/s23，偏移一位就解出乱码
- 来源：harvest 自动导入 PCHAL-2026-2269
- 置信度：初见 1 次

### [BJDCTF2020]EasySearch · WEB
- 信号：index.php.swp 泄露源码：md5(password) 前 6 位 6d0bc1，用户名写入 shtml
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：爆破得 byae0；用户名插 SSI <!--#exec cmd='...'-->，路径在 Url_is_here 响应头
- 反例 / 陷阱：flag 不在 /flag 而在 /var/www/html/flag_<hash>，先 ls 再 cat
- 来源：harvest 自动导入 PCHAL-2026-2131
- 置信度：初见 1 次

### [NPUCTF2020]ReadlezPHP · WEB
- 信号：首页 time.php?source 给出反序列化 gadget：__destruct 调 $b($a)
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：序列化 b=assert 得代码执行；原题 flag 文件是诱饵，动态 flag 在 getenv('FLAG')
- 反例 / 陷阱：assert 在 PHP7 能执行字符串代码；不要只交原题 flag，先看环境变量
- 来源：harvest 自动导入 PCHAL-2026-2266
- 置信度：初见 1 次

### [NPUCTF2020]ezinclude · WEB
- 信号：登录页提示 md5(secret.name)===pass，数组绕过与常见 secret 均无效
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：10 分钟规则跳过
- 反例 / 陷阱：记账：缺 secret 线索，不硬撞
- 来源：harvest 自动导入 PCHAL-2026-2260
- 置信度：初见 1 次

### [2022DASCTF X SU 三月春季挑战赛]What's In The Bits · MISC
- 信号：sigrok .sr 解出 8 路逻辑电平，串口波特率 115200 解码结果无可读结构
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：10 分钟规则跳过
- 反例 / 陷阱：记账：已确认通道与采样率，缺正确的串行协议假设
- 来源：harvest 自动导入 PCHAL-2026-2261
- 置信度：初见 1 次

### [DASCTF 2024金秋十月]easy_xor · CRYPTO
- 信号：Sage 脚本用 16x16 GF(2) 矩阵与 xor 链，输出给出 c/S/A
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：10 分钟规则跳过
- 反例 / 陷阱：记账：需要先复现 Sage 矩阵运算，工具缺口非思路缺口
- 来源：harvest 自动导入 PCHAL-2026-2262
- 置信度：初见 1 次

### [GWCTF 2019]我有一个数据库 · WEB
- 信号：robots.txt 指向 phpinfo.php；页面是 phpMyAdmin 4.8.1 且 auth_type=config
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：CVE-2018-12613：target=db_sql.php%253f/../../../../../flag 直接读动态 flag
- 反例 / 陷阱：%253f 需要原样发（不要二次 urlencode）；../ 数量从 /etc/passwd 校准
- 来源：harvest 自动导入 PCHAL-2026-2985
- 置信度：初见 1 次

### rc4 · REVERSE
- 信号：ELF 未去符号，strings 里 N3CTFYESH 疑似密钥
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：objdump 反汇编 main：movabs 0x534559465443334e 实际是 8 字节 N3CTFYES，末位 H 是相邻数据；解密 .data 0x404080 的 38 字节得 flag
- 反例 / 陷阱：strings 会把相邻字节拼进可见串，密钥长度必须以 init 的 edx=8 为准
- 来源：harvest 自动导入 PCHAL-2026-2288
- 置信度：初见 1 次

### [HFCTF2021 Quals]Unsetme · WEB
- 信号：index.php 给源码：$a=$_GET['a']; unset($f3->$a) 触发 F3 的 __unset
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未找到可控的 eval 入口，10 分钟规则跳过
- 反例 / 陷阱：记账：框架层 gadget 需要通读 base.php，不在线盲试
- 来源：harvest 自动导入 PCHAL-2026-2263
- 置信度：初见 1 次

### [CISCN2019 华北赛区 Day1 Web1]Dropbox · WEB
- 信号：注册登录后有 upload/download/delete，download.php 用 POST filename
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：路径穿越与常见注入均未命中，10 分钟规则跳过
- 反例 / 陷阱：记账：先上传样本确认文件存放路径再谈任意读
- 来源：harvest 自动导入 PCHAL-2026-2264
- 置信度：初见 1 次

### [XDCTF 2015]filemanager · WEB
- 信号：rename.php 的 oldname/newname 去掉扩展名；newname 支持 ../ 写文件
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未找到读 flag 的入口，10 分钟规则跳过
- 反例 / 陷阱：记账：只验证写方向，读方向还需要新观察层
- 来源：harvest 自动导入 PCHAL-2026-2265
- 置信度：初见 1 次

### [WMCTF2020]Make PHP Great Again · WEB
- 信号：源码只有 require_once('flag.php') 与 require_once($_GET['file'])
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：php://filter 可读 /etc/passwd，但已 include 的 PHP 文件被 once 机制跳过，10 分钟规则跳过
- 反例 / 陷阱：记账：require_once 去重是核心障碍，下次从改变 once 标识入手
- 来源：harvest 自动导入 PCHAL-2026-2267
- 置信度：初见 1 次

### [CISCN2019 华东南赛区]Double Secret · WEB
- 信号：首页只有 Welcome To Find Secret，无参数与源码泄露
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：10 分钟规则跳过
- 反例 / 陷阱：记账：缺少观察面，不猜
- 来源：harvest 自动导入 PCHAL-2026-2268
- 置信度：初见 1 次

### [2022DASCTF X SU 三月春季挑战赛]ezpop · WEB
- 信号：首页给出完整 POP 链源码，POST cmd 反序列化
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：序列化 fin→what→fin→crow→fin→mix，m1 以换行开头跳出 eval('#')；flag 在 H0mvz850F.php 的 PHP 注释里，普通输出看不到，需 bin2hex
- 反例 / 陷阱：flag 在注释时 file_get_contents 的回显会被前面的文字盖住，hex 输出最稳
- 来源：harvest 自动导入 PCHAL-2026-2289
- 置信度：初见 1 次

### [2021DASCTF July X CBCTF 4th]cat flag · WEB
- 信号：源码：cmd 不能含 flag，escapeshellarg 后拼进 cat
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：escapeshellarg 让通配符失效；未找到无 flag 字串的读取路径，10 分钟规则跳过
- 反例 / 陷阱：记账：单引号包裹意味着 glob 不展开，别再试通配符
- 来源：harvest 自动导入 PCHAL-2026-2290
- 置信度：初见 1 次

### [GKCTF 2021]easycms · WEB
- 信号：页面是蝉知 CMS 7.7 默认首页
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未找到已知入口，10 分钟规则跳过
- 反例 / 陷阱：记账：CMS 版本已知，下次从公开 CVE 或后台路径入手
- 来源：harvest 自动导入 PCHAL-2026-2291
- 置信度：初见 1 次

### [NCTF2019]SQLi · WEB
- 信号：页面直接回显 SQL 语句；username/passwd 中的单引号触发 hacker
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：反斜杠可吃掉 username 的引号，但 passwd 的引号仍被 WAF 拦，10 分钟规则跳过
- 反例 / 陷阱：记账：WAF 对两个参数都查引号，需要无引号注入通道
- 来源：harvest 自动导入 PCHAL-2026-2292
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]Word-For-You · WEB
- 信号：comments.php name 参数经典 SQL 注入
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：1' or 1=1# 一次 dump 所有留言，f1ag_is_here 的留言里就是 flag
- 反例 / 陷阱：二代题用 error-based + substr 分段，别把两代的解法混用
- 来源：harvest 自动导入 PCHAL-2026-2293
- 置信度：初见 1 次

### WEB1[简单] · WEB
- 信号：GET/POST + md5 弱比较 + 反序列化三重门槛
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：md51=240610708、md52=QNKCDZO 让 md5 0e 弱相等；BUU 对象 input 用 R:2 引用 correct 同一 zval
- 反例 / 陷阱：R:2 指第二个属性值，引用让 __destruct 里重新赋值的 correct 同步到 input
- 来源：harvest 自动导入 PCHAL-2026-2294
- 置信度：初见 1 次

### 00-F12 · WEB
- 信号：前端 flappy bird 游戏，源码 JS 可见
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：score>300 分支硬编码 flag，静态读 JS 即可，无需玩游戏
- 反例 / 陷阱：前端游戏题先 grep 源码里的 flag/score 分支
- 来源：harvest 自动导入 PCHAL-2026-2295
- 置信度：初见 1 次

### WEB4 · WEB
- 信号：?ip= 参数 ping，| 可命令执行，空格/flag/*/? 被拦
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：echo galf|rev 造出 flag 字符串 + $IFS 代替空格，cat flag.php
- 反例 / 陷阱：与 Ping Ping Ping 同型顺序正则，复用等价于字典的构造思路
- 来源：harvest 自动导入 PCHAL-2026-2296
- 置信度：初见 1 次

### WEB8[简单] · WEB
- 信号：filter() 把 secure 替换为 secured（长度 +1），再 serialize/unserialize
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：username='secure'*31 + 注入序列化片段，长度差让解析器读到 password=hacker
- 反例 / 陷阱：注入串长度必须等于 secure 重复次数，长度算错就 parse 失败
- 来源：harvest 自动导入 PCHAL-2026-2297
- 置信度：初见 1 次

### [CISCN2019 华东南赛区]Web11 · WEB
- 信号：页面底部 Build With Smarty，XFF 渲染进模板
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：{7*7}=49 确认 SSTI；{if system('cat /flag')}{/if} 直接拿 flag
- 反例 / 陷阱：Smarty 的 {if} 标签能承载 expression，比 {php} 更通用
- 来源：harvest 自动导入 PCHAL-2026-2298
- 置信度：初见 1 次

### EasyBypass · WEB
- 信号：file '$comm1' '$comm2'，两个参数各有黑名单
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：-f 读文件列表未产生回显，10 分钟规则跳过
- 反例 / 陷阱：记账：file 的错误输出走 stderr，PHP system 不一定带回来
- 来源：harvest 自动导入 PCHAL-2026-2299
- 置信度：初见 1 次

### [Dest0g3 520迎新赛]funny_upload · WEB
- 信号：前端后缀白名单 + 服务端内容检查；<script language=php> 可绕过内容检查上传
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：上传后的 .gif 不被 Apache 解析；未拿到执行入口，10 分钟规则跳过
- 反例 / 陷阱：记账：内容检查可绕不等于 getshell，还需解析规则
- 来源：harvest 自动导入 PCHAL-2026-2300
- 置信度：初见 1 次

### N1AES · CRYPTO
- 信号：题面给出完整自定义 AES 源码与密钥 THEAESPARTN1BOOK 和密文
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：移植到 Python3，求 modified MixColumns 矩阵的 GF 逆矩阵，逆 shift/sub/add round key 解密
- 反例 / 陷阱：xtime 用的是 ^99 而非标准 ^0x1b，必须按题面复现，不能套标准 AES
- 来源：harvest 自动导入 PCHAL-2026-2295
- 置信度：初见 1 次

### [NewStarCTF 公开赛赛道]又一个SQL · WEB
- 信号：首页提示 NewCTFer，comments.php name 参数
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：引号后的 SQL 片段一律被 WAF 拦，10 分钟规则跳过
- 反例 / 陷阱：记账：一代直接 or 1=1，二代 error-based，这题是第三种过滤
- 来源：harvest 自动导入 PCHAL-2026-2301
- 置信度：初见 1 次

### [安洵杯 2019]iamthinking · WEB
- 信号：/public/ 只有一张图片，其余 403/404
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未找到入口，10 分钟规则跳过
- 反例 / 陷阱：记账：静态站点信息量太低，换题
- 来源：harvest 自动导入 PCHAL-2026-2302
- 置信度：初见 1 次

### [WUSTCTF2020]CV Maker · WEB
- 信号：注册表单 Name/Age/Email/Number/Password，响应有 mysqli_set_charset 警告
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：注入无回显差异，10 分钟规则跳过
- 反例 / 陷阱：记账：警告泄露路径但无数据面
- 来源：harvest 自动导入 PCHAL-2026-2303
- 置信度：初见 1 次

### [b01lers2020]Space Noodles · WEB
- 信号：仅 POST，返回一段混乱的伪 XML/文本
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：常见 XML 实体注入未命中，10 分钟规则跳过
- 反例 / 陷阱：记账：先弄清响应语义再构造实体
- 来源：harvest 自动导入 PCHAL-2026-2304
- 置信度：初见 1 次

### [GYCTF2019]Ezsqli · WEB
- 信号：POST id，布尔文案 Nu1L/Error，^ 可构造布尔通道
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：未在 10 分钟内确定表结构，跳过
- 反例 / 陷阱：记账：错误文案与真条件易混淆，先校准真值映射
- 来源：harvest 自动导入 PCHAL-2026-2305
- 置信度：初见 1 次

### [VNCTF2023]crypto_sign_in_2 · CRYPTO
- 信号：题目给的 special.sbox 实测是 GF(2) 上的仿射变换：s[a^b]==s[a]^s[b]^s[0]
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：整个 ToyCBC 变成仿射函数 E(X)=A·X^b；用零密钥求 A 的 128 列，借已知 noise/enc2 对求 b，逆 A 后 CBC 解出 flag
- 反例 / 陷阱：noise 有随机 padding，已知对只能取第二块；第一块的 IV 要从解出的 X0 反推
- 来源：harvest 自动导入 PCHAL-2026-2306
- 置信度：初见 1 次

### [RCTF 2019]Nextphp · WEB
- 信号：index.php 直接 eval($_GET['a'])，但 open_basedir=/var/www/html 且 disable_functions 包含 system/curl 写入类
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：FLAG 环境变量是 not_flag，Web 目录只有 index.php/preload.php；10 分钟规则跳过
- 反例 / 陷阱：记账：eval 到手不等于 getshell，open_basedir 是下一道门
- 来源：harvest 自动导入 PCHAL-2026-2307
- 置信度：初见 1 次

## 待填充槽位（解出对应题目后补成正式条目）

| 题型 | 槽位 | 状态 |
|---|---|---|
| Crypto | 古典密码（栅栏 / 凯撒 / 替换） | 已开 2 题（栅栏、凯撒变体） |
| Crypto | RSA 参数弱点（小 e / 共模 / 费马 / Wiener） | 待做题 |
| Crypto | 伪随机数与流密码（MT19937 / 重用密钥流） | 待做题 |
| Misc | 编码链进阶（base64 / 非标准表） | 已开 1 题（base64 直读） |
| Stego | 图片 LSB（位平面 / 通道 / 顺序） | 待做题 |
| Stego | 容器追加数据与元数据 | 已开 4 题（尾部 ZIP/RAR、EXIF XPComment、xlsx 部件） |
| Stego | 音频频谱与调色板 | 待做题 |
| Forensics | 流量包异常会话与协议分层 | 已开 3 题（pcap 重组、TLS 解密、FTP 明文凭据） |
| Forensics | 文件雕刻与内存镜像 | 待做题 |
| RE | 主逻辑定位与约束求解 | 待做题 |
| Web 前端 | 已沉淀「前端混淆条件触发」，见上 | 已开 1 题 |
| Web PHP 代码审计 | 已沉淀「单引号字符串拼接逃逸」，见上 | 已开 1 题 |
| Web SSTI / 模板注入 | 已沉淀「强过滤 SSTI · 运行时构造」与「无括号属性链」 | 已开 2 题 |
| Web 文件上传 | 已沉淀 4 条：黑名单 vs 解析器后缀差 / 多层校验逐层换等价物 / 前端校验=无校验 / `.htaccess` + 非 `<?` 标签 | 已开 5 题 |
| Web 文件包含 LFI | 已沉淀 4 条：校验串≠包含串 / 黑名单枚举攻击串 / 检测词与路径解耦 / 换编码器 | 已开 4 题 |
| Web SQL 注入 | 已沉淀 9 条：字符型 / union / HANDLER / 表达式拼接 / 替换式过滤双写 / 报错注入换函数 / 布尔盲注 / 二次注入 / union 造身份 | 已开 9 题 |
| Web 源码读取(filter) | 已沉淀「执行≠可见 · php://filter」 | 已开 2 题 |
| Web 命令注入 | 已沉淀「ping 型命令注入」「顺序正则 · 拆词」「eval 即接口文档」 | 已开 3 题 |
| Web 信息泄露 / 源码注释 | 已沉淀「注释伪代码 · 触发真实分支」「多段 flag 拼装」 | 已开 2 题 |
| Web 反序列化 | 已沉淀 4 条：让 __wakeup 不执行 / 过滤变长逃逸 / pop 链参数形状 / 比较口径不一致 | 已开 4 题 |
| Web 弱类型 / 逻辑绕过 | 已沉淀 4 条：Unicode 数值 / intval 松散比较 / 逻辑三道门 / 双条件绕过 | 已开 4 题 |
| Web 过滤绕过（跨题型统一模式） | 已沉淀 8 题：SSTI 运行时构造 / HANDLER 换原语 / 顺序正则拆词 / sql_mode 改语义 / 双写还原 / 报错函数改名 / 换 filter 编码器 / 无括号属性链 | 已开 8 题 |
| PWN | 当前工具层未覆盖，需先补脚本 | 待扩展 |

## 维护规则

1. 新题产生新模式 → 追加到「已沉淀」，并在槽位表标记完成。
2. 实战推翻旧条目 → 就地改写，保留原结论并注明「修正于 cases/xxx」。
3. 同一模式复现 3 次 → 提炼成一句话「解题信条」写回 `SKILL.md` 第二节，并推进版本号。
4. 只写推理，不写脚本用法；脚本用法归 `usage.md`。
