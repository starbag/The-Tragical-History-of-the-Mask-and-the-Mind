import os
import ctypes
import io
import pygame

# Cairo configuration (Windows)
GTK_PATH = r"C:\Program Files\GTK3-Runtime Win64\bin"

_dll_directory = os.add_dll_directory(GTK_PATH)

# Load native Cairo library BEFORE importing CairoSVG
ctypes.CDLL(os.path.join(GTK_PATH, "libcairo-2.dll"))

# Import CairoSVG only after Cairo is loaded
import cairosvg

def load_svg(path: str, size: tuple[int, int]) -> pygame.Surface:
    png_data = cairosvg.svg2png(
        url=path,
        output_width=size[0],
        output_height=size[1]
    )

    return pygame.image.load(
        io.BytesIO(png_data)
    ).convert_alpha()
