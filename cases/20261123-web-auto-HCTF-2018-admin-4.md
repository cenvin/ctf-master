# 20261123 WEB · [HCTF 2018]admin

## 题目

- 来源：PCHAL-2026-0057（Easy）
- 题型：WEB

## 信号

Unicode欺骗ᴬdmin(U+1D2C)注册→nodeprep变Admin,change页strlower二次变admin改其密码

## 突破口

session里image字段base64即验证码;change表单字段是newpassword

## 弯路 / 陷阱

先删已解PWN靶机释放409槽位;公开flag不对,实拿CTF2动态flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
