"""Entry point: GLFW window, GLSL shaders, animated textured cube."""

from src.scene.app_window import CubeScene


def main():
    scene = CubeScene()
    scene.run()


if __name__ == "__main__":
    main()
