""" Lựa chọn thuật toán
Dùng:
python solver.py <map.txt> <algo> [tuỳ chọn]

algo (thuật toán): bfs | dfs | dfs-path

tùy chọn:
    --w W           (wastar) trọng số heuristic, mặc định 1.5
    --limit L       (dls) giới hạn độ sâu
    --heuristic K   (multi) nearest | mst (mặc định mst)
    --seed S        (hill/sa/ga) hạt giống ngẫu nhiên
    --restart N     (hill) số lần restart, mặc định 20

"""
import argparse
import random
from gridworld import load_map, fuel_of_path
import search
# import optimize

def fmt_cells(cells):
    return ' '.join(f'({r},{c})' for (r, c) in cells)

def print_path(res, cost_label = None):
    label = cost_label or res.get('cost_label', 'COST')

    if res['path'] is None:
        print('PATH: NONE')
        print(f'{label}: -')
        print('STEPS: -')
        print(f"EXPANDED: {res.get('expended', res.get('generated_total', 0))}")
        
        if 'deliver' in res:
            print()

