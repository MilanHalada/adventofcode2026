from dataclasses import dataclass


def open_file(file_name):
    file = open(file_name, 'r')
    return file.read().splitlines()




# | takes 2 microseconds to print.
# - takes 3 microseconds to print.
# F takes 5 microseconds to print.
# 7 takes 7 microseconds to print.
# L takes 11 microseconds to print.
# J takes 13 microseconds to print.


@dataclass
class Part:
    name: str
    duration: int
    neighbors: list[bool]

# i know we dont have diagonals, but i think this will make it easier later

parts = [
    Part('|', 2, [False, True, False, False, False, False, False, True, False]),
    Part('-', 3, [False, False, False, True, False, True, False, False, False]),
    Part('F', 5, [False, False, False, False, False, True, False, True, False]),
    Part('7', 7, [False, False, False, True, False, False, False, True, False]),
    Part('L', 11, [False, True, False, False, False, True, False, False, False]),
    Part('J', 13, [False, True, False, True, False, False, False, False, False]),
    Part('#', 0, [False, False, False, False, False, False, False, False, False]),
    Part('.', 0, [False, True, False, True, True, True, False, True, False])
]

def get_part(s: str) -> Part:
    part = next(p for p in parts if p.name == s)
    return part

def get_possible_part(neighbors: list[bool]) -> list[Part]:
    possible = [p for p in parts if p.neighbors == neighbors]
    return possible


def get_possible_parts(neighbors: list[bool]) -> list[Part]:
    possible = []
    for p in parts:
        fits = 0
        if p.name == '.' or p.name == '#':
            continue
        for i in range(len(neighbors)):
            if neighbors[i] == p.neighbors[i] == True:
                fits += 1
        if fits == 2:
            possible.append(p)
    return possible

def index_to_coords(i: int, size: int) -> (int, int):
    x = i // size
    y = i % size
    return x, y

def coords_to_index(x: int, y: int, size: int) -> int:
    return y * size + x



def get_next(char: str, block: (int, int)) -> (int, int):
    possible = []
    match char:
        case 'L':
            possible = [
                (-1, 0),
                (0, 1)
            ]
        case 'J':
            possible = [
                (-1, 0),
                (1, 0)
            ]
        case 'F':
            possible = [
                (0, -1),
                (0, 1)
            ]
        case '7':
            possible = [
                (0, -1),
                (1, 0)
            ]
        case '-':
            possible = [
                (1, -1),
                (1, 1)
            ]
        case '|':
            possible = [
                (-1, 0),
                (1, 0)
            ]

    if block != (0, 0):
        possible.remove(block)
    return possible[0]


# each cell in grid has max 8 neighbors - only 4 are used now
# cycle goes through cells, checks neighbors and boundaries
# if there is possible part, adds it + counts total time
# repeats until no new part added
# sounds too eazy

