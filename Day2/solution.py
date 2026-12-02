## The stoppoints are in the order Red, Orange, Yellow, Green, Blue, Violet (ROYGBV)
## when told what color to go to, the robot will travel to the very next one (moving forward)

stops = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
total = 0

with open(file="Day2/data.txt", mode= "r", encoding="utf-8") as fs:
    instructions = fs.read()
    numCounts = {}
    for stop in instructions:
       
            if stop in numCounts:
                numCounts[stop] = numCounts[stop] + 1
    
            if stop not in numCounts:
                numCounts[stop] = 1
        
            ## Now get sorting
        
    sortedCounts = dict(sorted(numCounts.items(), key=lambda item: item[1], reverse=True))
    print(sortedCounts)

    maxed_instuctions = []
    maxed_order = ['r', 'v', 'b', 'g', 'y', 'o']
    stopCounts = []

    for i in range(0, len(maxed_order)):
         if maxed_order[i] in sortedCounts:
            for j in range(0, sortedCounts[maxed_order[i]]):
                maxed_instuctions.append(maxed_order[i])

    current_position = 0
    for stop in maxed_instuctions:
        next_position = stops[stop]
        distance = abs(next_position - current_position)
        if next_position > current_position:
            total += distance
        elif next_position <= current_position:
            rec_dist = 6 - distance
            total += rec_dist
        current_position = next_position

print(total)