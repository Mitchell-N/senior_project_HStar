# astar.py

import heapq


def hex_distance(a, b):
    """
    Compute the distance between two hex cells in axial coordinates.

    Convert axial coordinates to cube-distance style formula:
    distance = (|dq| + |dr| + |dq + dr|) / 2
    """
    q1, r1 = a
    q2, r2 = b

    return (abs(q1 - q2) + abs(r1 - r2) + abs((q1 + r1) - (q2 + r2))) // 2


def reconstruct_path(came_from, start, goal):
    """
    Rebuild the final path from goal back to start.
    """
    current = goal
    path = [current]

    while current != start:
        current = came_from[current]
        path.append(current)

    path.reverse()
    return path


def a_star_search(grid, start, goal):
    """
    Standard A* search on a hex grid.
    Returns the path, total path cost, and number of expanded nodes.
    """
    frontier = []
    heapq.heappush(frontier, (0, start))

    came_from = {}
    cost_so_far = {start: 0}
    expanded_nodes = 0

    while frontier:
        _, current = heapq.heappop(frontier)
        expanded_nodes += 1

        if current == goal:
            path = reconstruct_path(came_from, start, goal)
            return path, cost_so_far[goal], expanded_nodes

        for neighbor in grid.neighbors(current):
            new_cost = cost_so_far[current] + 1  # each hex move costs 1 for now

            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + hex_distance(neighbor, goal)
                heapq.heappush(frontier, (priority, neighbor))
                came_from[neighbor] = current

    return None, float("inf"), expanded_nodes
