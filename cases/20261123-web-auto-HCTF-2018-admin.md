# 20261123 WEB · [HCTF 2018]admin

## 题目

- 来源：PCHAL-2026-0057（Easy）
- 题型：WEB

## 信号

读库命中多次:HCTF2018 admin,Unicode碰撞admın(U+0131)注册登录或Flask session伪造需secret_key

## 突破口

库卡点:服务器未折叠U+0131首页仍Hello admın无flag,改密码只改admın自身

## 弯路 / 陷阱

靶机启动需60秒,剩约5分钟成本高风险大,时间约束跳过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
