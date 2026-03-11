from hex_grid import HexGrid
from astar import a_star_search
from viz import visualize_hex_grid

def main():

    obstacles = {
        (3,3), (3,4), (3,5),
        (4,5), (5,5), (6,5),
        (6,4), (6,3)
    }

    grid = HexGrid(width=10, height=10, obstacles=obstacles)

    start = (1,1)
    goal = (8,8)

    path, cost, expanded = a_star_search(grid, start, goal)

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

    visualize_hex_grid(grid, start=start, goal=goal, path=path, size=1.0)

if __name__ == "__main__":
    main()
