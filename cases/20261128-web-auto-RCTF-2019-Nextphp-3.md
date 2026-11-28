# 20261128 WEB · [RCTF 2019]Nextphp

## 题目

- 来源：PCHAL-2026-0041（easy）
- 题型：WEB

## 信号

靶机首页源码是eval($_GET[a])一句话木马,disable_functions禁system/exec/putenv/FFI,open_basedir限/var/www/html

## 突破口

preload.php定义类A,__unserialize有bug(array_merge结果丢弃),但$o->unserialize(payload)方法可控func/arg实现任意函数调用;getenv(FLAG)=not_flag是假flag,真flag文件在允许目录外

## 弯路 / 陷阱

缺思路:open_basedir绕过未成(ini_restore/chdir/相对路径/glob/proc均失败),超时;靶机URL在access_urls[].url而run.py错取access_url键打印None

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
