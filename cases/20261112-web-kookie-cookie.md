# [BSidesCF 2019] Kookie · 明文身份 Cookie 直接篡改

- 日期：2026-11-12（连刷 20 题 · 第 4 题）
- 方向：Web / 身份认证缺陷（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{391c3158-5730-4d0f-aca4-2a8d2f88d30f}`

## 信号

1. 页面写着 `Log in as admin!`，同时"泄漏"了账号 `cookie` / `monster`。
2. 登录成功响应头：`Set-Cookie: username=cookie; path=/; HttpOnly`——身份就是一个**明文** cookie。

## 假设与排序

- **H1**：cookie 未签名，直接改 `username=admin` → 先验最高。
- H2：JWT / Flask session 伪造（需要 secret）→ cookie 不是 `.` 分隔的 base64，排除。
- H3：SQL 注入登录 → 登录逻辑正常返回，无报错迹象，优先级最低。

## 验证

```
GET /?action=login&username=cookie&password=monster
  -> Set-Cookie: username=cookie
  -> You're logged in as cookie!

GET /  with  Cookie: username=admin
  -> Congratulations! You're logged in as admin !
  -> Your flag is: CTF2{391c3158-5730-4d0f-aca4-2a8d2f88d30f}
```

## 突破口

题目**主动给了一组合法凭据**——这不是让你去爆破或注入，而是让你先拿到"合法状态的样本"，然后观察这个状态是怎么被记住的。一看是明文 cookie，就说明服务端完全信任客户端声明。

## 陷阱

- `HttpOnly` 容易被误读成"安全"。它只挡 JS 读取，**不挡手工改包**，对身份伪造毫无作用。
- 拿到低权限账号后不要急着找注入点：先看**会话凭据本身**的形态（明文 / base64 / 签名），成本最低。
