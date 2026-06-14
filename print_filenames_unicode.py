import os

for f in os.listdir('.'):
    print(f"Name: {repr(f)}, Size: {os.path.getsize(f)} bytes")
