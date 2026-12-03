import numpy as np
from scipy.signal import convolve2d

with open("03/example.txt") as f:
    data = f.read()
    lines = data.splitlines()
    grid = np.array([[1 if c == '#' else 0 for c in line] for line in lines])

square_sum = 0
for i in range(grid.shape[0] - 1):
    # print(f"DEBUG - Kernel {i}:")
    kernel_line = [1] + [0] * i + [1]
    kernel_empty = [0] * (i + 2)
    kernel = np.array([kernel_line.copy()] + [kernel_empty.copy() for _ in range(i)] + [kernel_line.copy()])
    # print(f"{kernel}")

    convolution = convolve2d(grid, kernel, mode='valid')
    square_count = np.count_nonzero(convolution == 4)
    # print(f" > square_count: {square_count}\n")
    square_sum += square_count

print(f"Total square sum: {square_sum}")
