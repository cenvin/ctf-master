# 20261118 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

product=24个n,states=c_i=init^17modn,new.txt=AES加密的c_i(随机key来自同一Random)

## 突破口

缺口:需从old.txt的20个nextInt恢复JavaRandom再精确重放probablePrime的random消耗拿AESkey,然后Hastad开17次方得init,最后逆推generate_init_state到flag

## 弯路 / 陷阱

链条过长且末段近似单向,超4分钟预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
