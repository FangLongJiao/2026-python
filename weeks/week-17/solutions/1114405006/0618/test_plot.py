"""Stage 4 — 雷達圖測試

規格：
  1. create_radar(results: dict, output: str) -> str
     生成雷達圖，回傳輸出路徑
  2. 輸出 assets/radar.png，PNG 必須產生且非空檔
  3. 至少需 3 種方法資料，不足拋出 ValueError
  4. matplotlib 不存在時拋出 ImportError
  5. assets/ 目錄不存在時自動建立
"""

import unittest
import os
import tempfile
import shutil

from plot import create_radar


class TestRadar(unittest.TestCase):
    def test_radar_png_created_and_nonempty(self):
        """一般案例：PNG 確實產生且非空檔"""
        results = {
            "linear": {"time": 0.8, "memory": 0.6, "complexity": 0.3, "readability": 1.0},
            "binary": {"time": 0.5, "memory": 0.7, "complexity": 0.7, "readability": 0.6},
            "setSearch": {"time": 1.0, "memory": 0.3, "complexity": 0.9, "readability": 0.4},
        }
        output = os.path.join(tempfile.mkdtemp(), "radar.png")
        result = create_radar(results, output)
        self.assertTrue(os.path.isfile(result))
        self.assertGreater(os.path.getsize(result), 0)

    def test_edge_assets_dir_auto_created(self):
        """Edge case：assets/ 目錄不存在時自動建立"""
        results = {
            "linear": {"time": 0.8, "memory": 0.6, "complexity": 0.3, "readability": 1.0},
            "binary": {"time": 0.5, "memory": 0.7, "complexity": 0.7, "readability": 0.6},
            "setSearch": {"time": 1.0, "memory": 0.3, "complexity": 0.9, "readability": 0.4},
        }
        tmpdir = tempfile.mkdtemp()
        nonexistent = os.path.join(tmpdir, "nonexistent", "radar.png")
        result = create_radar(results, nonexistent)
        self.assertTrue(os.path.isdir(os.path.dirname(result)))
        self.assertTrue(os.path.isfile(result))
        self.assertGreater(os.path.getsize(result), 0)

    def test_insufficient_data_raises_valueerror(self):
        """不足 3 種方法應拋出 ValueError"""
        results = {
            "linear": {"time": 0.8, "memory": 0.6, "complexity": 0.3, "readability": 1.0},
        }
        with self.assertRaises(ValueError):
            create_radar(results, "dummy.png")


if __name__ == "__main__":
    unittest.main()