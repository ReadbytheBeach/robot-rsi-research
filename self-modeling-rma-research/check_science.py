"""复算 Bongard 等（2006）表 1 的拓扑识别率和图 3 的平均前进位移。

论文 https://github.com/jbongard/jbongard.github.io/blob/c367a00afcf0db5cb392ca9a9fb6a75cecc09d56/papers/2006_Science_Bongard.pdf
数据 https://github.com/jbongard/2006_Science_BongardZykovLipson/tree/4e18f65839e6e2e74a355da4df8abaa1692298d1/Gaits

假定各次建模实验相互独立。区间和检验均为本地复算，未校正多重比较。
步态文件无表头，列号、正方向与单位按图 3 散点反推，位移仅作近似核对。
"""

import argparse
from math import comb, isfinite, sqrt
from pathlib import Path
from statistics import NormalDist, mean

N = 30
BASELINES = {"随机批量": 7, "随机交替": 8}
ACTIVE = 13


def wilson95(k, n):
    """单个二项比例的双侧 Wilson 区间，不作连续性校正。"""
    z = NormalDist().inv_cdf(0.975)
    center = k + z**2 / 2
    radius = z * sqrt(k * (n - k) / n + z**2 / 4)
    return (center - radius) / (n + z**2), (center + radius) / (n + z**2)


def fisher_two_sided(a, b, n):
    """两组各 n 次，固定边际，累加概率不高于观测表的所有表。"""
    total = a + b
    observed = comb(n, a) * comb(n, b)
    weights = (
        comb(n, k) * comb(n, total - k)
        for k in range(max(0, total - n), min(n, total) + 1)
    )
    return sum(w for w in weights if w <= observed) / comb(2 * n, total)


def forward_cm(path, columns, column, scale):
    rows = [line.split() for line in path.read_text().splitlines() if line.strip()]
    if len(rows) != N or any(len(row) != columns for row in rows):
        raise ValueError(f"{path} 应有 {N} 行、{columns} 列")
    values = [float(row[column - 1]) * scale for row in rows]
    if not all(map(isfinite, values)):
        raise ValueError(f"{path} 含非有限位移")
    return mean(values)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("gaits_dir", type=Path, help="作者代码仓库的本地 Gaits 目录")
    directory = parser.parse_args().gaits_dir
    try:
        # 文件、列数、前进位移列（从 1 起算）、换算到厘米的推定因子。
        means = {
            "真机随机": forward_cm(directory / "Physical_Random.txt", 2, 1, 0.1),
            "真机优化": forward_cm(directory / "Physical_Optimized.txt", 2, 1, 0.1),
            "模型预测": forward_cm(directory / "Simulated_Optimized.txt", 4, 4, -10),
        }
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print("表 1  损伤前正确识别身体拓扑的比例与名义 95% Wilson 区间")
    for label, k in {**BASELINES, "主动选动作": ACTIVE}.items():
        lo, hi = wilson95(k, N)
        print(f"{label}  {k}/{N}  {k / N:.1%}  [{lo:.2%}, {hi:.2%}]")
    for label, k in BASELINES.items():
        print(f"主动选动作 vs {label}  双侧 Fisher p = {fisher_two_sided(ACTIVE, k, N):.6f}")

    print(f"图 3  平均前进位移（按图推定单位和方向，每组 {N} 条）")
    for label, value in means.items():
        print(f"{label}  ≈ {value:.2f} cm")


if __name__ == "__main__":
    main()
