"""Stage 3 — 加速實驗 benchmark 測試

規格：
  1. benchmark.run_benchmark(n_values, repeat=3) -> list[dict]
     回傳各 n 下各方法平均耗時
  2. 支援方法：linear_search, binary setSearch binary bisect in
  3. n 為任意正整數，無效 n → ValueError
  4. 結果可 JSON 序列化存入 results.json

Edge cases: 極大 n (100000+)、極小 n (1)、重複執行一致性
"""

import unittest
import json
import tempfile
import os

from benchmark import run_benchmark


class TestBenchmark(unittest.TestCase):
    def test_small_n_values(self):
        """一般案例：小 n 值測試"""
        n_values = [1, 10, 100]
        results = run_benchmark(n_values, repeat=2)

        self.assertEqual(len(results), 3)
        for r in results:
            self.assertIn("n", r)
            self.assertIn("methods", r)
            methods = r["methods"]
            self.assertIsInstance(methods, dict)
            # 應包含 5 種方法
            expected = {"linear", "binary", "setSearch", "bisect", "in"}
            self.assertEqual(set(methods.keys()), expected)
            # 所有時間 >= 0
            for t in methods.values():
                self.assertGreaterEqual(t, 0.0)

    def test_large_n_edge_case(self):
        """Edge case: 極大 n (100000+) 效能測試"""
        n_values = [100000, 200000]
        results = run_benchmark(n_values, repeat=1)

        self.assertEqual(len(results), 2)
        for r in results:
            self.assertGreaterEqual(r["n"], 100000)
            methods = r["methods"]
            for name, t in methods.items():
                self.assertGreaterEqual(t, 0.0)
                self.assertLess(t, 10.0)  # 10 秒內完成

    def test_invalid_n_raises_valueerror(self):
        """無效 n 應拋出 ValueError"""
        with self.assertRaises(ValueError):
            run_benchmark([-1], repeat=1)
        with self.assertRaises(ValueError):
            run_benchmark([0], repeat=1)
        with self.assertRaises(ValueError):
            run_benchmark([1.5], repeat=1)

    def test_results_json_serializable(self):
        """結果可 JSON 序列化並寫入檔案"""
        n_values = [10, 100]
        results = run_benchmark(n_values, repeat=1)

        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(results, f)
            temp_path = f.name

        try:
            with open(temp_path, "r") as f:
                loaded = json.load(f)
            self.assertEqual(len(loaded), 2)
            self.assertEqual(loaded[0]["n"], 10)
            self.assertEqual(loaded[1]["n"], 100)
        finally:
            os.unlink(temp_path)

    def test_repeat_consistency(self):
        """同樣 n 重複測試結果一致性（相對誤差 < 50%，較大 n 較穩定）"""
        n_values = [100000]
        r1 = run_benchmark(n_values, repeat=3)[0]["methods"]
        r2 = run_benchmark(n_values, repeat=3)[0]["methods"]

        for method in r1:
            t1, t2 = r1[method], r2[method]
            if t1 > 0 and t2 > 0:
                rel_diff = abs(t1 - t2) / max(t1, t2)
                self.assertLess(rel_diff, 0.5, f"{method}: 重複測試差異過大")


if __name__ == "__main__":
    unittest.main()