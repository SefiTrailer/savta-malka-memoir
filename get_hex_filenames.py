import os

for f in os.listdir('.'):
    hex_chars = " ".join([f"{ord(c):04X}" for c in f])
    print(f"Name (hex): {hex_chars} | Size: {os.path.getsize(f)} bytes")
