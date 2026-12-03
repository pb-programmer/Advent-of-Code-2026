import numpy as np
from scipy.signal import convolve2d

with open("03/input.txt") as f:
    data = f.read()
    lines = data.splitlines()
    grid = np.array([[1 if c == '#' else 0 for c in line] for line in lines], dtype=np.int8)

square_sum = 0
for i in range(grid.shape[0] - 1):
    for r in range(i + 1):
        # print(f"DEBUG - Kernel {i}, rotation {r}:")
        kernel = np.zeros((i + 2, i + 2), dtype=np.int8)
        kernel[0, r] = 1
        kernel[-1 - r, 0] = 1
        kernel[r, -1] = 1
        kernel[-1, -1 - r] = 1
        # print(f"{kernel}")

        convolution = convolve2d(grid, kernel, mode='valid')
        square_count = np.count_nonzero(convolution == 4)
        # print(f" > square_count: {square_count}\n")
        square_sum += square_count

print(f"Total square sum: {square_sum}")
