# 20261124 MISC · [NewStarCTF 公开赛赛道]Yesec no drumsticks 3

## 题目

- 来源：PCHAL-2026-4461（Easy）
- 题型：MISC

## 信号

NewStar Yesec3多选题套娃:XZ→lzip→bzip2→gzip→tar→7z→rar→zip→secret.jpg,poem.txt藏零宽字符

## 突破口

装lzip自动剥7层到secret.jpg(哆啦A梦),steghide试Yesec等密码失败,guna.zip弱密码4位数字无果

## 弯路 / 陷阱

缺思路:secret.jpg隐写密码未找到,零宽解码得Yesec片段但非直接flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
