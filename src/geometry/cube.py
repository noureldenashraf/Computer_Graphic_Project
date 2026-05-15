"""Indexed cube mesh with positions, normals, and texture coordinates."""

import numpy as np
from glumpy import gloo

VERTEX_DTYPE = [
    ("a_position", np.float32, 3),
    ("a_texcoord", np.float32, 2),
    ("a_normal", np.float32, 3),
]


def cube_mesh_data():
    """
    Build raw numpy mesh for a unit cube (24 vertices, 36 indices).

    Returns:
        vertices: structured array with position, texcoord, normal.
        indices: uint32 index array for GL_TRIANGLES.
    """
    itype = np.uint32

    positions = np.array(
        [
            [1, 1, 1],
            [-1, 1, 1],
            [-1, -1, 1],
            [1, -1, 1],
            [1, -1, -1],
            [1, 1, -1],
            [-1, 1, -1],
            [-1, -1, -1],
        ],
        dtype=float,
    )
    normals = np.array(
        [
            [0, 0, 1],
            [1, 0, 0],
            [0, 1, 0],
            [-1, 0, 0],
            [0, -1, 0],
            [0, 0, -1],
        ],
        dtype=float,
    )
    corner_uv = np.array([[0, 0], [0, 1], [1, 1], [1, 0]], dtype=float)

    face_positions = [0, 1, 2, 3, 0, 3, 4, 5, 0, 5, 6, 1, 1, 6, 7, 2, 7, 4, 3, 2, 4, 7, 6, 5]
    face_normals = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [5] * 4

    vertices = np.zeros(24, VERTEX_DTYPE)
    vertices["a_position"] = positions[face_positions]
    vertices["a_normal"] = normals[face_normals]

    for face in range(6):
        u0 = (face % 3) / 3.0
        v0 = (face // 3) * 0.5
        scaled = corner_uv * np.array([1.0 / 3.0, 0.5]) + np.array([u0, v0])
        vertices["a_texcoord"][face * 4 : face * 4 + 4] = scaled

    triangle_pattern = np.array([0, 1, 2, 0, 2, 3], dtype=itype)
    indices = np.resize(triangle_pattern, 6 * 6)
    indices += np.repeat(4 * np.arange(6, dtype=itype), 6)
    return vertices, indices


def build_textured_cube():
    """Wrap mesh data as gloo vertex and index buffers."""
    vertices, indices = cube_mesh_data()
    return vertices.view(gloo.VertexBuffer), indices.view(gloo.IndexBuffer)
