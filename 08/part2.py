import numpy as np
import math

with open("08/input.txt") as f:
    input = f.read()

lines = input.splitlines()
password = lines[0].split(": ")[1]
PWD_INITIAL_LENGTH = len(password)
PWD_START = int(lines[1].split(": ")[1]) + 100000000000000
PWD_LENGTH = int(lines[2].split(": ")[1])

## Recursion limits might be a bitch, but I don't feel like unrolling right now :D 
def sequence_idx(n):
    if n <= PWD_INITIAL_LENGTH:
        return (0, n)    
    n = n - PWD_INITIAL_LENGTH - 1
    # Euler sum: n = (idx * (idx + 1)) / 2 => idx = (-1 + sqrt(1 + 8 * n)) / 2
    tmp = (-1 + np.sqrt(1 + 8 * n)) / 2
    idx = int(np.floor(tmp))
    rem = int(n - (idx * (idx + 1)) / 2)
    return (idx + 1, rem)

def get_char(n):
    idx, rem = sequence_idx(n)
    if idx == 0:
        return password[rem - 1]
    return get_char(idx + idx - rem - 1)

for n in range(PWD_START, PWD_START + PWD_LENGTH):
    print(f"{get_char(n)}", end="")
print()