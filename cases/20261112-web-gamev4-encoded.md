# [VNCTF2022] GameV4.0 · 前端数据文件里的双层编码

- 日期：2026-11-12（连刷 20 题 · 第 19 题）
- 方向：Web / 前端资源分析（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`VNCTF{Welcome_to_VNCTF2022}`（老题保留原前缀）

## 信号

页面是 Vue 小游戏，加载 `lib/*.js` + `js/{data,index,item,base,story,editor}.js`。`js/data.js` 有 78 KB，是关卡数据。

在 `Levels["FLAG"]` 的末尾：

```js
"name": "FLAG",
"ZmxhZw==": "Vk5DVEYlN0JXZWxjb21lX3RvX1ZOQ1RGMjAyMiU3RA=="
```

## 假设与排序

- **H1**：字段名就是编码后的提示 → `base64("flag") === "ZmxhZw=="`，确认；值再解两层。
- H2：真的去玩通关 → 关卡数据是方块推箱子，成本极高且未必触发。
- H3：找后端接口 → 全站只有 `axios` 引入，没有 API 调用。

## 验证

```
base64 解码 "Vk5DVEYlN0JXZWxjb21lX3RvX1ZOQ1RGMjAyMiU3RA=="
  -> VNCTF%7BWelcome_to_VNCTF2022%7D
URL 解码 %7B / %7D
  -> VNCTF{Welcome_to_VNCTF2022}
```

## 突破口

**键名本身就是说明书**：`ZmxhZw==` 解出来是 `flag`，等于出题人告诉你"这一项就是 flag，按同样的方式解"。键值对的两个字段用了同一套编码，不需要猜。

## 陷阱

- 只解一层会得到 `VNCTF%7B...`，`%7B`/`%7D` 是 URL 编码的花括号，必须再解一次才成形。
- flag 是 `VNCTF{...}` 不是 `CTF2{...}`，单前缀正则会漏；平台接受原格式，直接提交即可。
