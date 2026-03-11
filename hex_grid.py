# hex_grid.py

# six directions you can move in a hex grid, they have six neighbors, so we define the coordinate offsets
HEX_DIRECTIONS = [
    (1, 0),    # moves east
    (1, -1),   # moves northeast
    (0, -1),   # moves northwest
    (-1, 0),   # moves west
    (-1, 1),   # moves southwest
    (0, 1)     # moves southeast
]


class HexGrid:

    # class HexGrid represents a hexagonal grid environement
    # stores map size and which cells are obstacles.
    

    def __init__(self, width, height, obstacles=None):          # width and height define the size of the grid
        self.width = width
        self.height = height
        self.obstacles = set(obstacles) if obstacles else set()         # obstances are stored in a set for O(1) lookups

    def in_bounds(self, cell):
        
         # checks if a cell is inside the grid boundaries
        
        q, r = cell
        return 0 <= q < self.width and 0 <= r < self.height

    def passable(self, cell):
        
        # will return true if the cell is not an obstacle, false if it is an obstacle 
        
        return cell not in self.obstacles

    def neighbors(self, cell):
        
        # returns all valid neighboring cells that can be moved to from the current cell, a neighbor must be inside the grid and not blocked
        
        q, r = cell
        results = []

        for dq, dr in HEX_DIRECTIONS:   # checks each of the six possible directions to find neighbors
            neighbor = (q + dq, r + dr)

            # only include neighbors that are inside the grid and not blocked by obstacles

            if self.in_bounds(neighbor) and self.passable(neighbor): 
                results.append(neighbor)

        return results
