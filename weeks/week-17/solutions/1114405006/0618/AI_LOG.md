# AI_LOG.md — Stage 3 加速實驗紀錄

## Stage 1 — timeit 裝飾器

| AI 反問我什麼 | 我怎麼回答 |
|--------------|-----------|
| function signature & return type | def timeit(func, repeat=3)，回傳函式物件 |
| input range / boundary conditions | repeat >= 1 |
| exception behavior | repeat < 1 → raise ValueError |
| edge-case list | repeat=0 邊界 |
| acceptance criteria | 通過所有 6 個 spec 點 |

## Stage 2 — 搜尋正確性測試

| AI 反問我什麼 | 我怎麼回答 |
|--------------|-----------|
| function signatures | linear_search(data, target) -> int; binary_search(data, target) -> int; set_search(data, target) -> bool |
| not found behavior | linear/binary 回 -1; set 回 False |
| binary unsorted handling | docstring 寫清楚，行為自定義 |
| data type | 只支援 list |
| exception handling | ValueError |
| edge case | 重複值 |
| acceptance | 全部 4 點規格 + edge cases |

## Stage 3 — 加速實驗 + AI Blocker

| AI 反問我什麼 | 我怎麼回答 |
|--------------|-----------|
| benchmark scope | benchmark.py 效能測試框架 |
| benchmark features | 支援多種 n 值批次測試 |
| edge case | 極大 n (100000+) |
| acceptance | benchmark 跑通 + results.json 產生 |
| 排名預測 | 1. set 2. binary 3. linear |
| 交叉點猜測 | n ≈ 10000 |

### AI Blocker — 「binary 一定比 linear 快」是錯的

**AI 的常見說法：** binary search 是 O(log n)，linear search 是 O(n)，所以 binary 一定比 linear 快。

**實際數據反駁：**

| n | linear | sort+binary | 誰快 |
|---|--------|-------------|------|
| 10 | 1.10 µs | 1.73 µs | linear |
| 100 | 1.47 µs | 5.43 µs | linear |
| 1000 | 15.8 µs | 64.9 µs | linear |
| 10000 | 237 µs | 844 µs | linear |
| 500000 | 38.2 ms | 99.8 ms | linear |

**結論：在所有測試範圍（n=10 ~ 500000）中，sort+binary 都比 linear 慢。**

**為什麼？**
1. **排序成本 O(n log n)** 遠高於一次線性搜尋 O(n)，在只查一次時 sorting 是瓶頸
2. **小 n 時** 函式調用 overhead 差異不大
3. binary 真正佔優勢是在 **多次查詢**已排序資料時（sort 一次 O(n log n)，後續查詢 O(log n)）
4. 如果資料**本身已排序**，binary 則快於 linear（無排序成本）

**適用條件判斷：**
- ✅ 資料已排序 + 多次查詢 → binary 勝
- ✅ 資料未排序 + 只查一次 → linear 勝
- ✅ 資料未排序 + 多次查詢 → sort 一次 + binary 多次 → 大 n 時 binary 勝

## Stage 4 — 雷達圖

| AI 反問我什麼 | 我怎麼回答 |
|--------------|-----------|
| function signature | create_radar(results: dict, output: str) |
| dimensions | 時間 + 記憶體 + 複雜度 + 可讀性 |
| edge case | assets/ 目錄不存在時自動建立 |
| bounds | 至少 3 種方法資料 |
| exception | ValueError + ImportError 處理 |
| acceptance | PNG 確實產生且非空檔 |

## Stage 5 — 安全性自掃

| AI 反問我什麼 | 我怎麼回答 |
|--------------|-----------|
| OpenSSF 條目選擇 | Exception Handling (05) + Numbers (03) + Neutralization (04) |
| 目標檔案 | timing.py + search.py + benchmark.py |
| Edge case | None input + empty input + boundary |
| acceptance | 測試紅燈 → 修 code 綠燈 → commit |

### 適用條目（3 條）
| 條目 | CWE | 測試 | 修復檔案 |
|------|-----|------|---------|
| pyscg-0018 Validate Numeric Data | CWE-754 | timeit repeat must be int | timing.py |
| pyscg-0004 Integer Loop Counters | CWE-197 | benchmark repeat must be int | benchmark.py |
| pyscg-0047 Allow Lists Over Deny Lists | CWE-184 | search rejects non-list data | search.py（allow-list: only list） |

### 不適用條目（理由）
- **pyscg-0008 Prevent Format String Injection**: 本專案無使用者輸入字串格式化
- **pyscg-0009 Prevent OS Command Injection**: 本專案無系統命令執行
- **pyscg-0010 Prevent SQL Injection**: 本專案無資料庫操作
