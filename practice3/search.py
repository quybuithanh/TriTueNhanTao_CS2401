import heapq
from collections import deque
from gridworld import manhattan, reconstruct, fuel_of_path

# L1 : BFS
def bfs(grid):
    start, goal = grid.start, grid.goal
    frontier = deque([start])
    parent = { start: None }
    older = []

    while frontier:
        cur = frontier.popleft()
        older.append(cur)

        if cur == goal:
            path = reconstruct(parent, cur)

            return {
                'path': path,
                'cost': len(path) - 1,
                'steps': len(path) - 1,
                'expanded': len(older),
                'older': older,
                'cost_label': 'STEPS'
            }
        
        for nb in grid.neighbors(cur):
            if nb not in parent:
                parent[nb] = cur
                frontier.append(nb)

    return {
        'path': None,
        'cost': None,
        'steps': None,
        'expanded': len(older),
        'older': older,
        'cost_label': 'STEPS'
    }
        
if __name__ == '__main__':
    from gridworld import load_map
    g = load_map('D:\TriTueNhanTao_CS2401\practice3\my-robot\\testcases\map_M1.txt')
    r = bfs(g)
    print('BFS step = ', r['steps'], 'path = ', r['path'])


