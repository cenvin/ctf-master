# 20261126 WEB · [NewStarCTF 2023 公开赛道]Upload again!

## 题目

- 来源：PCHAL-2026-2931（Easy）
- 题型：WEB

## 信号

text

## 突破口

upload:前端validateForm未定义可curl绕过;后端两层:非图片后缀"打不开",含<?提示"php";GIF头+<script language="php">过内容层;filename显式指定传.htaccess(AddType application/x-httpd-php .gif)使gif解析;flag在/this_is_flag非/f

## 弯路 / 陷阱

curl -F filename参数指定.htaccess是绕过后缀黑名单关键;system被禁,file_get_contents可用;需scandir(/)定位真实flag路径

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
