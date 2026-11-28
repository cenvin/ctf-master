# BabyUpload / 你传你🐎呢 · `.htaccess` + 非 `<?` 标签

- 日期：2026-11-12（连刷 20 题 · 第 7、18 题）
- 方向：Web / 文件上传（GXYCTF2019、MRCTF2020）
- 结果：两题均 `accepted=true`，1 分，attempt=1
- flag：`CTF2{806d3532-74e4-4153-89f8-341bee46adb1}` / `CTF2{1839186e-27be-42ad-911d-bdbf34cd11db}`

## 信号

- 第 7 题：后缀白名单 jpg/png/gif，内容过滤 `<?`；`Content-Type: image/gif` 反被拒（"上传类型也太露骨"），`image/jpeg` 放行；`.htaccess` 能传，回显 `/var/www/html/upload/<md5>/.htaccess`。
- 第 18 题：后缀含 `php`/`phtml` 立刻 `我寻思 your problem?`；`.htaccess`、`.user.ini` 都能传；目录也是 `/upload/<md5>/`。

## 假设与排序

- **H1**：后缀过不去 → 改**解析规则**（`.htaccess` 的 `AddType`）；`<?` 过不去 → 换另一种 PHP 开标签。
- H2：`.user.ini` 的 `auto_prepend_file` → 可行但需要目标文件被 PHP 解析，绕一层，优先级低。
- H3：图片马 + 二次渲染绕过 → 本题没有二次渲染，不需要。

## 验证

```
1) POST .htaccess  (Content-Type: image/jpeg)
   AddType application/x-httpd-php .gif     # 第 18 题写 .png
2) POST shell.gif  (GIF89a 头 + <script language="php">echo file_get_contents("/flag");</script>)
3) GET  /upload/<md5>/shell.gif
   -> CTF2{...}
```

`system()` 被 `disable_functions` 拦时改 `file_get_contents`，`scandir("/")` 可用来确认 flag 路径。

## 突破口

后缀和内容是两道独立的门：**后缀门守的是"文件叫什么"，内容门守的是"里面写什么"**。`.htaccess` 改的是服务器的解析规则，`<script language="php">` 换的是 PHP 的开标签——两个都不在各自的检查项里。

## 陷阱

- `.htaccess` 只对**同目录**生效，而目录名是随机 md5 且**按会话生成**：换 session 就是新目录，必须先传 htaccess 再传马，顺序不能反。
- 第 18 题的 `.png` 必须在 `AddType` 里注册，否则 GIF/PNG 头会被当静态文件直接返回，看到的是源码而不是执行结果。
