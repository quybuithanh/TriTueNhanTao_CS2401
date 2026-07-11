import heapq
from gridworld import reconstruct

# L2: UCS
def ucs(grid):
    start, goal = grid.start, grid.goal
    pq = [(0, start)]
    dist = {start: 0}
    parent = {start: None}
    expanded = 0
    order = []
    while pq:
        cost, cur = heapq.heappop(pq)
        if cost > dist[cur]:
            continue
        expanded += 1
        order.append(cur)
        if cur == goal:
            path = reconstruct(parent, cur)
            return {
                "path": path,
                "cost": cost,
                "steps": len(path) - 1,
                "expanded": expanded,
                "order": order,
                "cost_label": "COST"
            }
        for nb in grid.neighbors(cur):
            r, c = nb
            new_cost = cost + grid.enter_cost(r, c)
            if nb not in dist or new_cost < dist[nb]:
                dist[nb] = new_cost
                parent[nb] = cur
                heapq.heappush(pq, (new_cost, nb))
    return {
        "path": None,
        "cost": None,
        "steps": None,
        "expanded": expanded,
        "order": order,
        "cost_label": "COST"
    }