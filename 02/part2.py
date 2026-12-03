import numpy as np

if __name__ == "__main__":
    distance_traveled = 0
    mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    reverse_mapping = {v: k for k, v in mapping.items()}
    current_position = 6  # Start "right of" the last color (v)
    with open("02/input.txt") as f:
        programm = f.read().strip()
    np_programm = np.array([mapping[color] for color in programm])
    histogram = np.unique(np_programm, return_counts=True)
    color_counts = dict(zip(histogram[0], histogram[1]))
    print(f"Counts: {', '.join([f'{reverse_mapping[color]}: {count}' for color, count in color_counts.items()])}")
    optimal_letter_path = sorted([colorNr for colorNr in histogram[0] if colorNr > 0], reverse=True)
    print(f"Optimal letter path: r->{'->'.join([reverse_mapping[colorNr] for colorNr in optimal_letter_path])}")
    optimized_programm = ""
    if 0 in color_counts and color_counts[0] > 0:
        distance_traveled += color_counts[0] * 6
        optimized_programm += "r" * color_counts[0]
    for next_position in optimal_letter_path:
        optimized_programm += reverse_mapping[next_position] * color_counts[next_position]
        distance_traveled += (color_counts[next_position] - 1) * 6
        distance_traveled += 6 - current_position + next_position
        current_position = next_position
    print(f"Distance traveled: {distance_traveled}")
    # print(f"Optimized programm: {optimized_programm}")
        
    
    # Do a quick sanity check on the proposed "optimized programm"
    distance_traveled = 0
    current_position = 0
    for color in optimized_programm:
        next_position = mapping[color]
        if next_position > current_position:
            distance_traveled += next_position - current_position
        else:
            distance_traveled += 6 - current_position + next_position
        current_position = next_position
    print(f"Sanity check - distance_traveled: {distance_traveled}")