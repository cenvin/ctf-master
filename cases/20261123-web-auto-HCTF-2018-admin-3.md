# 20261123 WEB · [HCTF 2018]admin

## 题目

- 来源：PCHAL-2026-0057（Easy）
- 题型：WEB

## 信号

验证码从Flask session的base64解出,注册ᴬdmin/admın/ⓐdmin成功

## 突破口

登录均显示you are not admin,未触发权限

## 弯路 / 陷阱

缺思路:Unicode normalize未匹配admin,时间到

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
