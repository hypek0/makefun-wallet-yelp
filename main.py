import os

os.umask(0o022)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
line = "★☆☆☆☆ At 2:13 a.m. he bought a $19.99 'productivity' app, then paid $4.99 to hide the receipt from himself."
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")
os.chmod(path, 0o644)
