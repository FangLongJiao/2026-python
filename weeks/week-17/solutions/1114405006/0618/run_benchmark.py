"""Stage 3 — 效能實測腳本：含排序成本的交叉點"""
import sys
import time
import random
import json

sys.path.append('.')
from search import linear_search, binary_search

def measure_sort_then_search(n, repeat=3):
    """測量排序+二分搜尋 vs 線性搜尋的交叉點"""
    times_linear = []
    times_sort_binary = []
    
    for _ in range(repeat):
        data = list(range(n))
        random.shuffle(data)
        target = n // 2
        
        # linear
        start = time.perf_counter()
        linear_search(data, target)
        times_linear.append(time.perf_counter() - start)
        
        # sort + binary
        start = time.perf_counter()
        sorted_data = sorted(data)
        binary_search(sorted_data, target)
        times_sort_binary.append(time.perf_counter() - start)
    
    return sum(times_linear) / repeat, sum(times_sort_binary) / repeat

print('n, linear, sort+binary, ratio(binary/linear)')
print('-' * 60)

results = []

for n in [10, 50, 100, 500, 1000, 5000, 10000, 50000, 100000, 500000]:
    t_lin, t_sb = measure_sort_then_search(n, repeat=3)
    ratio = t_sb / t_lin if t_lin > 0 else float('inf')
    results.append({'n': n, 'linear': t_lin, 'sort_binary': t_sb, 'ratio': ratio})
    faster = 'binary' if t_sb < t_lin else 'linear'
    print(f"{n:>6d}, {t_lin:.10f}, {t_sb:.10f}, {ratio:.4f} ({faster})")

# 找交叉點
print('\n' + '=' * 60)
for r in results:
    if r['sort_binary'] < r['linear']:
        print(f"交叉點：n ≈ {r['n']} 時 sort+binary ({r['sort_binary']:.8f}) 開始快於 linear ({r['linear']:.8f})")
        break
else:
    print("所有測試中 binary 含排序成本均未快於 linear")

with open('results.json', 'w') as f:
    json.dump(results, f, indent=2)
print('results.json 已寫入')
