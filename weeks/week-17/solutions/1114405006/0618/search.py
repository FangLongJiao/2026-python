"""Stage 2 — 三種搜尋函式

規格：
  1. linear_search(data: list, target) -> int
     找到回 index，找不到回 -1
  2. binary_search(data: list, target) -> int
     前提：data 必須已排序（升冪），未排序行為：直接搜尋不保證正確
     找到回 index，找不到回 -1
  3. set_search(data: list, target) -> bool
     回傳目標是否存在（True/False）

  共同要求：
  - 一律不可修改傳入的 data
  - 函式名、簽名不得改變
"""

from typing import List, Any


def linear_search(data: List[Any], target: Any) -> int:
    """線性搜尋：按順序逐一比對，找到回 index，找不到回 -1。"""
    if not isinstance(data, list):
        raise TypeError(f"data must be a list, got {type(data).__name__}")
    for i, val in enumerate(data):
        if val == target:
            return i
    return -1


def binary_search(data: List[Any], target: Any) -> int:
    """二分搜尋：前提 data 已按升冪排序，未排序行為未定義（直接搜尋不保證正確）。
    
    若 data 未排序，搜尋結果不保證正確。
    """
    if not isinstance(data, list):
        raise TypeError(f"data must be a list, got {type(data).__name__}")
    left, right = 0, len(data) - 1
    while left <= right:
        mid = (left + right) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def set_search(data: List[Any], target: Any) -> bool:
    """集合搜尋：轉為 set 後查詢，回傳 True/False。"""
    if not isinstance(data, list):
        raise TypeError(f"data must be a list, got {type(data).__name__}")
    return target in set(data)


if __name__ == "__main__":
    import doctest
    doctest.testmod()