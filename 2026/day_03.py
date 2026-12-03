with open("data/input.txt", "r") as f:
    grid = []
    for line in f.readlines():
        grid.append(line.strip())

squares = 0

# Part 1
# choose starting point
for row_idx, row in enumerate(grid[:-1]):
    for col_idx, col in enumerate(row[:-1]):
        if col == '.':
            continue
        # probe for square
        for probe_idx in range(1, min(len(grid) - row_idx, len(grid[0]) - col_idx)):
            if (grid[row_idx + probe_idx][col_idx] == '#'
                    and grid[row_idx][col_idx + probe_idx] == '#'
                    and grid[row_idx + probe_idx][col_idx + probe_idx] == '#'):
                squares += 1

print(squares)

rotated_squares_set = set()
# find all trees
point_set = set()
for row_idx, row in enumerate(grid):
    for col_idx, col in enumerate(row):
        if col == '#':
            point_set.add((row_idx, col_idx))

# find ALL distances between 2 trees
distances_dict = dict()


def is_in_range(number, low, high):
    if low <= number < high:
        return True
    else:
        return False


for point in point_set:
    for point_2 in point_set:
        if point == point_2:
            continue
        else:
            # I LEAVE THIS AS A PROOF THAT I AM A BAD CODER AAAAAAAA
            # distance = (point[0] - point_2[0], point[1] - point_2[1])
            # vertical_distance = (-distance[1], distance[0])
            # if distance[0] < 0 or distance[1] < 0:
            #     continue
            # if (grid[point[0] + vertical_distance[0]][point[1] + vertical_distance[1]] == '#' and
            #         grid[point_2[0] + vertical_distance[0]][point_2[1] + vertical_distance[1]] == '#'):
            #     rotated_squares += 1
            x1, y1 = point
            x2, y2 = point_2
            dx, dy = x1 - x2, y1 - y2

            x3, y3 = x1 + dy, y1 - dx
            point_3 = x3, y3

            x4, y4 = x2 + dy, y2 - dx
            point_4 = x4, y4

            grid_size = len(grid)
            if (is_in_range(x3, 0, grid_size)
                    and is_in_range(y3, 0, grid_size)
                    and is_in_range(x4, 0, grid_size)
                    and is_in_range(y4, 0, grid_size)):
                if grid[x3][y3] == '#' and grid[x4][y4] == '#':
                    rotated_squares_set.add(tuple(sorted((point,point_2,point_3,point_4))))

print(len(rotated_squares_set))
# while interesting, this is code is more suited to finding rectangles

# # find ALL distances between 2 trees
# distances_dict = dict()
# for point in point_set:
#     for point_2 in point_set:
#         if point == point_2:
#             continue
#         else:
#             distance = (point[0]-point_2[0], point[1]-point_2[1])
#             if distance[0]<0 or distance[1]<0:
#                 continue
#             distances_dict[distance] = distances_dict.get(distance, set())
#             distances_dict[distance].add((point, point_2))


# for distance in distances_dict:
#     for pair in distances_dict[distance]:
#         for pair_2 in distances_dict[distance]:
#             corners = set(pair).union(set(pair_2))
#             if len(corners) != 4:
#                 continue
#             x,y = zip(*corners)
#             area = (max(x)-min(x))*(max(y)-min(y))
#             if area > 0:
#                 rotated_squares += 1
# print(rotated_squares)
