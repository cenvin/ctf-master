#!/usr/bin/env python3
# angr_template.py - angr 符号执行解题模板 (需 pip install angr)
#
# 这是一份可直接套用的符号执行骨架: 加载二进制, 构造初始状态, 设定到达/避开地址, 求解路径并提取 flag。
# angr 不是标准库, 使用前请先:  pip install angr  (推荐在独立 venv 中安装, 避免污染环境)。
#
# 合规: 仅用于本人授权部署/参与的 CTF 题目与已授权 SRC。未授权目标禁止使用。
import os
import sys

try:
    import angr
    import claripy
except ImportError:
    sys.stderr.write(
        "[x] 未安装 angr。请先:  pip install angr\n"
        "    (建议在独立虚拟环境安装, 不要污染系统/项目 Python。)\n")
    sys.exit(2)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import crypto_common as C
except ImportError:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", "ctf_crypto"))
    import crypto_common as C


def solve(path, find_addr, avoid_addrs=None, stdin=False, concrete=None):
    """符号执行模板。

    path:       二进制路径
    find_addr:  到达即成功的地址 (int, 如 main 里输出 flag 前的地址)
    avoid_addrs:需避开的地址列表 (如失败/退出分支)
    stdin:      True 则对 stdin 做符号输入; 否则对 argv 做符号输入
    concrete:   字典, 固定某些符号 (如已知长度)
    """
    proj = angr.Project(path, auto_load_libs=False)
    state = proj.factory.full_init_state() if stdin else proj.factory.entry_state()
    if stdin:
        simfd = state.posix.get_fd(0)
        data = simfd.read_from(100)
        state.solver.add(data[-1] == 0)  # 以 null 结尾
    else:
        # 对 argv[1] 做符号输入
        sym_arg = claripy.BVS("arg", 100 * 8)
        state = proj.factory.entry_state(args=[path, sym_arg])
    if concrete:
        for k, v in concrete.items():
            state.solver.add(k == v)

    simgr = proj.factory.simgr(state)
    simgr.explore(find=find_addr, avoid=avoid_addrs or [])

    if simgr.found:
        f = simgr.found[0]
        if stdin:
            val = f.posix.dumps(0)  # stdin 回显
        else:
            val = f.solver.eval(sym_arg, cast_to=bytes)
        print(f"[*] 找到可行路径, 输入: {val!r}")
        fl = C.find_flags(val)
        if fl:
            C.report_and_exit(fl, "angr")
        # 没有 flag 形态, 直接打印解出的输入
        print(f"[*] 解出输入 (非 flag 形态): {val!r}")
        return val
    print("[~] 未找到到达目标的路径。")
    return None


def main():
    ap = argparse.ArgumentParser(description="angr 符号执行模板")
    ap.add_argument("path", help="二进制路径")
    ap.add_argument("--find", type=lambda x: int(x, 0), required=True,
                    help="成功地址 (支持 0x 前缀)")
    ap.add_argument("--avoid", nargs="*", default=[],
                    help="需避开地址 (空格分隔, 支持 0x)")
    ap.add_argument("--stdin", action="store_true")
    args = ap.parse_args()
    avoid = [int(a, 0) for a in args.avoid]
    solve(args.path, args.find, avoid_addrs=avoid, stdin=args.stdin)


if __name__ == "__main__":
    main()
