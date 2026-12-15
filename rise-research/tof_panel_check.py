"""复算 RSI-025 的理想平板示例。只使用 Python 标准库。

坐标原点为水平放置的测距传感器光心，x 朝前、y 朝左、z 朝上。
几何规则见 pollen-robotics/microduck @ 258add0 的 kinematics/src/tof.rs。
每区只取中心射线，忽略噪声、遮挡、测距状态及历史帧。
"""

from collections import Counter
from math import cos, hypot, radians, sin

GRID = 8
FOV_DEG = 45.0
SENSOR_HEIGHT_M = 0.08
PANEL_WIDTH_M = PANEL_HEIGHT_M = 0.30
FLOOR_FRACTION = 0.85
MIN_HORIZONTAL_M = 0.10


def panel_counts(distance_m, bearing_deg):
    """板面竖直、下缘着地，板面法线沿光心到板中心的水平方向。"""
    bearing = radians(bearing_deg)
    counts = Counter()
    step = FOV_DEG / GRID
    angles = [radians(FOV_DEG / 2 - (i + 0.5) * step) for i in range(GRID)]
    for elevation in angles:
        for azimuth in angles:
            # 将单位射线旋转到板面的局部坐标系。
            delta = azimuth - bearing
            normal = cos(elevation) * cos(delta)
            lateral = cos(elevation) * sin(delta)
            vertical = sin(elevation)
            if normal <= 0:
                counts["miss"] += 1
                continue
            slant = distance_m / normal
            height = SENSOR_HEIGHT_M + slant * vertical
            if abs(slant * lateral) > PANEL_WIDTH_M / 2 or not 0 <= height <= PANEL_HEIGHT_M:
                counts["miss"] += 1
            elif -slant * vertical >= FLOOR_FRACTION * SENSOR_HEIGHT_M:
                counts["floor"] += 1
            elif slant * hypot(normal, lateral) < MIN_HORIZONTAL_M:
                counts["too_close"] += 1
            else:
                counts["hit"] += 1
    return counts


def main():
    # 按正文表格顺序，同时检查左右镜像。
    cases = [
        (15, 0, (64, 0, 0, 0)),
        (9.5, 0, (16, 48, 0, 0)),
        (8, 0, (0, 64, 0, 0)),
        (15, 90, (0, 0, 0, 64)),
    ]
    fields = ("hit", "too_close", "floor", "miss")
    print("distance_cm bearing_deg", *fields)
    for cm, bearing, expected in cases:
        counts = panel_counts(cm / 100, bearing)
        result = tuple(counts[key] for key in fields)
        print(cm, bearing, *result)
        if result != expected or sum(result) != GRID**2:
            raise ValueError(f"表格与计算不一致，距离 {cm} cm，方位 {bearing}°")
        if counts != panel_counts(cm / 100, -bearing):
            raise ValueError("左右镜像的计算结果不一致")


if __name__ == "__main__":
    main()
