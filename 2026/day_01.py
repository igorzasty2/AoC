from collections import Counter
data = []
with open("data/input") as f:
    for line in f.readlines():
        data.append(int(line))

repetitions_dict = Counter(data)

# Part 1
top_three = repetitions_dict.most_common(3)
print(top_three[0][0]*top_three[1][0]*top_three[2][0])

# Part 2
bottom_three = repetitions_dict.most_common()
print(bottom_three[-1][0]*bottom_three[-2][0]*bottom_three[-3][0])