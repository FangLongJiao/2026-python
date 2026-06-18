"""Stage 2 — 搜尋正確性測試骨架

規格:search.py 的 linear_search / binary_search / set_search 必須
  1. 一律不可修改傳入的 data(測試要驗)
  2. 回傳型別「不一致」,共用測試時要小心:
        - linear_search(data, target) -> int   找到回 index,找不到回 -1
        - binary_search(data, target) -> int   找到回 index,找不到回 -1
        - set_search(data, target)    -> bool  回傳是否存在
  3. binary_search 的前提是 data 已已排序;收到未排序 data 的行為,
      自己定義並在 docstring 寫清楚,測試也要對得上你的定義

設計要求:三個函式共用同一組測試——用迴圈 + subTest,不要複製貼上三份。
  因為回傳型別不同,subTest 裡要把「找到/找不到」轉成可比較的共同判準
  (例:linear/binary 看 index 是否 >= 0,set 看 bool)——怎麼轉自己想。

待辦:
  1. 自己打提示詞跟 AI 討論,補齊測試——一般案例、edge case(空 list?重複值?
      目標不存在?)、「不可修改傳入 data」都要覆蓋;AI 給的齊不齊,自己驗收
  2. 跑 `python -m unittest` 確認全紅
  3. commit: "test: stage2 搜尋正確性測試"
  4. 寫 search.py,全綠後 commit: "feat: stage2 實作三種搜尋"
"""

import unittest
from copy import deepcopy

from search import linear_search, binary_search, set_search

# 三個搜尋函式都放進這個 list,每個測試用 subTest 跑一輪;
# 注意回傳型別不一致,subTest 內要先轉成共同判準再比較。
SEARCH_FUNCTIONS = [
    ("linear_search", linear_search, lambda r: r >= 0),
    ("binary_search", binary_search, lambda r: r >= 0),
    ("set_search", set_search, lambda r: r is True),
]


class TestSearchFunctions(unittest.TestCase):
    def test_found_cases(self):
        """測試找到目標的情況（一般 + edge case: 重複值）"""
        # 一般案例
        cases_found = [
            ([1, 2, 3, 4, 5], 3),           # 中間元素
            ([10, 20, 30], 10),              # 第一個元素
            ([10, 20, 30], 30),              # 最後一個元素
            ([5], 5),                        # 單元素 list
            ([1, 2, 2, 3, 4], 2),            # Edge case: 重複值，應返回第一個 index
        ]

        for data, target in cases_found:
            for name, func, is_found in SEARCH_FUNCTIONS:
                with self.subTest(func=name, data=data, target=target):
                    original = deepcopy(data)
                    result = func(data, target)
                    # 驗證找到
                    self.assertTrue(is_found(result), f"{name}: 找到 {target} 應返回 True/index>=0")
                    # 驗證不修改原 data
                    self.assertEqual(data, original, f"{name}: 不可修改傳入 data")

    def test_not_found_cases(self):
        """測試找不到目標的情況"""
        cases_not_found = [
            ([1, 2, 3, 4, 5], 6),            # 目標大於所有元素
            ([10, 20, 30], 5),               # 目標小於所有元素
            ([1, 3, 5, 7], 4),               # 目標在中間但不存在
            ([], 1),                         # Edge case: 空 list
        ]

        for data, target in cases_not_found:
            for name, func, is_found in SEARCH_FUNCTIONS:
                with self.subTest(func=name, data=data, target=target):
                    original = deepcopy(data)
                    result = func(data, target)
                    # 驗證找不到
                    self.assertFalse(is_found(result), f"{name}: 找不到 {target} 應返回 False/-1")
                    # 驗證不修改原 data
                    self.assertEqual(data, original, f"{name}: 不可修改傳入 data")

    def test_input_not_mutated(self):
        """專門測試不修改傳入的 data（包含排序前的 data）"""
        test_cases = [
            ([3, 1, 4, 1, 5], 4),
            ([9, 7, 5, 3, 1], 7),
            ([2, 2, 2], 2),
        ]

        for data, target in test_cases:
            for name, func, _ in SEARCH_FUNCTIONS:
                with self.subTest(func=name, data=data, target=target):
                    original = deepcopy(data)
                    func(data, target)
                    self.assertEqual(data, original, f"{name}: 函式不得修改傳入 data")


if __name__ == "__main__":
    unittest.main()
