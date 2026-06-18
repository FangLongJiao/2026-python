"""Stage 4 — 雷達圖

規格：
  1. create_radar(results: dict, output: str) -> str
     生成雷達圖，回傳輸出路徑
  2. 輸出 assets/radar.png，PNG 必須產生且非空檔
  3. 至少需 3 種方法資料，不足拋出 ValueError
  4. matplotlib 不存在時拋出 ImportError
  5. assets/ 目錄不存在時自動建立
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def create_radar(results: dict, output: str) -> str:
    """生成雷達圖呈現三種搜尋的多維權衡。

    Args:
        results: dict，格式 {method: {dim: value, ...}}
        output: 輸出 PNG 路徑

    Returns:
        實際寫入的檔案路徑

    Raises:
        ValueError: results 不足 3 種方法
    """
    if len(results) < 3:
        raise ValueError(f"至少需 3 種方法，得到 {len(results)}")

    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)

    methods = list(results.keys())
    dimensions = list(results[methods[0]].keys())
    num_dim = len(dimensions)
    angles = np.linspace(0, 2 * np.pi, num_dim, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))

    for method in methods:
        values = [results[method][d] for d in dimensions]
        values += values[:1]
        ax.fill(angles, values, alpha=0.1)
        ax.plot(angles, values, label=method)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(dimensions)
    ax.legend(loc="upper right")
    plt.savefig(output, dpi=100, bbox_inches="tight")
    plt.close(fig)

    return output


if __name__ == "__main__":
    import doctest
    doctest.testmod()