"""Stage 1 — @timeit 裝飾器

timeit 裝飾器實現 spec 要求：
  1. 不改變被裝飾函式的回傳值
  2. 用 functools.wraps 保留 __name__ / __doc__
  3. 每次呼叫實際跑 repeat 次(預設 3),把每次耗時(float 秒)append 進 f.records
  4. f.last_elapsed = 本次 repeat 的平均耗時
  5. 裝飾器內不准 print
  6. repeat < 1 → raise ValueError(用 raise,不准 assert)
"""

import functools
import time


def timeit(func=None, *, repeat=3):
    """Decorator that times function execution.
    
    Args:
        func: The function to decorate
        repeat: Number of times to repeat the timing (default: 3)
        
    Returns:
        Decorated function with timing capabilities
    """
    if not isinstance(repeat, int):
        raise TypeError(f"repeat must be an integer, got {type(repeat).__name__}")
    if repeat < 1:
        raise ValueError(f"repeat must be >= 1, got {repeat}")
    
    if func is None:
        return lambda f: timeit(f, repeat=repeat)
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        records = []
        for _ in range(repeat):
            start_time = time.perf_counter()
            result = func(*args, **kwargs)
            end_time = time.perf_counter()
            elapsed = end_time - start_time
            records.append(elapsed)
        
        wrapper.records = records
        wrapper.last_elapsed = sum(records) / len(records) if records else 0.0
        return result
    
    return wrapper


if __name__ == "__main__":
    import doctest
    doctest.testmod()