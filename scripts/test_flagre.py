#!/usr/bin/env python3
# test_flagre.py - 验证 FLAG_RE 对多种 flag 形态的覆盖(含反例)
import stego_core as sc

# (输入字节, 期望是否命中, 说明)
POS = [
    (b"flag{stego_is_s0_bor1ing}", True, "经典 flag{...}"),
    (b"FLAG{UPPER_CASE}", True, "大写 FLAG{...} (忽略大小写)"),
    (b"0xGame{W1_Need_t0_t@k3_a_break}", True, "平台自定义前缀 0xGame{...}"),
    (b"ctf{xyz123}", True, "ctf{...}"),
    (b"CTF{ABC}", True, "CTF{...} 大写"),
    (b"NSSCTF{abc}", True, "NSSCTF{...}"),
    (b"key{secret_value}", True, "key{...}"),
    (b"flag(hello_world)", True, "圆括号 flag(...)"),
    (b"flag[hello_world]", True, "方括号 flag[...]"),
    (b"secret<topsecret>", True, "尖括号 secret<...>"),
    (b"flag: some_token_here", True, "分隔符 flag: ..."),
    (b"ctf=base64token123", True, "分隔符 ctf=..."),
    (b"key-> arrow_token_xyz", True, "箭头 key-> ..."),
    (b"flag: flag{bracketed}", True, "分隔符后接花括号"),
    (b"data...FLAG{inside_noise}more", True, "噪声中的 FLAG{...}"),
]
NEG = [
    (b"hello world this is a test", False, "普通可读文本"),
    (b"for(i<10){return 0;}", False, "代码 for(...){} 不应误判"),
    (b"http://example.com/path", False, "URL http: 非关键词前缀"),
    (b"the answer is 42", False, "answer 后无分隔符"),
    (b"random gibberish qwertyuiop", False, "随机可读串"),
]


def main():
    fail = 0
    for raw, expect, desc in POS:
        got = sc.FLAG_RE.search(raw) is not None
        ok = got == expect
        fail += not ok
        print(f"[{'OK' if ok else 'XX'}] POS {desc}: hit={got} (expect {expect})")
        # 进一步确认 detect 能产出 label
        if ok:
            hs = sc.detect(raw)
            if not hs:
                print(f"    [XX] detect() 未返回任何命中: {desc}")
                fail += 1
    for raw, expect, desc in NEG:
        got = sc.FLAG_RE.search(raw) is not None
        ok = got == expect
        fail += not ok
        print(f"[{'OK' if ok else 'XX'}] NEG {desc}: hit={got} (expect {expect})")
    # 二次解码: base64(flag{...}) 应被 detect 捕获
    import base64
    enc = base64.b64encode(b"flag{b64_inside}")
    dh = sc.detect(enc)
    ok = any(b"flag{b64_inside}" in h[1] for h in dh)
    fail += not ok
    print(f"[{'OK' if ok else 'XX'}] base64 二次解码捕获 flag")
    print(f"\n结果: {'ALL PASS' if fail == 0 else str(fail) + ' 项失败'}")
    return 1 if fail else 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
