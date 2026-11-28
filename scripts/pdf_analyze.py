#!/usr/bin/env python3
# pdf_analyze.py - PDF 取证分析 (纯 stdlib)
# 提取: 流对象(FlateDecode 自动解压) / 内嵌文件 / JavaScript / URI / 字符串, 并搜 flag。
# 用法: python pdf_analyze.py <file.pdf> [--no-exit]
import argparse
import os
import re
import sys
import zlib

try:
    import crypto_common as C
except ImportError:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", "ctf_crypto"))
    import crypto_common as C

STREAM_RE = re.compile(rb"stream\r?\n(.*?)\r?\nendstream", re.S)
OBJ_RE = re.compile(rb"(\d+)\s+0\s+obj")
URI_RE = re.compile(rb"/URI\s*\(([^)]*)\)")
JS_RE = re.compile(rb"/(?:JS|JavaScript)\s*")
EMBED_RE = re.compile(rb"/EmbeddedFile")


def _decode_stream(data):
    """尝试 zlib 解压 (FlateDecode); 失败返回原始。"""
    try:
        return zlib.decompress(data)
    except Exception:
        return data


def parse(path, stop_on_flag=True):
    with open(path, "rb") as f:
        raw = f.read()
    print(f"[*] 读取 {len(raw)} 字节 PDF")
    hits = []

    # 1) 流对象
    n_stream = 0
    for m in STREAM_RE.finditer(raw):
        n_stream += 1
        body = m.group(1)
        dec = _decode_stream(body)
        fl = C.find_flags(dec)
        if fl:
            hits.append(("stream", fl))
            if stop_on_flag:
                C.report_and_exit(fl, f"pdf:stream#{n_stream}")
    print(f"[*] 解析到 {n_stream} 个 stream 对象")

    # 2) 字符串 / 注释 / 内嵌文件 / JS / URI (在原文上搜)
    txt_flags = C.find_flags(raw)
    if txt_flags:
        hits.append(("raw-text", txt_flags))
        if stop_on_flag:
            C.report_and_exit(txt_flags, "pdf:raw-text")

    uris = [u.decode("utf-8", "replace") for u in URI_RE.findall(raw)]
    has_js = bool(JS_RE.search(raw))
    has_embed = bool(EMBED_RE.search(raw))

    # 3) 对象级扫描: 打印含 /EmbeddedFile 或 /JS 的对象号
    embed_objs, js_objs = [], []
    for om in OBJ_RE.finditer(raw):
        oid = om.group(1).decode()
        seg = raw[om.end():om.end() + 400]
        if EMBED_RE.search(seg):
            embed_objs.append(oid)
        if JS_RE.search(seg):
            js_objs.append(oid)

    return {
        "n_stream": n_stream,
        "hits": hits,
        "uris": uris,
        "has_js": has_js,
        "has_embed": has_embed,
        "embed_objs": embed_objs,
        "js_objs": js_objs,
    }


def main():
    ap = argparse.ArgumentParser(description="PDF 取证分析")
    ap.add_argument("pdf")
    ap.add_argument("--no-exit", action="store_true")
    args = ap.parse_args()
    print(C.BANNER)
    info = parse(args.pdf, stop_on_flag=not args.no_exit)
    print(f"[*] stream 对象: {info['n_stream']}")
    print(f"[*] 含 JavaScript: {info['has_js']}  含 EmbeddedFile: {info['has_embed']}")
    if info["js_objs"]:
        print(f"    JS 对象: {', '.join(info['js_objs'])}")
    if info["embed_objs"]:
        print(f"    内嵌文件对象: {', '.join(info['embed_objs'])}")
    if info["uris"]:
        print(f"[*] URI ({len(info['uris'])}):")
        for u in info["uris"][:20]:
            print(f"    {u}")
    if info["hits"]:
        print(f"\n[✓] 命中 flag:")
        for where, fl in info["hits"]:
            for f in fl:
                print(f"    >>> [{where}] {f.decode('utf-8','replace')}")
        return 0
    print("\n[~] 未发现 flag。")
    return 1


if __name__ == "__main__":
    sys.exit(main())
