# Author: ManuelADSantos
# Description: Solution for day 2 part 1 of the 2026 Advent of Code challenge
# Date: 12/12/2026

# ===== Open file
file = open('example1.aoc', 'r')

# ===== Read Lines
Lines = file.readlines()
file.close()

# ===== Initialize seed
repeated_seed = "roygbv"
key_seed = {}
size_seed = len(repeated_seed)

# ===== Initialize the key of the seed
# Check .index() method of strings
for i in range(size_seed):
    key_seed[repeated_seed[i]] = i
# print(key_seed)

# ===== Iterate over lines
for line in Lines:
    result = 0
    last_letter = "r"

    # ===== Get line
    line = line.strip()
    print(line)
    for letter in line:
        # print(f"Letter {letter} | Last Letter {last_letter}")
        travel_dist = key_seed[letter] - key_seed[last_letter]
        if travel_dist == 0:
            result += size_seed
            # print(f"--> 2) Same letter | Result {result} | Add 6")
        elif travel_dist > 0:
            result += travel_dist
            # print(f"--> 3) Normal case + | Result {result} | Add {key_seed[letter] -key_seed[last_letter]}")
        elif travel_dist < 0:
            result += 6 + travel_dist
            # print(f"--> 4) Normal case - | Result {result} | Add {key_seed[letter] -key_seed[last_letter] + 6}")

        last_letter = letter

    # ===== Show result
    print(f"The result is {result}\n")