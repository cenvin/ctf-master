# [极客大挑战 2019] BuyFlag · 身份、密码、长度三道门

- 日期：2026-11-12（连刷 11 题 · 第 11 题）
- 方向：Web / 弱类型与逻辑绕过（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{f83e28b9-5e94-431b-b07f-0fe25f10a1dd}`

## 信号

1. `pay.php` 源码注释给了 password 逻辑：`is_numeric` 拦数字、`$password == 404` 放行。
2. 题面「Only Cuit's students can buy the FLAG」。
3. 直接 POST `password=404a&money=100000000` **毫无输出**——不是被拦，是**没进逻辑**。

## 假设与排序

- **H1**：还缺一个身份条件（"Cuit's students"）→ 试 `Cookie: user=1`。
- H2：`money` 有长度限制 → 待 H1 之后观察。
- H3：`flag.php` 直接访问 → 404，排除。

## 验证

| 请求 | 实际输出（去 HTML 注释后） |
|---|---|
| POST `password=404a&money=100000000` | 无（未进逻辑） |
| 同上 + `Cookie: user=1` | `you are Cuiter` `Password Right!` `Nember lenth is too long` |
| `money=1e9` + Cookie | **出 flag** |
| `money=1e8` + Cookie | `you have not enough money,loser~` |

## 突破口

三个独立条件按顺序暴露：
1. **身份**：`Cookie: user=1` 才输出 `you are Cuiter`（前端文案是提示，真正的门是 Cookie）。
2. **密码**：`404a` 非数字但 PHP 7 松散比较 `== 404` 为真。
3. **金额**：`100000000`（9 位）触发"长度太长"——限制的是**字符串长度**，不是数值。`1e9` 只有 3 个字符，值却是 10 亿，直接过。

## 陷阱

- 无输出 ≠ 被拦。先去 HTML 注释后看**实际渲染内容**，否则会把注释里的源码当成执行结果（本轮踩过：grep 到注释里的 `Password Right`）。
- 长度限制用科学计数法绕，是"表示法"层面的绕过，不是数值篡改。
- `1e8`（等于门槛）仍判 `not enough`，说明是严格大于。

## 沉淀

- playbook「逻辑题三道门：身份 Cookie / 弱比较密码 / 长度限制用科学计数法」；reasoning 补「无输出先分清是拦截还是未进分支」。
