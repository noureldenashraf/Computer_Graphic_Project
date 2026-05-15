"""Dynamic model transforms — cube runs on a circular path."""

import math

import numpy as np
from glumpy import glm


def running_transform(time, radius=2.2, height=0.0, speed=1.4):
    """
    Place and orient the cube as it runs around the origin on the XZ plane.

    Args:
        time: Elapsed seconds (animation clock).
        radius: Orbit radius.
        height: Base height; a small bounce is added from time.
        speed: Angular speed in radians per second.

    Returns:
        4x4 model matrix (float32).
    """
    angle = speed * time
    x = radius * math.cos(angle)
    z = radius * math.sin(angle)
    bounce = 0.25 * abs(math.sin(3.0 * time))
    y = height + bounce

    model = np.eye(4, dtype=np.float32)
    glm.translate(model, x, y, z)

    # Face direction of travel and tumble while running.
    heading = math.degrees(angle) + 90.0
    glm.rotate(model, heading, 0.0, 1.0, 0.0)
    glm.rotate(model, 25.0 * math.sin(2.0 * time), 1.0, 0.0, 0.0)
    glm.rotate(model, 35.0 * time, 0.0, 0.0, 1.0)

    return model
