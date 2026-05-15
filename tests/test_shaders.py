"""Tests for GLSL shader sources."""

from pathlib import Path

from src.shaders.loader import load_shader_sources


def test_shader_files_exist():
    shader_dir = Path(__file__).resolve().parents[1] / "src" / "shaders"
    assert (shader_dir / "vertex.glsl").is_file()
    assert (shader_dir / "fragment.glsl").is_file()


def test_load_shader_sources():
    vertex, fragment = load_shader_sources()
    assert "u_model" in vertex
    assert "u_projection" in vertex
    assert "a_position" in vertex
    assert "texture2D" in fragment
    assert "u_texture" in fragment


def test_shader_main_functions():
    vertex, fragment = load_shader_sources()
    assert "void main()" in vertex
    assert "void main()" in fragment
