# 20261118 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

共模+JAVA AES:24组n=pq与c=init^17 mod n,new.txt是随机AES加密后的c

## 突破口

识别为低指数广播攻击(Hastad),24个c可CRT合并开17次方得init反推flag

## 弯路 / 陷阱

缺路径:AES key在probablePrime后由random.nextBytes生成,素数搜索消耗随机数不确定,无法从old.txt恢复key

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
