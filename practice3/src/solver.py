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
from gridworld import load_map, fuel_of_path, visualize
import level1
import level2
import level3
import level4
import level5
import level6

def fmt_cells(cells):
    return ' '.join(f'({r},{c})' for (r, c) in cells)

def print_path_result(res, cost_label = None):
    label = cost_label or res.get('cost_label', 'COST')

    if res['path'] is None:
        print('PATH: NONE')
        print(f'{label}: -')
        print('STEPS: -')
        print(f"EXPANDED: {res.get('expanded', res.get('generated_total', 0))}")
        print("ORDER:", fmt_cells(res.get("order", [])))
        return 

    print('PATH: ', fmt_cells(res['path']))
    if label != "STEPS":
        print(f"{label}: {res['cost']}")

    print(f"STEPS: {res['steps']}")
    print(f"EXPANDED: {res.get('expanded', res.get('generated_total', 0))}")   

    if 'deliver' in res:
        print('DELIVER:', ' '.join(res['deliver']))    

    print("ORDER:", fmt_cells(res.get("order", [])))

def print_dfs_result(res):
    print("REACHABLE:", res["reachable"])
    print("GOAL:", "YES" if res["goal_reachable"] else "NO")
    print("ORDER:", fmt_cells(res["order"]))

def run(grid, algo, args):

    if algo == "bfs":
        return level1.bfs(grid)
    elif algo == "dfs":
        return level1.dfs(grid)
    elif algo == "dls":
        return level2.dls(grid, args.limit)
    elif algo == "ids":
        return level2.ids(grid)
    elif algo == "ucs":
        return level2.ucs(grid)
    elif algo == "greedy":
        return level3.greedy(grid)
    elif algo == "astar":
        return level3.astar(grid)
    elif algo == "multi":
        return level4.astar_multi(grid, heuristic_mode=args.heuristic)

    raise SystemExit("f'Algo khong hop le: {algo}'")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mapfile')
    ap.add_argument('algo')
    ap.add_argument('--w', type=float, default=1.5)
    ap.add_argument('--limit', type=int, default=10)
    ap.add_argument('--heuristic', default='mst', choices=['nearest', 'mst'])
    ap.add_argument('--seed', type=int, default=2083)
    ap.add_argument('--restart', type=int, default=20)
    args = ap.parse_args()

    grid = load_map(args.mapfile)
    res = run(grid, args.algo, args)
    if args.algo == "dfs":
        print_dfs_result(res)
    elif args.algo == "compare":
        print("===== BFS =====")
        print_path_result(res["bfs"])
        print("BFS FUEL:", fuel_of_path(grid, res["bfs"]["path"]))
        print()
        print("===== UCS =====")
        print_path_result(res["ucs"])
        print("\nGiải thích:")
        print("- BFS tối ưu số bước nên không quan tâm chi phí địa hình.")
        print("- UCS tối ưu tổng nhiên liệu.")
        print("- Đường BFS ngắn hơn nhưng tốn nhiều nhiên liệu hơn.")
    else:
        print_path_result(res)
        if args.algo in ["greedy", "astar"]:
            visualize(grid, res["path"], res["order"])

if __name__ == '__main__':
    main()