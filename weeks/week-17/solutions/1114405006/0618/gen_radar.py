"""生成雷達圖 assets/radar.png"""
import sys
sys.path.append('.')
from plot import create_radar

results = {
    "linear_search": {
        "time": 0.3,
        "memory": 1.0,
        "complexity": 0.9,
        "readability": 1.0,
    },
    "binary_search": {
        "time": 0.9,
        "memory": 1.0,
        "complexity": 0.5,
        "readability": 0.6,
    },
    "set_search": {
        "time": 1.0,
        "memory": 0.3,
        "complexity": 0.8,
        "readability": 0.7,
    },
}

output = "assets/radar.png"
create_radar(results, output)
print(f"雷達圖已產生：{output}")
