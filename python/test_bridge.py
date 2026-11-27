import ctypes
from pathlib import Path

# Resolve path to build/libturret_core.so relative to this script
lib_path = Path(__file__).resolve().parent.parent / "build" / "libturret_core.so"
lib = ctypes.CDLL(str(lib_path))

# Declare C function signatures explicitly
lib.hello.argtypes = []
lib.hello.restype = None

lib.add.argtypes = [ctypes.c_double, ctypes.c_double]
lib.add.restype = ctypes.c_double

# Call C++ functions from Python
lib.hello()
result = lib.add(3.5, 4.2)
print(f"Python received: {result} (type: {type(result).__name__})")
