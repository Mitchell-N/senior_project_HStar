# visualize.py

import math
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def axial_to_pixel(q, r, size=1.0):
    """
    Convert axial hex coordinates (q, r) to 2D pixel coordinates.
    Using pointy-top hexagons.
    """
    x = size * math.sqrt(3) * (q + r / 2)
    y = size * 1.5 * r
    return x, y


def create_hexagon(center_x, center_y, size=1.0):
    """
    Create the 6 corner points of a pointy-top hexagon.
    """
    points = []

    for i in range(6):
        angle_deg = 60 * i - 30
        angle_rad = math.radians(angle_deg)
        x = center_x + size * math.cos(angle_rad)
        y = center_y + size * math.sin(angle_rad)
        points.append((x, y))

    return points


def draw_hex_cell(ax, q, r, size=1.0, facecolor="white", edgecolor="black", linewidth=1.0):
    """
    Draw a single hex cell at axial coordinate (q, r).
    """
    x, y = axial_to_pixel(q, r, size)
    hex_points = create_hexagon(x, y, size)
    hex_patch = Polygon(
        hex_points,
        closed=True,
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=linewidth
    )
    ax.add_patch(hex_patch)


def visualize_hex_grid(grid, start=None, goal=None, path=None, size=1.0):
    """
    Draw the full hex grid, obstacles, start/goal, and path.
    """
    fig, ax = plt.subplots(figsize=(10, 8))

    path_set = set(path) if path else set()

    for q in range(grid.width):
        for r in range(grid.height):
            cell = (q, r)

            if cell in grid.obstacles:
                color = "dimgray"
            elif cell == start:
                color = "limegreen"
            elif cell == goal:
                color = "tomato"
            elif cell in path_set:
                color = "gold"
            else:
                color = "white"

            draw_hex_cell(ax, q, r, size=size, facecolor=color)

            # Optional cell labels
            x, y = axial_to_pixel(q, r, size)
            ax.text(x, y, f"{q},{r}", ha="center", va="center", fontsize=7)

    # Draw path line through centers
    if path and len(path) > 1:
        xs = []
        ys = []

        for q, r in path:
            x, y = axial_to_pixel(q, r, size)
            xs.append(x)
            ys.append(y)

        ax.plot(xs, ys, linewidth=2)

    ax.set_aspect("equal")
    ax.axis("off")
    plt.title("Hex Grid Pathfinding Visualization")
    plt.tight_layout()
    plt.show()
