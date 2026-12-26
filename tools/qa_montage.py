"""Pack qa_frames.py output into fewer, larger review images: python3 tools/qa_montage.py out/ep039
-> out/ep039/qa/m_over_N.jpg (2 overview sheets side by side) and m_ev_N.jpg (2 event sheets stacked)."""
import glob, sys
from PIL import Image
q = sys.argv[1] + "/qa/"
num = lambda p: int(p.rsplit("_", 1)[1][:-4])
for pat, tag, side in (("overview_*.jpg", "m_over", True), ("events_*.jpg", "m_ev", False)):
    fs = sorted(glob.glob(q + pat), key=num)
    for k in range(0, len(fs), 2):
        a = [Image.open(f) for f in fs[k:k + 2]]
        if side: o = Image.new("RGB", (sum(i.width for i in a), max(i.height for i in a)))
        else: o = Image.new("RGB", (max(i.width for i in a), sum(i.height for i in a)))
        x = y = 0
        for i in a:
            o.paste(i, (x, y)); x += i.width if side else 0; y += 0 if side else i.height
        o.save(f"{q}{tag}_{k // 2}.jpg", quality=84); print(f"{q}{tag}_{k // 2}.jpg")
