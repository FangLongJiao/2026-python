"""Stage 1 — @timeit 裝飾器測試骨架

規格:timing.py 的 timeit 裝飾器必須
  1. 不改變被裝飾函式的回傳值
  2. 用 functools.wraps 保留 __name__ / __doc__
  3. 每次呼叫實際跑 repeat 次(預設 3),把每次耗時(float 秒)append 進 f.records
  4. f.last_elapsed = 本次 repeat 的平均耗時
  5. 裝飾器內不准 print
  6. repeat < 1 → raise ValueError(用 raise,不准 assert)

待辦:
  1. 自己打提示詞跟 AI 討論,補齊下面的測試(可再加);規格每條都要有覆蓋
  2. 跑 `python -m unittest` 確認全紅
  3. commit: "test: stage1 timeit 裝飾器測試"
  4. 寫 timing.py,全綠後 commit: "feat: stage1 實作 timeit 裝飾器"
"""

import unittest
from unittest.mock import patch

from timing import timeit


class TestTimeit(unittest.TestCase):
    def test_returns_original_result(self):
        @timeit
        def multiply(a, b):
            return a * b

        result = multiply(3, 4)
        self.assertEqual(result, 12)

    def test_preserves_function_metadata(self):
        @timeit
        def documented_function(x):
            """This is a docstring for documentation."""
            return x * 2

        self.assertEqual(documented_function.__name__, "documented_function")
        self.assertEqual(documented_function.__doc__, "This is a docstring for documentation.")
        self.assertTrue(callable(documented_function))

    def test_repeat_records_and_average(self):
        @timeit(repeat=2)
        def quick_task():
            return 42

        quick_task()
        self.assertEqual(len(quick_task.records), 2)
        self.assertIsInstance(quick_task.last_elapsed, float)
        self.assertGreaterEqual(quick_task.last_elapsed, 0)

    def test_repeat_below_one_raises_valueerror(self):
        with self.assertRaises(ValueError):
            @timeit(repeat=0)
            def task():
                return 1


if __name__ == "__main__":
    unittest.main()
