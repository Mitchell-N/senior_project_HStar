# hex_grid.py

HEX_DIRECTIONS = [
    (1, 0),    # east
    (1, -1),   # northeast
    (0, -1),   # northwest
    (-1, 0),   # west
    (-1, 1),   # southwest
    (0, 1)     # southeast
]


class HexGrid:
    """
    Represents a hexagonal grid using axial coordinates (q, r).
    Stores map size and obstacle locations.
    """

    def __init__(self, width, height, obstacles=None):
        self.width = width
        self.height = height
        self.obstacles = set(obstacles) if obstacles else set()

    def in_bounds(self, cell):
        """
        Check whether a cell is inside the grid boundaries.
        """
        q, r = cell
        return 0 <= q < self.width and 0 <= r < self.height

    def passable(self, cell):
        """
        Check whether a cell is not blocked by an obstacle.
        """
        return cell not in self.obstacles

    def neighbors(self, cell):
        """
        Return all valid neighboring hex cells.
        """
        q, r = cell
        results = []

        for dq, dr in HEX_DIRECTIONS:
            neighbor = (q + dq, r + dr)

            if self.in_bounds(neighbor) and self.passable(neighbor):
                results.append(neighbor)

        return results
