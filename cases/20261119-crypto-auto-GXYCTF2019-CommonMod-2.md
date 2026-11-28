# 20261119 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

product=24个n,new.txt=AES加密的init^17modn,old.txt=20个nextInt

## 突破口

库命中Hastad思路但需恢复JavaRandom种子重放probablePrime拿AESkey再开17次方逆推flag

## 弯路 / 陷阱

链条过长超4分钟,素数搜索随机消耗难精确重放,末段generate_init_state近似单向

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
