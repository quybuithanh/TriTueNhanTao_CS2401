import os
import random
from collections import deque

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  
TESTCASES_DIR = os.path.join(BASE_DIR, '..', 'my-robot', 'testcases')

SEED = 2038
TERRAIN_CHOICES = ['.', ',', '^', '~']
TERRAIN_WEIGHTS = [55, 20, 15, 10]

MAP_CONFIGS = [
    {'name': 'map_R1.txt', 'rows': 6, 'cols': 6, 'wall_prob': 0.15, 'packages': 2},
    {'name': 'map_R2.txt', 'rows': 8, 'cols': 8, 'wall_prob': 0.15, 'packages': 3},
]

def gen_grid(rng, rows, cols, wall_prob, n_packages):
    while True:
        grid = [
            [rng.choices(TERRAIN_CHOICES, TERRAIN_WEIGHTS)[0] for _ in range(cols)]
            for _ in range(rows)
        ]
        for r in range(rows):
            for c in range(cols):
                if rng.random() < wall_prob:
                    grid[r][c] = '#'

        cells = [(r, c) for r in range(rows) for c in range(cols)]
        rng.shuffle(cells)

        if len(cells) < 2 + n_packages:
            raise ValueError("Bản đồ quá nhỏ so với số gói yêu cầu")

        s = cells[0]
        g = cells[1]
        pkgs = cells[2:2 + n_packages]

        grid[s[0]][s[1]] = 'S'
        grid[g[0]][g[1]] = 'G'
        for i, (r, c) in enumerate(pkgs, start=1):
            grid[r][c] = str(i)

        if _reachable(grid, s, g, pkgs):
            return grid

def _reachable(grid, start, goal, pkgs):
    rows, cols = len(grid), len(grid[0])

    def bfs_from(src):
        seen = {src}
        q = deque([src])
        while q:
            r, c = q.popleft()
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr,nc) not in seen and grid[nr][nc] != '#':
                    seen.add((nr,nc))
                    q.append((nr,nc))
        return seen

    reach = bfs_from(start)
    if goal not in reach:
        return False
    return all(p in reach for p in pkgs)

def write_map(grid, path):
    rows, cols = len(grid), len(grid[0])
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f"{rows} {cols}\n")
        for row in grid:
            f.write(' '.join(row) + '\n')

def main():
    rng = random.Random(SEED)
    os.makedirs(TESTCASES_DIR, exist_ok=True)

    for cfg in MAP_CONFIGS:
        grid = gen_grid(rng, cfg['rows'], cfg['cols'], cfg['wall_prob'], cfg['packages'])
        out_path = os.path.join(TESTCASES_DIR, cfg['name'])
        write_map(grid, out_path)
        print(f"Đã sinh {out_path} (seed gốc = {SEED})")

if __name__ == '__main__':
    main()