if __name__ == '__main__':
    total_time = 0

    lines = open_file('input.txt')


    old_total_time = -1

    line_count = len(lines)
    col_count = len(lines[0])


    # checks every direction whether it is 'open', if not, eliminate that direction
    # if one direction left only, put part into map and add time
    # if multiple directions left go for another pass

    while old_total_time < total_time:
        old_total_time = total_time
        for row in range(line_count):
            for col in range(col_count):
                char = lines[row][col]
                if char == '.':
                    possible = [False] * 9
                    for p in range(len(possible)):
                        coords = index_to_coords(p, 3)
                        n_row = coords[0] - 1
                        n_col = coords[1] - 1

                        if n_col != n_row and col + n_col >= 0 and col + n_col < col_count and row + n_row >= 0 and row + n_row < line_count:
                            n_char = lines[row + n_row][col + n_col]
                            n_part = get_part(n_char)
                            reversed_col = (3 - 1) - (n_col + 1)
                            reversed_row = (3 - 1) - (n_row + 1)
                            p_coords_index = coords_to_index(reversed_col, reversed_row, 3)
                            n_possible = n_part.neighbors[p_coords_index]
                            possible[p] = n_possible

                    possible_parts = get_possible_parts(possible)
                    if len(possible_parts) == 1:
                        p_part = possible_parts[0]
                        lines[row] = lines[row][:col] + p_part.name + lines[row][col + 1:]
                        total_time += (1 + row + col * 1000) * p_part.duration
                        continue

                    # - connect 2 known horizontally
                    if next((p_p for p_p in possible_parts if p_p.name == '-'), False):

                        # only check left and right
                        if col - 1 >= 0 and col + 1 < col_count:
                            left_p = lines[row][col - 1]
                            right_p = lines[row][col + 1]
                            if (left_p == 'F' or left_p == 'L' or left_p == '-') and (right_p == 'J' or right_p == '7' or right_p == '-'):
                                n_part = get_part('-')
                                total_time += (1 + row + col * 1000) * n_part.duration
                                lines[row] = lines[row][:col] + n_part.name + lines[row][col + 1:]
                                continue


                    # | connect 2 known vertically
                    if next((p_p for p_p in possible_parts if p_p.name == '|'), False):

                        # only check top and bottom
                        if row - 1 >= 0 and row + 1 < line_count:
                            top_p = lines[row - 1][col]
                            bottom_p = lines[row + 1][col]
                            if (top_p == 'F' or top_p == '7' or top_p == '|') and (bottom_p == 'J' or bottom_p == 'L' or bottom_p == '|'):
                                n_part = get_part('|')
                                total_time += (1 + row + col * 1000) * n_part.duration
                                lines[row] = lines[row][:col] + n_part.name + lines[row][col + 1:]
                                continue

                    # F connect 2 known
                    if next((p_p for p_p in possible_parts if p_p.name == 'F'), False):

                        # only check right and bottom
                        if col + 1 < col_count and row + 1 < line_count:
                            right_p = lines[row][col + 1]
                            bottom_p = lines[row + 1][col]
                            if (right_p == 'J' or right_p == '7' or right_p == '-') and (bottom_p == 'J' or bottom_p == 'L' or bottom_p == '|'):
                                n_part = get_part('F')
                                total_time += (1 + row + col * 1000) * n_part.duration
                                lines[row] = lines[row][:col] + n_part.name + lines[row][col + 1:]
                                continue

                    # 7 connect 2 known
                    if next((p_p for p_p in possible_parts if p_p.name == '7'), False):

                        # only check left and bottom
                        if col - 1 >= 0 and row + 1 < line_count:
                            left_p = lines[row][col - 1]
                            bottom_p = lines[row + 1][col]
                            if (left_p == 'F' or left_p == 'L' or left_p == '-') and (bottom_p == 'J' or bottom_p == 'L' or bottom_p == '|'):
                                n_part = get_part('7')
                                total_time += (1 + row + col * 1000) * n_part.duration
                                lines[row] = lines[row][:col] + n_part.name + lines[row][col + 1:]
                                continue

                    if col == 6 and row == 2:
                        f = 6

                    # L connect 2 known
                    if next((p_p for p_p in possible_parts if p_p.name == 'L'), False):

                        # only check right and top
                        if col + 1 < col_count and row - 1 >= 0:
                            right_p = lines[row][col + 1]
                            top_p = lines[row - 1][col]
                            if (right_p == 'J' or right_p == '7' or right_p == '-') and (top_p == '7' or top_p == 'F' or top_p == '|'):
                                n_part = get_part('L')
                                total_time += (1 + row + col * 1000) * n_part.duration
                                lines[row] = lines[row][:col] + n_part.name + lines[row][col + 1:]
                                continue

                    # J connect 2 known
                    if next((p_p for p_p in possible_parts if p_p.name == 'J'), False):

                        # only check left and top
                        if col - 1 >= 0 and row - 1 >= 0:
                            left_p = lines[row][col - 1]
                            top_p = lines[row - 1][col]
                            if (left_p == 'F' or left_p == 'L' or left_p == '-') and (top_p == '7' or top_p == 'F' or top_p == '|'):
                                n_part = get_part('J')
                                total_time += (1 + row + col * 1000) * n_part.duration
                                lines[row] = lines[row][:col] + n_part.name + lines[row][col + 1:]
                                continue



            # print(''.join(lines[row]))

        # print(' ')

    total_time = 0

    for row in range(line_count):
        for col in range(col_count):
            char = lines[row][col]
            if char != '.' and char != '#':
                n_part = get_part(char)
                total_time += (1 + row + col * 1000) * n_part.duration




    # print(total_time)



    # part 2
    # i will go from 0,0
    # if there is damaged, i continue to first undamaged
    # im on undamaged, i go through wire
    # next is damaged?
    # i mark the index and picked, and continue with a pick from possibles
    # possibles can not close circuit if there are still damaged
    # every time there are multiple possibles, i mark index and picked
    # if I cant continue, i go back to last index, delete last picked from possibles
    # if no more possibles i backtrack
    # sounds brute-forcy, but should work

    first_non_damaged = -1

    damaged_count = 0

    for i in (range(line_count * col_count)):
        coords = index_to_coords(i, col_count)
        p = lines[coords[0]][coords[1]]
        if first_non_damaged == -1 and p != '.' and p != '#':
            first_non_damaged = i
        elif p == '.':
            damaged_count += 1





    # two modes - im either on circuit or in the unknown
    # if im on circuit, there are 2 ways to go, always
    # i remember last, go the other

    # if im in the unknown, i have to remember where i came from
    # and have options accordingly
    # i save my path when i get back and there are damaged, i failed
    # if there are multiple options, i pick one and log it into my path
    # if i failed, i go back to last multioption cell
    # i have log - i clear all the one-option options - except those that were already there on map
    # if im back on the multioption, i remove the option i used, and remove it from log
    # i go other option


    # technicaly, there is one mode, just when walking back, i dont put in '.'
    # but the original

    current_map = lines.copy()
    orig_map = lines.copy()

    def get_next_cells(index: int) -> list[int]:
        coords = index_to_coords(index, line_count)
        row = coords[0]
        col = coords[1]

        char = current_map[row][col]
        part = get_part(char)
        left_possible = part.neighbors[3]
        right_possible = part.neighbors[5]
        top_possible = part.neighbors[1]
        bottom_possible = part.neighbors[7]

        result = []
        forced = []
        if col > 0 and left_possible:
            left_char = current_map[row][col - 1]
            left_part = get_part(left_char)
            if left_part.neighbors[5] and left_part.name != '.':
                forced.append(coords_to_index(col - 1, row, line_count))
            if left_part.neighbors[5]:
                result.append(coords_to_index(col - 1, row, line_count))

        if col < line_count - 1 and right_possible:
            right_char = current_map[row][col + 1]
            right_part = get_part(right_char)
            if right_part.neighbors[3] and right_part.name != '.':
                forced.append(coords_to_index(col + 1, row, line_count))
            if right_part.neighbors[3]:
                result.append(coords_to_index(col + 1, row, line_count))

        if row > 0 and top_possible:
            top_char = current_map[row - 1][col]
            top_part = get_part(top_char)
            if top_part.neighbors[7] and top_part.name != '.':
                forced.append(coords_to_index(col, row - 1, line_count))
            if top_part.neighbors[7]:
                result.append(coords_to_index(col, row - 1, line_count))

        if row < line_count - 1 and bottom_possible:
            bottom_char = current_map[row + 1][col]
            bottom_part = get_part(bottom_char)
            if bottom_part.neighbors[1] and bottom_part.name != '.':
                forced.append(coords_to_index(col, row + 1, line_count))
            if bottom_part.neighbors[1]:
                result.append(coords_to_index(col, row + 1, line_count))
        if len(forced) == 2:
            return forced
        return result

    def determine_char(last_index, current_index, next_index) -> str:

        # lines
        if next_index - last_index == 2 or next_index - last_index == -2:
            return '-'
        elif next_index - last_index == 2 * col_count or next_index - last_index == -col_count * 2:
            return '|'


        # 4 3 0 (L) | 4 1 0 (7) | 4 1 2 (F) | 4 5 2 (J)
        # 0 3 4 (L) | 0 1 4 (7) | 2 1 4 (F) | 2 5 4 (J)
        # 2 8 9 (L)

        if next_index > last_index:
            t = next_index
            next_index = last_index
            last_index = t

        # 0 = last index
        # 1 = current index
        # 2 = next index

        # 4 3 0 (L) | 4 1 0 (7) | 4 1 2 (F) | 4 5 2 (J)
        # 9 8 2 (L)
        # 7 8 2 (J)
        # 26 27 21 (J)
        # 32 26 27 (F)
        # 28 26 27


        if next_index - current_index == 1:
            if last_index - current_index == -col_count:
                return 'J'
            # 4 3 0 (L)
            return 'F'
        if next_index - current_index == -1:
            if last_index - current_index == col_count:
                # 15 9 8
                return '7'
            # 4 5 2 (J)
            return 'J'

        if next_index - current_index == col_count:
            if last_index - current_index == 1:
                return 'F'
            # 4 1 0 (7)
            return '7'
        if next_index - current_index == -col_count:
            if last_index - current_index == 1:
                return 'L'
            return 'J'
        if next_index - current_index == -col_count - 1:
            if last_index - current_index == 1:
                return 'L'
            return 'J'


        # elif next_index - last_index == 1 or next_index - last_index == -1:
        #
        # elif next_index - last_index == 0 or next_index - last_index == -0:
        #
        # elif next_index - last_index == col_count + 1:
        #     return 'L'
        # elif next_index - last_index == - col_count - 1:
        #     return 'J'
        # elif next_index - last_index == - col_count + 1:
        #     return '7'
        # elif next_index - last_index == - col_count - 1:
        #     return 'F'



    current_index = first_non_damaged
    last_index = -1

    log = []
    path = []
    def parse(index: int) -> list[int]:
        row, col = index_to_coords(index, col_count)
        char = current_map[row][col]

        if index in parsed or char == '#':
            return []

        if char == '.':
            damaged.add(index)
            return []

        return get_next_cells(index)


    def follow_path(start: int, next_index: int) -> list[int]:
        path = []
        last_index = start
        current_index = next_index

        while True:
            row, col = index_to_coords(current_index, col_count)
            char = current_map[row][col]

            path.append(current_index)

            if char == '.':
                damaged.add(current_index)
                break

            if current_index in parsed:
                raise ValueError('closed')

            parsed.add(current_index)

            next_cells = get_next_cells(current_index)
            next_cells.remove(last_index)

            if len(next_cells) != 1:
                raise ValueError('wtf')

            last_index = current_index
            current_index = next_cells[0]

        return path


    paths: list[list[int]] = []

    parsed = set()
    damaged = set()

    for y in range(line_count):
        for x in range(col_count):
            index = coords_to_index(x, y, col_count)

            next_cells = parse(index)

            if not next_cells:
                continue

            parsed.add(index)

            path_left = follow_path(index, next_cells[0])
            path_right = follow_path(index, next_cells[1])

            path = path_left[::-1] + [index] + path_right

            paths.append(path)

    for i, path in enumerate(paths):
        print('Path', i, ':', path)

    def get_damaged() -> int:
        s = ''.join(current_map)
        return s.count('.')

    next_indexes = []
    while damaged_count > 0:
        # i get possible next cells
        steps = 0
        if current_index == 2:
            k = 0
        next_indexes = get_next_cells(current_index)
        if current_index in log:

            damaged_count = get_damaged()
            if damaged_count == 0:
                continue

            is_empty = path.pop()
            next_indexes = path[-1]
            if len(is_empty) == 0:
                if len(path[-1]) > 1:
                    steps += 1

            # walkback
            if len(next_indexes) == 1:
                while len(next_indexes) == 1:
                    next_indexes = path[-1]
                    path.remove(next_indexes)
                    current_index = next_indexes[0]
                    steps += 1
            else:
                if next_indexes in path:
                    path.remove(next_indexes)
            next_indexes = next_indexes[1:]
            current_index = log.pop()
            for i in range(steps):
                current_index = log.pop()
                last_index = log[-1]
                xy = index_to_coords(current_index, line_count)
                orig_char = orig_map[xy[0]][xy[1]]

                current_map[xy[0]] = current_map[xy[0]][:xy[1]] + orig_char + current_map[xy[0]][xy[1] + 1:]


        xy = index_to_coords(current_index, line_count)
        current_char = current_map[xy[0]][xy[1]]
        if (last_index in next_indexes):
            next_indexes.remove(last_index)

        log.append(current_index)

        path.append(next_indexes)
        if (len(next_indexes) == 0):
            continue
        if current_char == '.':

            i1 = index_to_coords(last_index, line_count)
            i2 = index_to_coords(current_index, line_count)
            i3 = index_to_coords(next_indexes[0], line_count)

            char1 = current_map[i1[0]][i1[1]]
            char2 = current_map[i2[0]][i2[1]]
            char3 = current_map[i3[0]][i3[1]]

            if current_index == 3:
                k = 0
            char = determine_char(last_index, current_index, next_indexes[0])

            if not char:
                k = 0
            xy_new = index_to_coords(current_index, line_count)
            row = xy_new[0]
            col = xy_new[1]
            current_map[row] = current_map[row][:col] + char + current_map[row][col + 1:]


        last_index = current_index
        current_index = next_indexes[0]

        # from last and next i can determine shape
        # if (len(next_indexes) == 1):
        #     current_index = next_indexes[0]
        #     xy = index_to_coords(current_index, line_count)
        #     current_char = lines[xy[0]][xy[1]]
        # elif len(next_indexes) > 1:
        #     current_index = next_indexes[0]

    for l in current_map:
        print(l)

    print('-------------------------------')




    total_time = 0

    for row in range(line_count):
        for col in range(col_count):
            char = current_map[row][col]
            if char != '.' and char != '#':
                n_part = get_part(char)
                total_time += (1 + row + col * 1000) * n_part.duration




    print(total_time)











