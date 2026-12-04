grid = []
size = 141

with open(file= "Day3/data.txt", mode= 'r', encoding="utf-8") as fs:
    for row in fs:
        splitrow = list(row.strip())
        grid.append(splitrow)

# now we have data in a 2d array

# a . is ground, a # is a tree
# We need to find squares of trees, of any sidelength 1 to 141
# and count them

count = 0
rotaion_num = 0
size = len(grid)
for curr_side_length in range(1, size):
    rotaion_num = curr_side_length
    for y in range(0, size - curr_side_length):
        for x in range(0, size - curr_side_length):
            for rot in range(0, rotaion_num):
                if grid[y][x + rot] == "#" and grid[y + curr_side_length - rot][x] == "#" and grid[y + rot][x + curr_side_length] == "#" and grid[y + curr_side_length][x + curr_side_length - rot] == "#":
                    count += 1

print(count)

