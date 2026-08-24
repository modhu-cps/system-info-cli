import os
import platform

print("=== System Information ===")

print("Operating System:", platform.system())
print("Architecture:", platform.machine())
print("Python Version:", platform.python_version())
print("Current Directory:", os.getcwd())
