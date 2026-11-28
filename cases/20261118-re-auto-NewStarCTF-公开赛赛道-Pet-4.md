# 20261118 RE · [NewStarCTF 公开赛赛道]Petals Level Up (easy)

## 题目

- 来源：PCHAL-2026-4873（Easy）
- 题型：RE

## 信号

32位输入经sbox(~(32^c))+4轮ROR异或+链式异或,与0x4020的32字节target比较,flag=md5(passwd)

## 突破口

用hook memcmp拿到变换输出并建f映射,但target多数字节无原像

## 弯路 / 陷阱

缺思路:混淆跳转致step3控制流未完全还原,逆推passwd非可打印且本地校验不通过,超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
