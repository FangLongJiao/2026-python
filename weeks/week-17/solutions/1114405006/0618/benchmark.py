"""Stage 3 — 加速實驗 benchmark 框架

規格：
  1. run_benchmark(n_values, repeat=3) -> list[dict]
     回傳各 n 下各方法平均耗時
  2. 支援 5 種方法：linear, binary, setSearch, bisect, in
  3. n 為任意正整數，無效 n → ValueError
  4. 結果可 JSON 序列化
"""

from typing import List, Dict, Any
from search import linear_search, binary_search, set_search
import bisect
import time


def run_benchmark(n_values: List[int], repeat: int = 3) -> List[Dict[str, Any]]:
    """對多個 n 值執行效能基準測試。

    Args:
        n_values: 要測試的資料大小列表
        repeat: 每個 n 重複測試次數

    Returns:
        List[Dict]: 每個 n 的測試結果，包含 n 和 methods 字典

    Raises:
        ValueError: n_values 包含非正整數
    """
    # 驗證 n_values
    if not isinstance(repeat, int):
        raise TypeError(f"repeat must be an integer, got {type(repeat).__name__}")
    for n in n_values:
        if not isinstance(n, int) or n <= 0:
            raise ValueError(f"n 必須為正整數，得到: {n}")

    results = []

    for n in n_values:
        # 產生測試資料
        sorted_data = list(range(n))
        unsorted_data = list(range(n))
        import random
        random.shuffle(unsorted_data)

        target = n // 2  # 中間值，確保存在

        methods_time = {}

        # 1. linear_search
        elapsed = 0.0
        for _ in range(repeat):
            start = time.perf_counter()
            linear_search(unsorted_data, target)
            elapsed += time.perf_counter() - start
        methods_time["linear"] = elapsed / repeat

        # 2. binary_search (需排序 data)
        elapsed = 0.0
        for _ in range(repeat):
            start = time.perf_counter()
            binary_search(sorted_data, target)
            elapsed += time.perf_counter() - start
        methods_time["binary"] = elapsed / repeat

        # 3. set_search
        elapsed = 0.0
        for _ in range(repeat):
            start = time.perf_counter()
            set_search(unsorted_data, target)
            elapsed += time.perf_counter() - start
        methods_time["setSearch"] = elapsed / repeat

        # 4. bisect
        elapsed = 0.0
        for _ in range(repeat):
            start = time.perf_counter()
            idx = bisect.bisect_left(sorted_data, target)
            if idx < len(sorted_data) and sorted_data[idx] == target:
                pass
            elapsed += time.perf_counter() - start
        methods_time["bisect"] = elapsed / repeat

        # 5. in operator
        elapsed = 0.0
        for _ in range(repeat):
            start = time.perf_counter()
            target in sorted_data
            elapsed += time.perf_counter() - start
        methods_time["in"] = elapsed / repeat

        results.append({
            "n": n,
            "methods": methods_time
        })

    return results


if __name__ == "__main__":
    import doctest
    doctest.testmod()