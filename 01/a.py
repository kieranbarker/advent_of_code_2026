import math
from pathlib import Path

path = Path("input.txt")
contents = path.read_text()
lines = contents.splitlines()
count = {}

for line in lines:
    item_id = int(line)
    if item_id in count:
        count[item_id] += 1
    else:
        count[item_id] = 1

sorted_count = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
top_3 = list(sorted_count.keys())[:3]
print(math.prod(top_3))
