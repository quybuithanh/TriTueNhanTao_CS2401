import heapq
from gridworld import manhattan

def _mst_cost(nodes):
    if len(nodes) <= 1:
        return 0
    in_tree = {nodes[0]}
    dist = {n: manhattan(nodes[0], n) for n in nodes[1:]}
    total = 0
    while len(in_tree) < len(nodes):
        nxt = min((n for n in dist if n not in in_tree), key=lambda n: dist[n])
        total += dist[nxt]
        in_tree.add(nxt)
        for n in dist:
            if n not in in_tree:
                d = manhattan(nxt, n)
                if d < dist[n]:
                    dist[n] = d
    return total

def _heuristic(pos, remaining_coords, goal, mode):
    targets = remaining_coords + [goal]
    nearest = min(manhattan(pos, t) for t in targets)
    if mode == 'nearest':
        return nearest
    # mode == 'mst'
    return nearest + _mst_cost(targets)

def astar_multi(grid, heuristic_mode='mst'):
    pkg_items = sorted(grid.packages.items())   # [('1', (r,c)), ('2', (r,c)), ...]
    pkg_keys = [k for k, _ in pkg_items]
    pkg_pos = [p for _, p in pkg_items]
    n = len(pkg_pos)
    full_mask = (1 << n) - 1

    start = grid.start
    goal = grid.goal

    def remaining_coords(mask):
        return [pkg_pos[i] for i in range(n) if not (mask & (1 << i))]

    def mask_after_entering(mask, cell):
        for i in range(n):
            if pkg_pos[i] == cell:
                mask |= (1 << i)
        return mask

    start_mask = mask_after_entering(0, start)  # nếu S trùng ô gói (hiếm khi xảy ra)
    start_state = (start, start_mask)

    g_score = {start_state: 0}
    parent = {start_state: None}
    closed = set()
    order = []

    open_heap = []
    h0 = _heuristic(start, remaining_coords(start_mask), goal, heuristic_mode)
    heapq.heappush(open_heap, (h0, 0, start, start_mask))

    goal_state = None
    expanded = 0

    while open_heap:
        f, gcost, pos, mask = heapq.heappop(open_heap)
        state = (pos, mask)
        if state in closed:
            continue
        if gcost > g_score.get(state, float('inf')):
            continue
        closed.add(state)
        expanded += 1
        order.append(pos)

        if mask == full_mask and pos == goal:
            goal_state = state
            break

        for nr, nc in grid.neighbors(pos):
            new_mask = mask_after_entering(mask, (nr, nc))
            new_state = ((nr, nc), new_mask)
            step_cost = grid.enter_cost(nr, nc)
            ng = gcost + step_cost

            if new_state in closed:
                continue
            if ng < g_score.get(new_state, float('inf')):
                g_score[new_state] = ng
                parent[new_state] = state
                h = _heuristic((nr, nc), remaining_coords(new_mask), goal, heuristic_mode)
                heapq.heappush(open_heap, (ng + h, ng, nr, nc) if False else (ng + h, ng, (nr, nc), new_mask))

    if goal_state is None:
        return {
            'path': None,
            'cost': None,
            'steps': 0,
            'expanded': expanded,
            'order': order,
            'cost_label': 'FUEL',
        }
    path = []
    cur = goal_state
    while cur is not None:
        path.append(cur[0])
        cur = parent[cur]
    path.reverse()
    deliver_order = []
    cur_mask = 0
    for pos in path:
        for i in range(n):
            if pkg_pos[i] == pos and not (cur_mask & (1 << i)):
                cur_mask |= (1 << i)
                deliver_order.append(pkg_keys[i])

    return {
        'path': path,
        'cost': g_score[goal_state],
        'steps': len(path) - 1,
        'expanded': expanded,
        'deliver': deliver_order,
        'order': order,
        'cost_label': 'FUEL',
    }