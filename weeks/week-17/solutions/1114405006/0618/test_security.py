"""Stage 5 — 安全性自掃測試

對照 OpenSSF Secure Coding Guide for Python 三章：
  03 Numbers       — pyscg-0004: Use Integer Loop Counters
  05 Exception     — pyscg-0018: Validate Numeric Data Beyond Type Checking
  04 Neutralization — pyscg-0047: Use Allow Lists Over Deny Lists

適用條目：3 條
不適用條目（理由見下方）：
  - pyscg-0008 Prevent Format String Injection: 本專案無使用者輸入字串格式化
  - pyscg-0009 Prevent OS Command Injection: 本專案無系統命令執行
  - pyscg-0010 Prevent SQL Injection: 本專案無資料庫操作
"""

import unittest

from timing import timeit
from search import linear_search, binary_search, set_search
from benchmark import run_benchmark


class TestSecurityPython(unittest.TestCase):

    # ── 05 Exception Handling ──────────────────────────────────────
    # pyscg-0018: Validate Numeric Data Beyond Type Checking
    def test_timeit_repeat_must_be_integer(self):
        """timeit 的 repeat 必須是整數，不接受 float"""
        for invalid in [2.5, 3.14, 0.5]:
            with self.subTest(repeat=invalid):
                with self.assertRaises(TypeError):
                    @timeit(repeat=invalid)
                    def dummy():
                        return 1
                    dummy()

    # ── 03 Numbers ────────────────────────────────────────────────
    # pyscg-0004: Use Integer Loop Counters
    def test_benchmark_repeat_must_be_integer(self):
        """benchmark 的 repeat 必須是整數，不接受 float"""
        for invalid in [1.5, 3.0, 2.7]:
            with self.subTest(repeat=invalid):
                with self.assertRaises(TypeError):
                    run_benchmark([100], repeat=invalid)

    # ── 04 Neutralization ──────────────────────────────────────────
    # pyscg-0047: Use Allow Lists Over Deny Lists
    def test_search_rejects_non_list_data(self):
        """搜尋函式應拒絕非 list 輸入（allow-list: 只接受 list）"""
        invalid_inputs = [None, "string", 123, {"a": 1}, 3.14]
        for func, name in [(linear_search, "linear"),
                           (set_search, "set")]:
            for bad in invalid_inputs:
                with self.subTest(func=name, data=bad):
                    with self.assertRaises(TypeError):
                        func(bad, 5)

    def test_binary_search_rejects_non_list_data(self):
        """binary_search 應拒絕非 list 輸入"""
        for bad in [None, "string", 123]:
            with self.subTest(data=bad):
                with self.assertRaises(TypeError):
                    binary_search(bad, 5)


if __name__ == "__main__":
    unittest.main()
