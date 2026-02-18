import re

CORPUS = "emily.txt"

with open(CORPUS, encoding="utf-8") as f:
    lines = [l.strip() for l in f.readlines()]

# 1. Line with "oh" twice
for line in lines:
    if re.search(r"\boh\b.*\boh\b", line, re.I):
        print("Line with 'oh' twice:", line)

# 2. Count lines with "enough" twice
count = 0
for line in lines:
    if re.search(r"\benough\b.*\benough\b", line, re.I):
        count += 1
        print("Number of lines with 'enough' twice:", line, count)
