"""Generate a texture atlas for cube face mapping (Pillow)."""

import numpy as np
from PIL import Image

FACE_COLORS = [
    (220, 60, 60),
    (60, 180, 80),
    (60, 120, 220),
    (220, 180, 40),
    (180, 80, 200),
    (40, 200, 200),
]


def create_face_texture_array(size=256):
    """
    Build a 2D texture atlas: six colored tiles in a 3x2 grid (texture mapping bonus).

    Returns:
        uint8 array shaped (height, width, 4) suitable for gloo.Texture2D.
    """
    tile = size // 2
    atlas_w, atlas_h = tile * 3, tile * 2
    image = Image.new("RGBA", (atlas_w, atlas_h), (30, 30, 40, 255))
    pixels = image.load()

    for index, color in enumerate(FACE_COLORS):
        col = index % 3
        row = index // 3
        x0, y0 = col * tile, row * tile
        for y in range(y0, y0 + tile):
            for x in range(x0, x0 + tile):
                border = x == x0 or y == y0 or x == x0 + tile - 1 or y == y0 + tile - 1
                pixels[x, y] = (20, 20, 30, 255) if border else (*color, 255)

    return np.asarray(image, dtype=np.uint8)
