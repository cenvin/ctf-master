# 2026-11-12 WEB · 上传题的两条链：前端校验绕过 与 上传后包含

## 题目

- 来源 / 题型 / 难度：BUUCTF · Upload-Labs-Linux(Pass-01) / BUU UPLOAD COURSE 1 / Easy

## 信号清单

1. 选文件后**页面没发请求就弹窗提示**「只能上传 jpg」→ 校验在 JS 里，改前端或直接构造请求即可。
2. 上传成功但返回的是「文件已保存到 uploads/xxx.jpg」→ 后面一定有 `?file=` 之类的包含点。

## 验证过程

| 题目 | 突破口 |
|---|---|
| Pass-01 | 前端 `checkFile()` 拦截 → 用 `curl -F` 直接 POST，或浏览器禁用 JS |
| UPLOAD COURSE 1 | 上传 `.jpg` 里带 PHP 代码 → `index.php?file=uploads/xxx.jpg` 包含执行 |

## 弯路

- Pass-01 一开始在研究 `.phtml`/`.php5` 后缀 —— 那是 Pass-03 之后的事；**Pass-01 只拦前端**，构造请求就过。
- 上传+包含题里，`?file=` 的值要用**相对路径**（`uploads/xxx.jpg`），给绝对路径会被 `str_replace('../')` 之类过滤掉。

## 沉淀

> 上传题先判「校验在哪一层」：前端 JS（构造请求绕过）→ 后端后缀黑名单（`.phtml/.php5/.htaccess`）→ 内容检测（图片马 + 包含）→ 二次渲染（对比像素）。
> 判断依据：**有没有发出网络请求**。没请求 = 前端；有请求且被拒 = 后端。
