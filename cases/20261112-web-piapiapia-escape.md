# [0CTF 2016] piapiapia · 过滤变长导致反序列化逃逸

- 日期：2026-11-12（连刷 20 题 · 第 1 题）
- 方向：Web / PHP 反序列化 + 数组绕过类型检查（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{7c1a5497-032d-42ff-a441-ee128073757a}`

## 信号

1. 扫到 `www.zip`（400 KB），源码里 `profile.php` 有 `file_get_contents($profile['photo'])`——`photo` 可控即任意文件读。
2. `class.php` 的 `filter()`：`select|insert|update|delete|where` → `hacker`。其中只有 `where`(5) → `hacker`(6) 会**变长 +1**，其余四个是 6→6 等长。
3. `update.php` 先 `preg_match('/[^a-zA-Z0-9_]/')` + `strlen > 10` 卡 nickname，但检查的是 `$_POST['nickname']`，而 `filter` 作用在 `serialize($profile)` 整体上。

## 假设与排序

- **H1**：过滤使序列化串比声明长度长，多出的字节"逃逸"成新字段。长度差可精确计算 → 先验最高。
- H2：SQL 注入（`username` 拼进 where）→ 注册名里 `'` 被 filter 换成 `_`，排除。
- H3：`php://filter` 直接读 → 没有 include 点，排除。

## 验证

标准构造：`where` 出现 x 次，逃逸串长 34（`";}s:5:"photo";s:10:"config.php";}`）。

```
原始 nickname 值长度 = 5x + 34
过滤后长度           = 6x + 34
要让声明长度 5x+34 恰好等于「34 个 hacker 的长度」→ 5x+34 = 6x → x = 34
```

实测 `nickname=where` 单发：`Warning: file_get_contents(): Filename cannot be empty`——反序列化失败、字段全空，证实长度差会破坏结构。

`nickname[]`（数组）让 `preg_match` 报 warning 返回 false、`strlen(array)` 返回 null，`null > 10` 为假，绕过长度限制：

```python
inner = '";}s:5:"photo";s:10:"config.php";}'
val   = "where"*34 + inner      # 170 + 34 = 204
data  = [("phone","13800138000"),("email","a@b.com"),("nickname[]", val)]
```

访问 `profile.php`，页面里 base64 图片解码即 `config.php` 源码。

## 突破口

`filter()` 是**对整个序列化串**做的，不是对单个字段。所以"某个字段被替换后变长"会污染**全局偏移**，而不是只影响自己。算准 1 字节的膨胀量 × 出现次数，就能让指定的尾部片段从"字段值"变成"结构"。

## 陷阱

- 只想到"nickname 太短放不下 payload"，没想到用**数组**绕过类型检查——`preg_match`/`strlen` 对数组都不返回数字，两个判断同时失效。
- `where`→`hacker` 是**内容全变**（不是加个字符），所以错位后剩下的字节是 `r`，单发必然失败，必须让膨胀量正好吃满，不能多不能少。
