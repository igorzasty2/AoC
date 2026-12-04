with open("data/input.txt") as f:
    barcodes = f.read().splitlines()


def guess_barcode(instruction):
    length = 0
    is_box_found = False
    while not is_box_found:
        length += 1
        is_box_found = True
        instruction_box = [""] * length
        for char_idx, char in enumerate(instruction):
            if char == "?":
                continue
            elif instruction_box[char_idx % length] == char:
                continue
            elif instruction_box[char_idx % length] == "":
                instruction_box[char_idx % length] = char
            else:
                is_box_found = False
                break
    return length


total = 0
for barcode in barcodes:
    total += guess_barcode(barcode)

# I lost a long time debugging the wrong score yesterday
print(f"Part 1: {total}")

long_barcode = "".join(barcodes)
full_length = guess_barcode(long_barcode)
print(f"Part 2: {full_length}")
