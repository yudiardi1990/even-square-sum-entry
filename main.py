import os

input_path = os.environ.get("MAKEFUN_INPUT_FILE", "/input/data.txt")
output_path = os.environ.get("MAKEFUN_OUTPUT_FILE", "/output/answer.txt")

with open(input_path) as f:
    data = f.read().split()

total = sum(int(x) * int(x) for x in data if int(x) % 2 == 0) if data else 0

with open(output_path, "w") as f:
    f.write(str(total) + "\n")