# 20261115 MISC · [NewStarCTF 公开赛赛道]WebShell！

## 题目

- 来源：PCHAL-2026-4459（Easy）
- 题型：MISC

## 信号

pcap中POST参数n3wst4r=且请求体@ini_set开头为蚁剑特征;题要flag{密码_用户名_机密内容}

## 突破口

按WP密码n3wst4r,whoami回显www-data,cat secret得Y0UAr3G00D,三段拼接

## 弯路 / 陷阱

响应是随机数+base64+随机数且gzip,须去头尾再解码,别只盯请求参数

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
