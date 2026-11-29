import os
import ctypes

gtk_path = r"C:\Program Files\GTK3-Runtime Win64\bin"

# add GTK to PATH
os.environ["PATH"] = gtk_path + os.pathsep + os.environ["PATH"]

# keep handler
dll_directory = os.add_dll_directory(gtk_path)

try:
    cairo = ctypes.CDLL(
        os.path.join(gtk_path, "libcairo-2.dll")
    )
    print("SUCCESS: Cairo DLL loaded!")

except OSError as error:
    print("FAILED:")
    print(error)