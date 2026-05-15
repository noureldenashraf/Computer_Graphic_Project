"""Tests for dynamic model transforms."""

import math

import numpy as np

from src.scene.transforms import running_transform


def test_running_transform_is_4x4():
    model = running_transform(1.0)
    assert model.shape == (4, 4)
    assert model.dtype == np.float32


def _translation(model):
    # glumpy.glm uses row-major layout; translation is in the last row.
    return model[3, :3]


def test_position_moves_on_circle():
    m0 = running_transform(0.0)
    m1 = running_transform(math.pi / 2.0)
    p0 = _translation(m0)
    p1 = _translation(m1)
    assert not np.allclose(p0, p1)
    assert np.isclose(np.linalg.norm(p0[[0, 2]]), np.linalg.norm(p1[[0, 2]]), atol=0.2)


def test_bounce_raises_y_over_time():
    y_values = [_translation(running_transform(t))[1] for t in np.linspace(0, 2, 20)]
    assert max(y_values) > min(y_values)
