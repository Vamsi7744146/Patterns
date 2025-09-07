rows = int(input())

for row in range(rows):
    for space in range(rows - row - 1):
        print(" ", end=" ")
    for star in range(2 * row + 1):
        print("*", end=" ")
    print()