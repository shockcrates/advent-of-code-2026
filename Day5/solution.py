from collections import deque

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
            




reachable_numbers = {'0' : ""}
with open(file="Day5/data.txt", mode='r', encoding="utf-8") as fs:
    line = fs.read().strip('\n')
    buttons = line.split(" ")
    clean_buttons = [button.lstrip('[').rstrip(']') for button in buttons]

display = [0]

# create combinations
# only number-only buttons can be pressed first 
# if the display has been cleared out with a backspace, only a number can be used (display shows zero)

def IterativeBFS(display: list[int], buttons: list[str], limit: int | None = None):
    DQ= deque()
    visited = set()
    DQ.append((display, []))
    visited.add(tuple(display))
    reachable_numbers = {"0": []}

    while DQ:
        curr_display, operation_stack = DQ.popleft()

        if limit is not None and len(operation_stack) >= limit:
            continue

        for button in buttons:
            new_display = FancyCalculator(curr_display, button)

            if len(new_display) > 4:
                continue

            new_operation_stack = [*operation_stack, button]
            display_str = "".join(map(str, new_display))
            if not display_str in reachable_numbers:
                # operation_txt = [buttons[i] for i in operation_stack]
                buttons_pressed = f"{''.join(f"[{word}]" for word in new_operation_stack)}"
                reachable_numbers[display_str] = buttons_pressed

            if tuple(new_display) in visited:
                continue

            visited.add(tuple(new_display))
            DQ.append((new_display, new_operation_stack))
    return reachable_numbers



def recursive_dfs_modified(limit: int, display: list[int], clean_buttons: list[str], operation_stack: list[int], reachable_numbers: dict[str, str] ):
    if len(operation_stack) > limit:
            return

    current_display = display.copy()
    current_operation_stack = operation_stack.copy()

    current_display = FancyCalculator(current_display, clean_buttons[current_operation_stack[-1]])

    if len(current_display) > 4:
        return

    display_str = "".join(map(str,current_display))
    if not display_str in reachable_numbers:
        operation_txt = [clean_buttons[i] for i in operation_stack]
        buttons_pressed = f"{''.join(f"[{word}]" for word in operation_txt)}"
        reachable_numbers[display_str] = buttons_pressed

    if current_operation_stack[-1] == len(clean_buttons):#dont think this can happen now
        return
    
    for i in range(0, len(clean_buttons)):
        recursive_dfs_modified(limit, current_display, clean_buttons, [*current_operation_stack, i], reachable_numbers)

    return reachable_numbers

operation_stack = [] 
value_stack = [[0]]
Unsatisfied = True
first_pass = False
let_pass = True
limit = 12
depth = 0
inner_buttons = ["", *clean_buttons] # add a no op at the front

reachable_numbers = IterativeBFS(display, clean_buttons)

""" 
while Unsatisfied:
    print(operation_stack)

    valid = True
    if len(value_stack) == len(operation_stack) + 1:
        print()
        
    display = FancyCalculator(display, clean_buttons[operation_stack[-1]])

    if len(display) > 4: # reached the end
        valid = False
        display = value_stack[-1]
        #hold = operation_stack.pop()
        
        
    if valid:
        value_stack.append(display)

        display_str = "".join(map(str,display))
        if not display_str in reachable_numbers:
            operation_txt = [clean_buttons[i] for i in operation_stack]
            buttons_pressed = f"{''.join(f"[{word}]" for word in operation_txt)}"
            reachable_numbers[display_str] = buttons_pressed

    if not valid and first_pass:
        let_pass = True
        value_stack.append(value_stack[-1])
    
    if operation_stack[-1] >= len(clean_buttons) - 1 and not first_pass :
        hold = operation_stack.pop()
        if valid:
            value_stack.pop()
        if len(operation_stack) > 0:
            hold = operation_stack.pop()
            value_stack.pop()
        else:
            if hold == len(clean_buttons) - 1:
                Unsatisfied = False
                continue
        if len(operation_stack) != 0:
            display = value_stack[-1]
        if hold != len(clean_buttons) - 1:
            operation_stack.append(hold + 1)
            first_pass = True
        else:
            if len(operation_stack) != 0:
                if operation_stack[-1] != len(clean_buttons)-1:
                    operation_stack[-1] = operation_stack[-1] + 1
                    value_stack.pop()
                    display = value_stack[-1]
            else:
                Unsatisfied = False
                continue
        continue
    

    if len(operation_stack) >= limit and not first_pass:
        hold = operation_stack.pop()
        if valid or let_pass:
            value_stack.pop()
            let_pass = False
        display = value_stack[-1]
        if hold != len(clean_buttons) - 1:
            operation_stack.append(hold + 1)
        continue

    first_pass = False
    operation_stack.append(0)
 """


            


    

""" for i in range(0, len(clean_buttons)):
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
            display = [0] """

total = 0
for key, num in dict(sorted(reachable_numbers.items())).items():
    # print(f"{key} - {num}")
    total += int(key)

for i in range(0, 10000):
    if str(i) not in reachable_numbers:
        print(f"MISSING: {i}")

print(total)
    
    