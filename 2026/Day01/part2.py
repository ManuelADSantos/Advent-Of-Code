# Author: ManuelADSantos
# Description: Solution for day 1 part 2 of the 2026 Advent of Code challenge
# Date: 11/12/2026

# ===== Open file
file = open('example.aoc', 'r')

# ===== Read Lines
Lines = file.readlines()
file.close()

# ===== Initialize sum
product = 1
id_counts = {}

# ===== Iterate over lines
for line in Lines:
    # ===== Get line
    #print(line.strip())
    line = line.strip()

    if (line in id_counts):
        # print("exists, adding 1")
        id_counts[line] += 1
    else:
        # print("does not exist, creating")
        id_counts[line] = 1

# print(id_counts)
in_order = sorted(id_counts, key=id_counts.get, reverse=False)
print(in_order)

# ===== Add result to sum
for i in range(3):
    product *= int(in_order[i])
    print(f"Value is {int(in_order[i])} | Product is now {product}")

# ===== Show result
print("The result is " + str(product))