import os
import glob

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

for f in sorted(glob.glob(os.path.join(in_dir, "*.in"))):
    with open(f) as fh:
        data = fh.read().split()
    total = sum(int(x) * int(x) for x in data if int(x) % 2 == 0) if data else 0
    base = os.path.basename(f)
    out_name = base.replace(".in", ".out")
    out_path = os.path.join(out_dir, out_name)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as fh:
        fh.write(str(total) + "\n")