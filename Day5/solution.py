def FancyCalculator(display: list[int], command: str): # may have side effects lol
    currentDisplay = display.copy()
    match command:
        case command if command.isdigit():
            digit = int(command)
            if len(currentDisplay) == 1 and currentDisplay[0] == 0:
                currentDisplay[0] = digit
            else:
                currentDisplay.append(digit)
        case command if "/" in command:
            denomoniator = int(command[1:])
            number = int("".join(map(str,currentDisplay)))
            number = number / denomoniator
            currentDisplay = [int(d) for d in str(int(number))]
        case command if "*" in command:
            multiplier = int(command[1:])
            number = int("".join(map(str,currentDisplay)))
            number = number * multiplier
            currentDisplay = [int(d) for d in str(int(number))]
        case command if "->" in command:
            to_be_swapped = [int(num) for num in command.split("->")]
            for i in range(0,len(currentDisplay)):
                if currentDisplay[i] == to_be_swapped[0]:
                    currentDisplay[i] = to_be_swapped[1]
        case "oct":
            number = int("".join(map(str,currentDisplay)))
            oct_number = oct(number)
            currentDisplay = [int(d) for d in str(oct_number)[2:]]
        case "bksp":
            if len(currentDisplay) ==1:
                currentDisplay[0] = 0
            else:
                currentDisplay.pop()
    return currentDisplay
            



reachable_numbers = {}
with open(file="Day5/data.txt", mode='r', encoding="utf-8") as fs:
    line = fs.read().strip('\n')
    buttons = line.split(" ")
    clean_buttons = [button.lstrip('[').rstrip(']') for button in buttons]

display = [0]

# create combinations
# only number-only buttons can be pressed first 
# if the display has been cleared out with a backspace, only a number can be used (display shows zero)
buttons_pushed = []
inner_buttons = ["", *clean_buttons] # add a no op at the front
#exp_count = 10
for i in range(0, len(clean_buttons)):
    for j in range(0, len(inner_buttons)):
        for k in range(0, len(inner_buttons)):
            display = FancyCalculator(display, clean_buttons[i])
            display = FancyCalculator(display, inner_buttons[j])
            if j != 0:
                display = FancyCalculator(display, inner_buttons[k])
            
            display_str = "".join(map(str,display))

            if not display_str in reachable_numbers:
                buttons_pressed = f"[{clean_buttons[i]}]{f"[{inner_buttons[j]}]" if j > 0 else ""}{f"[{inner_buttons[k]}]" if j > 0 and k > 0 else ""}"
                reachable_numbers[display_str] = buttons_pressed
                #print(f"{display_str} - {buttons_pressed}")
            display = [0]

total = 0
for key, num in dict(sorted(reachable_numbers.items())).items():
    print(f"{key} - {num}")
    total += int(key)

print(total)
    
    