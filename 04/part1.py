
with open("04/input.txt") as f:
    lines = f.read().splitlines()

instructions_count = 0
for line in lines:
    solution_found = False
    for i in range(1, len(line)):
        # Put every i-th character into a common set
        sets = [set(line[j::i]) for j in range(i)]
        for s in sets:
            if "?" in s:
                s.remove("?")
        if all(len(s) <= 1 for s in sets):
            sample = ''.join(([s.pop() if len(s) > 0 else "?" for s in sets] * (len(line) // i + 1))[:len(line)])
            print(f"Valid instruction sequence found for line: {' '.join(line[j:j + i] for j in range(0, len(line), i))} -> length {i}")
            print(f"Sample code                              : {' '.join(sample[j:j + i] for j in range(0, len(sample), i))}\n")
            for l, s in zip(line, sample):
                if (l != s and l != "?"):
                    print(f"Mismatch found: line character '{l}' does not match sample character '{s}'\n\n\n")
            instructions_count += i
            solution_found = True
            break  # Stop checking larger i once a valid instruction is found
    if not solution_found:
        print(f"No shorter sequence found for line: {line}\n")
        instructions_count += len(line)
        
print(f"Total instructions count: {instructions_count}")