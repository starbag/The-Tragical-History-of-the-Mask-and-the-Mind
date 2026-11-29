import os
import ctypes

gtk_path = r"C:\Program Files\GTK3-Runtime Win64\bin"

dll_directory = os.add_dll_directory(gtk_path)

# Load Cairo before CairoSVG
ctypes.CDLL(os.path.join(gtk_path, "libcairo-2.dll"))

import cairosvg

print("CairoSVG works!")
print("Version:", cairosvg.__version__)