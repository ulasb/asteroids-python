import pygame
import math
import random

def rotate_point(point, angle):
    """Rotates a point (x, y) around the origin by angle (degrees)."""
    rad = math.radians(angle)
    x, y = point
    rx = x * math.cos(rad) - y * math.sin(rad)
    ry = x * math.sin(rad) + y * math.cos(rad)
    return (rx, ry)

def transform_polygon(points, pos, angle):
    """Rotates and translates a list of points."""
    transformed = []
    for p in points:
        rp = rotate_point(p, angle)
        transformed.append((rp[0] + pos.x, rp[1] + pos.y))
    return transformed

def get_player_shape():
    """Returns the points for the player ship shape (centered at 0,0)."""
    # A simple triangle shape
    return [
        (15, 0),    # Tip
        (-10, 10),  # Back bottom
        (-5, 0),    # Inner back
        (-10, -10)  # Back top
    ]

def get_asteroid_shape(radius, num_points=10):
    """Generates an irregular asteroid shape."""
    points = []
    for i in range(num_points):
        angle = (i / num_points) * 360
        # Add some randomness to the radius
        r = radius * random.uniform(0.7, 1.2)
        rad = math.radians(angle)
        points.append((r * math.cos(rad), r * math.sin(rad)))
    return points
