# 20261129 WEB · [BJDCTF2020]EasySearch

## 题目

- 来源：PCHAL-2026-2131（Easy）
- 题型：WEB

## 信号

index.php.swp 泄露源码：md5(password) 前 6 位 6d0bc1，用户名写入 shtml

## 突破口

爆破得 byae0；用户名插 SSI <!--#exec cmd='...'-->，路径在 Url_is_here 响应头

## 弯路 / 陷阱

flag 不在 /flag 而在 /var/www/html/flag_<hash>，先 ls 再 cat

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
