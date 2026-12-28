from pathlib import Path
def sum_numbers(path):
    return sum(float(line.strip()) for line in Path(path).read_text().splitlines() if line.strip())
