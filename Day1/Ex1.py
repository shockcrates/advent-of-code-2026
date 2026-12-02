numCounts = {}

with open("ex1data.txt", "r", encoding="utf-8") as fs:
    lines = [line.rstrip("\n") for line in fs]

    for line in lines:
        if line in numCounts:
            numCounts[line] = numCounts[line] +1

        if line not in numCounts:
            numCounts[line] = 1

    ## Now get sorting

    sortedCounts = sorted(numCounts.items(), key=lambda item: item[1], reverse=False )

    print(int(sortedCounts[0][0]) * int(sortedCounts[1][0]) * int(sortedCounts[2][0]))

    