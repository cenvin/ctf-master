import os, subprocess, sys, wave
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
FLAG = b"flag{ctf_stego_test_2026}"

def embed_img(img, text, bit=0):
    data = text
    bits = []
    for byte in data:
        for j in range(7, -1, -1):
            bits.append((byte >> j) & 1)
    px = list(img.getdata())
    out, bi = [], 0
    for p in px:
        r, g, b = p
        if bi < len(bits):
            r = (r & ~1) | bits[bi]; bi += 1
        out.append((r, g, b))
    img.putdata(out)

def embed_wav(src, dst, text, bit=0):
    w = wave.open(src, "rb")
    params = w.getparams()
    raw = bytearray(w.readframes(w.getnframes()))
    bits = []
    for byte in text:
        for j in range(7, -1, -1):
            bits.append((byte >> j) & 1)
    bi = 0
    for i in range(len(raw)):
        if bi < len(bits):
            raw[i] = (raw[i] & ~1) | bits[bi]; bi += 1
    w2 = wave.open(dst, "wb"); w2.setparams(params)
    w2.writeframes(bytes(raw)); w2.close()

# --- build test image ---
img = Image.new("RGB", (64, 64), (127, 128, 129))
embed_img(img, FLAG, 0)
img.save(os.path.join(HERE, "test.png"))

# --- build test wav (8kHz, 1s, 16-bit) ---
wav_src = os.path.join(HERE, "test_src.wav")
ww = wave.open(wav_src, "wb"); ww.setnchannels(1); ww.setsampwidth(2)
ww.setframerate(8000); ww.writeframes(b"\x80\x00" * 8000); ww.close()
embed_wav(wav_src, os.path.join(HERE, "test.wav"), FLAG, 0)

ok = True
# --- test lsb_image sweep ---
print("=== lsb_image sweep on test.png ===")
r = subprocess.run([PY, os.path.join(HERE, "lsb_image.py"),
                    os.path.join(HERE, "test.png")], capture_output=True, text=True)
print(r.stdout)
if "flag" in r.stdout.lower():
    print("IMAGE SWEEP: PASS")
else:
    print("IMAGE SWEEP: FAIL"); ok = False

# --- extract exact ---
exact_img = os.path.join(HERE, "exact.bin")
print("=== lsb_image extract -c 0 -O msb --out exact.bin ===")
r = subprocess.run([PY, os.path.join(HERE, "lsb_image.py"),
                    os.path.join(HERE, "test.png"), "-c", "0", "-O", "msb", "--out", exact_img],
                   capture_output=True, text=True)
print(r.stdout)
out = open(exact_img, "rb").read()
print("extracted bytes:", out[:60])
if out.startswith(FLAG):
    print("IMAGE EXACT: PASS")
else:
    print("IMAGE EXACT: FAIL"); ok = False

# --- forensic_scan ---
print("=== forensic_scan on test.png ===")
r = subprocess.run([PY, os.path.join(HERE, "forensic_scan.py"),
                    os.path.join(HERE, "test.png")], capture_output=True, text=True)
print(r.stdout)

# --- lsb_audio ---
exact_wav = os.path.join(HERE, "exact_wav.bin")
print("=== lsb_audio on test.wav ===")
r = subprocess.run([PY, os.path.join(HERE, "lsb_audio.py"),
                    os.path.join(HERE, "test.wav"), "-O", "msb", "-o", exact_wav],
                   capture_output=True, text=True)
print(r.stdout)
out = open(exact_wav, "rb").read()
print("extracted bytes:", out[:60])
if out.startswith(FLAG):
    print("AUDIO EXACT: PASS")
else:
    print("AUDIO EXACT: FAIL"); ok = False

print("\n==== RESULT:", "ALL PASS" if ok else "SOME FAIL", "====")
