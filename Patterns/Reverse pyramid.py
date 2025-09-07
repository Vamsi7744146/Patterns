rows = int(input())

for row in range(rows):
    for space in range(row):
        print(" ", end=" ")
    for star in range(2 * (rows - row) - 1):
        print("*", end=" ")
    print()