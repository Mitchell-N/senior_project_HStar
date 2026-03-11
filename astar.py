# astar.py

import heapq


def hex_distance(a, b):
    
    # hex_distance calculates the distance between two hex cells using axial coordinates. It uses the formula distance = (|q1 - q2| + |r1 - r2| + |(q1 + r1) - (q2 + r2)|) / 2
    # which accounts for the hexagonal layout and gives the correct number of steps needed to move from one cell to another.

    q1, r1 = a
    q2, r2 = b

    return (abs(q1 - q2) + abs(r1 - r2) + abs((q1 + r1) - (q2 + r2))) // 2


def reconstruct_path(came_from, start, goal):
    
    # once A* finds the goal, we track backwards through the came_from dictionary to rebuild the final path

    current = goal
    path = [current]

    while current != start:
        current = came_from[current]
        path.append(current)

    path.reverse()
    return path


def a_star_search(grid, start, goal):
  
    # this is a classical A* search algorithm, it returns the path, the total path cost, and number of expanded nodes
    # it uses a priority queue (min-heap) to always expand the node with the lowest f(n) = g(n) + h(n) value, where g(n) is the cost from the start to the current node
    # and h(n) is the heuristic estimate of the cost from the current node to the goal (in this case, we use hex_distance as our heuristic).


    # priority queue 
    frontier = []
    heapq.heappush(frontier, (0, start))

    came_from = {} # stores where node came from
    cost_so_far = {start: 0} # g(n) cost from start to current node
    expanded_nodes = 0 # counter for # of nodes explanded

    while frontier:  # grabs node with lowest priority
        _, current = heapq.heappop(frontier) 
        expanded_nodes += 1

        if current == goal:  # if we reached the goal, reconstruct the path and return results
            path = reconstruct_path(came_from, start, goal)
            return path, cost_so_far[goal], expanded_nodes

        for neighbor in grid.neighbors(current): # explore neighbors
            new_cost = cost_so_far[current] + 1  # each hex move costs 1 for now

            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:  # if neighbor hasn't been visited or we found a cheaper path to it
                cost_so_far[neighbor] = new_cost
                priority = new_cost + hex_distance(neighbor, goal) # priority is cost so far + heuristic estimate to goal
                heapq.heappush(frontier, (priority, neighbor))
                came_from[neighbor] = current

    return None, float("inf"), expanded_nodes  # if goal was never found
