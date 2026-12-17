"""复算 SuperSafe 两段演示中预算峰值到距离最小值的时间差。

数据 https://github.com/supersafe-humanoid/supersafe-humanoid.github.io/blob/1690451501655de0e4aab4030f17297a91eecffc/static/js/zt_data.js
按片段内时间取首次极值。Δt = 距离最小时刻 − 预算峰值时刻，仅描述两条曲线。
"""

import argparse
import json
import math
import re
from pathlib import Path


def summarize(name, clip):
    t, z, d = (clip[key] for key in ("t", "z", "d"))
    if not (len(t) == len(z) == len(d) >= 2):
        raise ValueError(f"{name} 数组长度不一致或样本不足")
    if not all(math.isfinite(v) for seq in (t, z, d) for v in seq):
        raise ValueError(f"{name} 含非有限值")
    step = t[1] - t[0]
    if step <= 0 or not all(math.isclose(b - a, step) for a, b in zip(t, t[1:])):
        raise ValueError(f"{name} 时间轴须等间隔递增")
    i = z.index(max(z))
    j = d.index(min(d))
    print(f"{name}  n={len(t)}  间隔={step:.2f} s  "
          f"预算峰值={z[i]:.3f} @ {t[i]:.2f} s  "
          f"最近距离={d[j]:.3f} m @ {t[j]:.2f} s  Δt={t[j]-t[i]:+.2f} s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="本地 zt_data.js 文件")
    args = parser.parse_args()
    # 只解析赋值右侧的 JSON，不执行 JavaScript。
    text = args.path.read_text(encoding="utf-8")
    match = re.fullmatch(r"\s*(?://[^\n]*\n\s*)*window\.ZT\s*=\s*(\{.*\})\s*;?\s*", text, re.S)
    if not match:
        parser.error("未找到独立的 window.ZT 数据赋值")
    data = json.loads(match[1])
    for name in ("stick", "head"):
        summarize(name, data[name])


if __name__ == "__main__":
    main()
