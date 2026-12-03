import numpy as np

with open("01/in1.txt") as f:
    data = f.read()
lines  = data.splitlines()

ids = np.array([int(line) for line in lines])

id_counts = [(n, c) for n, c in zip(*np.unique(ids, return_counts=True))]
id_counts.sort(key=lambda x: x[1], reverse=True)

if len(id_counts) >= 3:
    result = np.prod([n for n, c in id_counts[:3]])
else:
    result = None
    
print(f"Part I: {result}")

