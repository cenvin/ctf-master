# 20261115 CRYPTO · [MRCTF2020]Easy_RSA

## 题目

- 来源：PCHAL-2026-1142（Easy）
- 题型：CRYPTO

## 信号

easy_RSA.py给P_n/P_F_n/Q_n/Q_E_D/C;_P,_Q均为nextprime(2021p±2020q)双层RSA

## 突破口

S=P_n-P_F_n+1解二次方程得p1q1;Q侧用已知e·d分解Q_n(ed-1=k·phi);各求nextprime得_P/_Q,phi解密

## 弯路 / 陷阱

rsa_extra.py --pq-sum未分解成功;自写Miller-Rabin nextprime;MRCTF{}被拒,平台认flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
