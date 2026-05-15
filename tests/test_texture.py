"""Tests for texture atlas generation."""

import numpy as np

from src.textures.atlas import FACE_COLORS, create_face_texture_array


def test_texture_shape_and_dtype():
    tex = create_face_texture_array(size=192)
    assert tex.dtype == np.uint8
    assert tex.ndim == 3
    assert tex.shape[2] == 4


def test_texture_non_empty():
    tex = create_face_texture_array()
    assert tex.size > 0
    assert tex.max() > 0


def test_six_face_colors_defined():
    assert len(FACE_COLORS) == 6
