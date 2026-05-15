"""Tests for indexed cube mesh data (no OpenGL context required)."""

import numpy as np

from src.geometry.cube import cube_mesh_data


def test_vertex_and_index_counts():
    vertices, indices = cube_mesh_data()
    assert len(vertices) == 24
    assert len(indices) == 36


def test_position_bounds():
    vertices, _ = cube_mesh_data()
    positions = vertices["a_position"]
    assert positions.min() >= -1.0
    assert positions.max() <= 1.0


def test_normals_are_unit_length():
    vertices, _ = cube_mesh_data()
    for normal in vertices["a_normal"]:
        length = np.linalg.norm(normal)
        assert np.isclose(length, 1.0, atol=1e-5)


def test_texcoords_inside_atlas():
    vertices, _ = cube_mesh_data()
    uv = vertices["a_texcoord"]
    assert uv.min() >= 0.0
    assert uv.max() <= 1.0


def test_indices_dtype():
    _, indices = cube_mesh_data()
    assert indices.dtype == np.uint32
