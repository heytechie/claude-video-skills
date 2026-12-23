import subprocess, sys
f = sys.argv[1]; w, h = (64, 36) if "16x9" in f else (36, 64)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
n = w * h; fr = [raw[i:i + n] for i in range(0, len(raw), n)]
def d(a, b): return sum(abs(x - y) for x, y in zip(fr[a], fr[b])) / n
hits = []
for i in range(1, len(fr) - 1):
    a = d(i - 1, i)
    if a < 4: continue
    b, c = d(i, i + 1), d(i - 1, i + 1)
    if b > 4 and c < 0.5 * min(a, b): hits.append((round(i / 60, 3), round(a, 1), round(b, 1), round(c, 1)))
print(f.split("-")[-1], len(fr), "frames; single-frame outliers:", hits)
