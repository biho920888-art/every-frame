# -*- coding: utf-8 -*-
"""檢查筆記：每一秒都有寫嗎？有沒有整排複製貼上？

python3 scripts/check.py [檔名]
"""
import sys
from collections import Counter
from common import *

v = pick(sys.argv[1] if len(sys.argv) > 1 else None)
out = folder(v)
if not (out / "data.json").exists():
    die("還沒看過這支，先跑 scripts/look.py")
data = json.loads((out / "data.json").read_text(encoding="utf-8"))
rows = {}
for line in (out / "notes.md").read_text(encoding="utf-8").splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) >= 6 and c[0].isdigit():
        rows[int(c[0])] = c
bad = []
for s in data["seconds"]:
    r = rows.get(s["sec"])
    if not r or len(r[4]) < 8:
        bad.append(f"第 {s['sec']} 秒沒寫看到什麼")
    elif s["cuts"] and len(r[5]) < 4:
        bad.append(f"第 {s['sec']} 秒有換鏡頭，沒寫怎麼接的")
for text, k in Counter(r[4] for r in rows.values() if len(r[4]) >= 8).items():
    if k > 1:
        bad.append(f"有 {k} 秒寫得一模一樣：「{text[:20]}」，回去重看那幾張")
if bad:
    print("✗ 還沒看完：\n  " + "\n  ".join(bad[:20]))
    sys.exit(1)
print(f"✓ {len(data['seconds'])} 秒都有寫。這只代表有寫，寫得對不對要打開圖抽查")
