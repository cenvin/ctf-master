# [ACTF2020 新生赛] Upload · 前端校验是纸门，phtml 才是后门

- 日期：2026-11-12（连刷 11 题 · 第 7 题）
- 方向：Web / 文件上传（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{9a34ec1c-3870-49c9-85c8-c5d1d329345c}`

## 信号

1. 表单 `onsubmit="return checkFile()"`，字段 `upload_file`，`action` 为空（提交到当前页）。
2. 页面无 `checkFile` 定义（只在外部 `main.js` 里是 Zabbix 库）→ 校验纯前端。
3. 手补 `submit=upload` 后上传有效 GIF，回显 `./uplo4d/<md5>.gif`。

## 假设与排序

- **H1**：前端校验可绕过（直接 POST，不看 JS），后端只按后缀做弱检查。
- H2：后端也检查内容 → 先上传有效 GIF 验证；成功即排除。
- H3：`.php` 被拦、`.phtml/.pht/.php7` 可执行 → 试后缀矩阵。

## 验证

1. `x.gif` 上传成功 → 后端不查内容，落盘 `uplo4d/<md5>.gif`。
2. `x.phtml`、`x.pht`、`x.php7` 均上传成功；`x.php5` 被拦（后缀黑名单含 `php5`）。
3. 访问 `/uplo4d/<md5>.phtml?c=id` → `uid=33(www-data)` → 执行。
4. `?c=ls /;cat /flag` 拿 flag。

## 突破口

`checkFile()` 只在前端跑，`curl` 直接 POST 就绕过了；后端只剩"后缀黑名单"一层，而黑名单只列了 `php/php5`，没列 `phtml/pht/php7`。**前端校验的存在本身就是"后端很弱"的信号**。

## 陷阱

- 上传脚本必须带 `submit=upload`，否则后端 `isset($_POST['submit'])` 不成立，会被误判成"全部拦截"。
- 文件名被 md5 重命名，后缀保留；要从响应里取实际路径。

## 沉淀

- playbook「前端校验=无校验，重点测后端后缀黑名单」；`web_upload_bypass.py` 需补 `--extra submit=upload` 类参数（本轮手工替代）。
