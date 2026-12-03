
if __name__ == "__main__":
    distance_traveled = 0
    mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    current_position = 0
    with open("02/input.txt") as f:
        programm = f.read().strip()
    for color in programm:
        next_position = mapping[color]
        if next_position > current_position:
            distance_traveled += next_position - current_position
        else:
            distance_traveled += 6 - current_position + next_position
        current_position = next_position
    print(distance_traveled)