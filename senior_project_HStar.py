from hex_grid import HexGrid # importing grid environment
from astar import a_star_search # import A*
from viz import visualize_hex_grid # import visualization tool

def main():
                                # randomly chosen obstacles defined on the map layout
    obstacles = {
        (1,4), (3,4), (3,5),
        (4,5), (5,5), (6,5),
        (6,4), (6,3)
    }

    grid = HexGrid(width=10, height=10, obstacles=obstacles) # creating 10x10 grid with specified obstacles

    start = (1,1)  # defining start and goal cells, just chose easy one for now
    goal = (8,8)

    path, cost, expanded = a_star_search(grid, start, goal)  # runing A* search to find path from start to goal

    print("Start:", start)
    print("Goal:", goal)

    if path:
        print("\nPath:")
        for p in path:
            print(p)

        print("\nCost:", cost)
        print("Expanded nodes:", expanded)

    else:
        print("No path found")

    visualize_hex_grid(grid, start=start, goal=goal, path=path, size=1.0) # shows the visualization of the grid, obstacles, start, goal, and the path found by A*
    
if __name__ == "__main__":
    main()
