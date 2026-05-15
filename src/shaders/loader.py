"""Load GLSL shader sources from disk."""

from pathlib import Path

SHADER_DIR = Path(__file__).resolve().parent


def load_shader_sources():
    vertex = (SHADER_DIR / "vertex.glsl").read_text(encoding="utf-8")
    fragment = (SHADER_DIR / "fragment.glsl").read_text(encoding="utf-8")
    return vertex, fragment
