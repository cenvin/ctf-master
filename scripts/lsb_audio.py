#!/usr/bin/env python3
# lsb_audio.py - CTF 音频隐写: WAV LSB 提取 + 频谱图导出
#   LSB: 纯标准库 wave
#   频谱图: numpy(FFT) + PIL(渲染) —— 用于"频谱里藏文字/图"类题型
# 依赖: pip install pillow numpy
import argparse
import sys
import wave

import numpy as np
from PIL import Image

import stego_core as sc


def extract(path, bit=0, order="lsb"):
    w = wave.open(path, "rb")
    n = w.getnframes()
    raw = w.readframes(n)  # bytes
    bits = [(b >> bit) & 1 for b in raw]
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        byte = 0
        for j in range(8):
            b = bits[i + j]
            if order == "msb":
                byte = (byte << 1) | b
            else:
                byte |= b << j
        out.append(byte)
    return bytes(out)


def _read_samples(path):
    """读 WAV 为单声道 float 数组(numpy)。"""
    w = wave.open(path, "rb")
    n = w.getnframes()
    sw = w.getsampwidth()
    ch = w.getnchannels()
    raw = w.readframes(n)
    if sw == 1:
        arr = np.frombuffer(raw, dtype=np.uint8).astype(np.float32) - 128.0
    elif sw == 2:
        arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    elif sw == 4:
        arr = np.frombuffer(raw, dtype=np.int32).astype(np.float32)
    else:
        arr = np.frombuffer(raw, dtype=np.uint8).astype(np.float32)
    if ch > 1:
        arr = arr.reshape(-1, ch).mean(axis=1)
    return arr


def spectrogram(path, out_png, nfft=1024, hop=256):
    sig = _read_samples(path)
    # 分帧加窗
    frames = []
    for start in range(0, len(sig) - nfft, hop):
        seg = sig[start : start + nfft] * np.hanning(nfft)
        spec = np.abs(np.fft.rfft(seg))
        frames.append(spec)
    if not frames:
        raise ValueError("音频过短, 无法分帧")
    S = np.array(frames).T  # [freq, time]
    S = np.log1p(S)
    # 归一化到 0-255, y 轴翻转(低频在下), 转置使时间沿 x 轴
    S = (S - S.min()) / (S.max() - S.min() + 1e-9) * 255.0
    img = S.astype(np.uint8)
    img = np.flipud(img).T  # [time, freq]
    im = Image.fromarray(img, mode="L")
    im.save(out_png)
    return out_png


def main():
    ap = argparse.ArgumentParser(description="CTF WAV LSB 提取 + 频谱图")
    ap.add_argument("wav")
    ap.add_argument("-b", "--bit", type=int, default=0, help="比特平面 0..7 (默认 0)")
    ap.add_argument("-O", "--order", default="lsb", choices=["lsb", "msb"])
    ap.add_argument("-o", "--out", help="将 LSB 提取字节写入文件")
    ap.add_argument("--spectrogram", help="导出 STFT 频谱图到该 PNG (看频谱隐写)")
    ap.add_argument("--nfft", type=int, default=1024)
    ap.add_argument("--hop", type=int, default=256)
    args = ap.parse_args()

    if args.spectrogram:
        try:
            p = spectrogram(args.wav, args.spectrogram, args.nfft, args.hop)
            print(f"[+] 频谱图 -> {p}  (用看图软件打开, 看是否藏了文字/图案)")
        except Exception as e:
            print(f"[!] 频谱图生成失败: {e}")

    data = extract(args.wav, args.bit, args.order)
    if args.out:
        with open(args.out, "wb") as f:
            f.write(data)
        print(f"[+] LSB 提取 {len(data)} 字节 -> {args.out}")
        return
    hits = sc.detect(data)
    if hits:
        for label, text in hits:
            print(f"[HIT] LSB bit={args.bit} {args.order}: {label}={text!r}")
    else:
        sys.stdout.buffer.write(data)
        print(f"\n[+] LSB(bit={args.bit} {args.order}) {len(data)} 字节 (二进制)")


if __name__ == "__main__":
    main()
