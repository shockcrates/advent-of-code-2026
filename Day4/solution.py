def ComparePatternAndSection(pattern:str, section: str):
    safe_pattern = pattern
    if len(pattern) > len(section):
        safe_pattern = pattern[0:len(section)]
    if len(pattern) < len(section):
        raise RuntimeError("Section cant be longer than pattern")

    i = 0
    while i < len(safe_pattern):      # Will check if patterns are compatible and update wildcards to static values
        if safe_pattern[i] == section[i]: # will catch ? == ? also
            i += 1 # this was a dumb way to write this oops
            continue
        elif safe_pattern[i] == "?" and section != "?":
            pattern = pattern[:i] + section[i] + pattern[i + 1:]
            i += 1
            continue
        elif safe_pattern[i] != "?" and section[i] == "?":
            i += 1
            continue
        elif safe_pattern[i] != section[i]:
            return ""
        
        
    return pattern


def SafeStringSlice(whole_string: str, position: int, length: int): # apparently this is already built in bc python is a kinder and gentler language
    whole_length = len(whole_string)
    if (position + length) >= whole_length:
        return whole_string[position:]
    return whole_string[position:position+length]


line: str = ""
with open(file="Day4/data.txt", mode='r', encoding='utf-8') as fs:
    for row in fs:
        split_row = row.strip()
        #lines.append(split_row)
        line += split_row

total = 0

current_pattern = ""

#for line in lines:
solution_found = False
pattern_length = 1
current_pattern = line[0:pattern_length]
while solution_found == False:
    for i in range(0, len(line), len(current_pattern)): # shift over starting positions in the string
        current_pattern = ComparePatternAndSection(current_pattern, SafeStringSlice(line, i, len(current_pattern)))
        if current_pattern == "":
            break
    if current_pattern == "":
        pattern_length += 1
        current_pattern = line[0:pattern_length]
    else:
        solution_found = True
        total += len(current_pattern)
        print(f"{line} -> {current_pattern}")

print(f"TOTAL: {total}")






