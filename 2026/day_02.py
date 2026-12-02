from collections import Counter

with open("data/input.txt") as f:
    instructions = f.readline().rstrip()


def part1(instructions):
    waypoints_tuple = {y:x for x,y in enumerate(('r','o','y','g','b','v'))}
    distance = 0
    current_color = 'r'
    for instruction in instructions:
        instruction_idx = waypoints_tuple[instruction]
        current_color_idx = waypoints_tuple[current_color]

        if instruction_idx == current_color_idx:
            distance += 6
            continue

        # reset to red if beyond scope of current loop
        if instruction_idx < current_color_idx:
            distance += 6 - current_color_idx
            current_color = 'r'
            current_color_idx = waypoints_tuple[current_color]

        distance += instruction_idx - current_color_idx
        current_color = instruction

    return distance

print(part1(instructions))

# Part 2
def part2(instructions):
    color_counts = Counter(instructions)
    new_order = ['r','v','b','g','y','o']
    new_instructions = "".join([x*color_counts[x] for x in new_order])
    return part1(new_instructions)
print(part2(instructions))