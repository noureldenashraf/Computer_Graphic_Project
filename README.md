# Computer Graphics Practical Project (2025–2026)

PyOpenGL + **Glumpy** project: a **textured cube** runs around a circular path using the **modern OpenGL** pipeline, **GLFW** backend, custom **GLSL** vertex/fragment shaders, **dynamic transforms**, **index-buffer** rendering, and **texture atlas** mapping.

## Requirements covered

| Requirement | Implementation |
|-------------|----------------|
| Window creation | `glumpy.app.Window` |
| GLFW backend | `app.use("glfw")` in `src/scene/app_window.py` |
| Vertex & fragment shaders | `src/shaders/vertex.glsl`, `fragment.glsl` |
| Transformations | `running_transform()` — orbit, bounce, rotation |
| Texture mapping (bonus) | 3×2 face atlas via Pillow → `gloo.Texture2D` |
| Index buffer (bonus) | `gloo.IndexBuffer`, `GL_TRIANGLES` draw |

## Prerequisites

- **Python 3.12** (required by Glumpy)
- Linux: OpenGL drivers and `libgl` / Mesa installed

## Setup

```bash
cd /path/to/pr
python3.12 -m venv .venv312
source .venv312/bin/activate
pip install -U pip wheel
pip install -r requirements-dev.txt
```

## Run

```bash
source .venv312/bin/activate
python -m src.main
```

You should see a colored cube orbiting the scene with a slight bounce and tumble. Close the window to exit.

## Tests

```bash
source .venv312/bin/activate
pytest -v
```

Tests cover mesh data, shader sources, transform math, and texture generation (no display required).

## Project layout

```
src/
  main.py                 # Entry point
  geometry/cube.py        # Indexed cube mesh
  shaders/                # GLSL sources + loader
  textures/atlas.py       # Pillow texture atlas
  scene/
    app_window.py         # GLFW window & render loop
    transforms.py         # Running cube animation
tests/                    # pytest suite
```

## Submission notes

For the course document (`CG_practical_project_<YourName>_<StudentID>`):

1. Paste the full source from `src/` and list dependencies from `requirements.txt`.
2. Add screenshots or a short screen recording of `python -m src.main`.
3. Mention bonus features: index buffer + per-face texture atlas mapping.

## Dependencies (course list)

- wheel, pillow, numpy==1.26.0, PyOpenGL, glumpy, glfw
