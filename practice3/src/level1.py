from collections import deque
from gridworld import reconstruct

# L1 : BFS
def bfs(grid):
    start, goal = grid.start, grid.goal
    frontier = deque([start])
    parent = { start: None }
    order = []

    while frontier:
        cur = frontier.popleft()
        order.append(cur)

        if cur == goal:
            path = reconstruct(parent, cur)

            return {
                'path': path,
                'cost': len(path) - 1,
                'steps': len(path) - 1,
                'expanded': len(order),
                'order': order,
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
        'expanded': len(order),
        'order': order,
        'cost_label': 'STEPS'
    }

# L1: DFS
def dfs(grid):
    start = grid.start

    stack = [start]
    visited = {start}
    order = []

    while stack:
        cur = stack.pop()
        order.append(cur)

        for nb in reversed(list(grid.neighbors(cur))):
            if nb not in visited:
                visited.add(nb)
                stack.append(nb)

    return {
        "reachable": len(visited),
        "goal_reachable": grid.goal in visited,
        "order": order
    }

# L1: DLS, IDS
def dls(grid, limit):
    start, goal = grid.start, grid.goal
    parent = {start: None}
    generated = 1
    cutoff = False

    def dfs(node, depth):
        nonlocal generated, cutoff
        if node == goal:
            return node
        if depth == limit:
            cutoff = True
            return None
        for nb in grid.neighbors(node):
            if nb not in parent:
                parent[nb] = node
                generated += 1
                result = dfs(nb, depth + 1)
                if result is not None:
                    return result
        return None
    found = dfs(start, 0)
    if found is not None:
        path = reconstruct(parent, found)
        return {
            "status": "FOUND",
            "path": path,
            "cost": len(path) - 1,
            "steps": len(path) - 1,
            "generated_total": generated,
            "cost_label": "STEPS"
        }
    if cutoff:
        return {
            "status": "CUTOFF",
            "path": None,
            "cost": None,
            "steps": None,
            "generated_total": generated,
            "cost_label": "STEPS"
        }
    return {
        "status": "FAILURE",
        "path": None,
        "cost": None,
        "steps": None,
        "generated_total": generated,
        "cost_label": "STEPS"
    }

def ids(grid):   
    total_generated = 0
    max_depth = grid.R * grid.C
    for limit in range(max_depth + 1):
        res = dls(grid, limit)
        total_generated += res["generated_total"]
        if res["status"] == "FOUND":
            res["generated_total"] = total_generated
            res["cost"] = limit
            res["cost_label"] = "LIMIT"
            res["limit"] = limit
            return res                                                                      
        if res["status"] == "FAILURE":
            break
    return {
        "status": "FAILURE",
        "path": None,
        "cost": None,
        "steps": None,
        "generated_total": total_generated,
        "cost_label": "STEPS"
    }   