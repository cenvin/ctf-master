# [NewStarCTF 2023] include 0。 · 换编码器读源码

- 日期：2026-11-12（连刷 20 题 · 第 24 题）
- 方向：Web / 文件包含 + filter 绕过（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{87d0d6c3-4f53-4650-a739-22e44754e6d5}`

## 信号

```php
$file = $_GET['file'];
if(isset($file) && !preg_match('/base|rot/i',$file)){ @include($file); }
else { die("nope"); }
```

注释：`// FLAG in the flag.php`。

## 假设与排序

- **H1**：`convert.base64-encode` 被 `base` 拦，但 filter 链里还有 `convert.iconv.*`、`zlib.*` → 换编码器。
- **H2**：直接 `?file=flag.php` → 页面只显示 index 自己的源码，flag.php 里只有赋值没有 echo，什么都不输出。
- **H3**：`zlib.deflate` → 实测响应里找不到 `\x78\x9c` 流，未生效。

## 验证

```
?file=php://filter/convert.iconv.utf-8.utf-16/resource=flag.php
```

响应正常部分（index 源码）是 UTF-8，**尾部**多出 104 字节以 `\xff\xfe` 开头——UTF-16LE BOM。按 utf-16 解码尾部：

```
<?php //CTF2{87d0d6c3-4f53-4650-a739-22e44754e6d5}
```

## 突破口

被拦的是**编码器的名字**（`base64`、`rot13`），不是"把源码变成可读文本"这个能力。filter 链里有几十个编码器，换一个不在名单里的就行。

## 陷阱

- 直接 `include flag.php` 看不到东西，容易误判"文件不存在"；其实 `@` 把错误吞了，文件在、只是没 echo。
- 响应是 UTF-8 和 UTF-16 混排，不能整体 `decode("utf-16")`（会把正常部分解成乱码），要按 BOM 定位尾部再解码。
