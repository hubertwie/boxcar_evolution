import math
import random
import config


class Terrain:
    def __init__(self, points, finish_x):
        self.points = points
        self.finish_x = finish_x


def make_terrain(seed=None):
    if seed is None:
        seed = config.TERRAIN_SEED
    rng = random.Random(seed)

    max_dy = config.TERRAIN_STEP_MAX * math.tan(math.radians(config.MAX_SLOPE_DEG))

    points = []
    x = 0
    y = config.GROUND_Y
    while x <= config.TERRAIN_LENGTH:
        points.append((x, y))
        if x >= config.FLAT_START:
            y = y + rng.uniform(-max_dy, max_dy)
            y = min(max(y, config.GROUND_Y - 150), config.GROUND_Y + 150)
        x = x + rng.uniform(config.TERRAIN_STEP_MIN, config.TERRAIN_STEP_MAX)

    finish_x = config.TERRAIN_LENGTH - config.FINISH_MARGIN
    return Terrain(points, finish_x)