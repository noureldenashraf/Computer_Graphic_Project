"""GLFW-backed glumpy window and render loop."""

import numpy as np
from glumpy import app, gl, glm, gloo

from src.geometry.cube import build_textured_cube
from src.scene.transforms import running_transform
from src.shaders.loader import load_shader_sources
from src.textures.atlas import create_face_texture_array


class CubeScene:
    """Textured cube running around a simple 3D scenery."""

    def __init__(self, width=960, height=720, title="CG Practical — Running Cube"):
        app.use("glfw")
        self._elapsed = 0.0
        self.window = app.Window(width=width, height=height, title=title, color=(0.12, 0.14, 0.18, 1.0))

        vertex_src, fragment_src = load_shader_sources()
        vertices, indices = build_textured_cube()
        self.indices = indices
        self.program = gloo.Program(vertex_src, fragment_src)
        self.program.bind(vertices)

        texture_data = create_face_texture_array()
        self.program["u_texture"] = texture_data
        self.program["u_light_dir"] = (0.4, 0.8, 0.3)
        self.program["u_model"] = np.eye(4, dtype=np.float32)
        self.program["u_view"] = glm.translation(0.0, 1.5, -8.0)
        self.program["u_projection"] = glm.perspective(45.0, width / float(height), 0.5, 100.0)

        self._wire_events()

    def _wire_events(self):
        @self.window.event
        def on_init():
            gl.glEnable(gl.GL_DEPTH_TEST)
            gl.glEnable(gl.GL_CULL_FACE)

        @self.window.event
        def on_resize(width, height):
            gl.glViewport(0, 0, width, height)
            self.program["u_projection"] = glm.perspective(45.0, width / float(height), 0.5, 100.0)

        @self.window.event
        def on_draw(dt):
            self._elapsed += dt
            self.window.clear()
            self.program["u_model"] = running_transform(self._elapsed)
            self.program.draw(gl.GL_TRIANGLES, self.indices)

    def run(self):
        app.run(framerate=60)
