import re
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction

from PIL import Image


def open_file(file_name):
    file = open(file_name, 'r')
    return file.read().splitlines()


# we are looking for coordinates
# there are multiple starting points
# there are multiple types of commands
# first step is to decode commands into something i can work with


START_REGEX = r'(SHOVEL|[A-Z]*) is at (\d*),(\d*)'
MOVE_REGEX = r'(SHOVEL|[A-Z]*) is ([\+\-]\d*),([\+\-]\d*) from (SHOVEL|[A-Z]*)'
BETWEEN_REGEX = r'(SHOVEL|[A-Z]*) is between (SHOVEL|[A-Z]*) and (SHOVEL|[A-Z]*)'


class CommandType(Enum):
    START = 1
    MOVE = 2
    BETWEEN = 3

@dataclass
class Command:
    command: str
    type: CommandType
    location: str
    x: int
    y: int
    param1: str
    param2: str

    def __repr__(self):
        return self.command



def decode(line):
    start = re.search(START_REGEX, line)
    move = re.search(MOVE_REGEX, line)
    between = re.search(BETWEEN_REGEX, line)

    if start:
        return Command(
            line,
            CommandType.START,
            start.group(1),
            int(start.group(2)),
            int(start.group(3)),
            '',
            ''
        )
    if move:
        return Command(
            line,
            CommandType.MOVE,
            move.group(1),
            int(move.group(2).replace('+', '')),
            int(move.group(3).replace('+', '')),
            move.group(4),
            ''
        )
    if between:
        return Command(
            line,
            CommandType.BETWEEN,
            between.group(1),
            0,
            0,
            between.group(2),
            between.group(3)
        )


@dataclass
class Location:
    location: str
    x: int
    y: int

    def __repr__(self):
        return self.location + ' = ' + str(self.x) + ', ' + str(self.y)


def process_command(command: Command, locations: list[Location]) -> (list[Location], bool):
    if command.type == CommandType.MOVE:
        start_location = next((l for l in locations if l.location == command.param1), None)
        # start_location_inverted = next((l for l in locations if l.location == command.location), None)
        if start_location:
            locations.append(Location(
                command.location,
                start_location.x + command.x,
                start_location.y + command.y,
            ))
        # if start_location_inverted:
        #     locations.append(Location(
        #         command.param1,
        #         start_location_inverted.x - command.x,
        #         start_location_inverted.y - command.y,
        #     ))
        # if start_location or start_location_inverted:
            return locations, True

    elif command.type == CommandType.BETWEEN:

        # this is just one case
        location1 = next((l for l in locations if l.location == command.param1), None)
        location2 = next((l for l in locations if l.location == command.param2), None)
        if location1 and location2:
            locations.append(Location(
                command.location,
                int(round((location1.x + location2.x) / 2, 0)),
                int(round((location1.y + location2.y) / 2, 0)),
            ))
            return locations, True
        # i can know any two parameters and calculate third
        # i am retarded and did not realize sooner
        # 'a.x = (c.x + d.x) / 2'
        # 'c.x = 2 * a.x - d.x'
        # 'd.x = 2 * a.x - c.x'
        # got this for 3 hours
        # did not use it

        location3 = next((l for l in locations if l.location == command.location), None)
        if location3 and location1:
            locations.append(Location(
                command.param2,
                int(round(2 * location3.x - location1.x, 0)),
                int(round(2 * location3.y - location1.y, 0)),
            ))
            return locations, True
        if location3 and location2:
            locations.append(Location(
                command.param1,
                int(round(2 * location3.x - location2.x, 0)),
                int(round(2 * location3.y - location2.y, 0)),
            ))
            return locations, True




    return locations, False

def find_next(command: Command, commands: list[Command]) -> list[Command]:
    if command.type == CommandType.START:
        return []
    elif command.type == CommandType.MOVE:
        same_location = [c for c in commands if c.location == command.location and c.command != command.command]
        same_param = [c for c in commands if c.param1 == command.param1 and c.command != command.command]
        loc_param = [c for c in commands if (c.param1 == command.location or c.location == command.param1) and c.command != command.command]

        # same param needs inversion
        same_param_inv = []
        for s in same_param:
            same_param_inv.append(Command(
                s.command + ' [INV]',
                s.type,
                s.param1,
                -s.x,
                -s.y,
                s.location,
                ''
            ))

        return same_location + same_param + loc_param
    elif command.type == CommandType.BETWEEN:
        return []
def find_next(command: Command, commands: list[Command]) -> list[Command]:
    if command.type == CommandType.START:
        return []
    elif command.type == CommandType.MOVE:
        same_location = [c for c in commands if c.location == command.location and c.command != command.command]
        same_param = [c for c in commands if c.param1 == command.param1 and c.command != command.command]
        loc_param = [c for c in commands if (c.param1 == command.location or c.location == command.param1) and c.command != command.command]

        # same param needs inversion
        same_param_inv = []
        for s in same_param:
            same_param_inv.append(Command(
                s.command + ' [INV]',
                s.type,
                s.param1,
                -s.x,
                -s.y,
                s.location,
                ''
            ))

        return same_location + loc_param + same_param_inv
    elif command.type == CommandType.BETWEEN:
        # math! fuck
        # 2 options and no numbers this way
        # fuck. i need numbers from deeper level
        # and if there is between again, then go deeper
        # this is that stupid graph with more math
        # maybe create tree first from tip (X or shovel) and then calculate it back
        # so basically have branch that has command(I probably wont need it)
        # branch contains children - 1 for move, 2 for between
        # maybe even better for child to contain parents - list of commands, reverse it, done
        # no, reverse wont work because of between
        # so no, full tree, and step by step go back through children to get to the tip
        # sounds stupid,  might work

        one_of_params = [c for c in commands if c.location == command.param1 or c.location == command.param2]
        same_location = [c for c in commands if c.location == command.location]

        return one_of_params + same_location

def find_reachable(command: Command, commands: list[Command], x: int, y: int) -> list[Command]:
    available_commands = commands.copy()
    available_commands.remove(command)

    next_commands = find_next(command, available_commands)
    while len(next_commands) > 0:
        c = next_commands.pop(0)
        x += c.x
        y += c.y
        print('x, y', x, y)
        find_reachable(c, available_commands, x, y)

@dataclass
class Branch:
    command: Command
    x: int
    y: int
    children: list['Branch']


def branchify(command: Command, available_commands: list[Command]) -> list[Branch]:
    if command in available_commands:
        available_commands.remove(command)
    next_commands = find_next(command, available_commands)
    result = []
    for c in next_commands:
        b = Branch(
            c,
            c.x,
            c.y,
            branchify(c, available_commands)
        )
        result.append(b)
    return result

def flatten_tree(branch: Branch, result: list[list[Branch]]) -> list[list[Branch]]:

    for k in range(1, len(branch.children)):
        for i in range(0, len(result)):
            current_path = result[i]
            result.append(current_path.copy())


    if len(branch.children) == 1:
        for r in result:

            r.append(branch.children[0])

    elif len(branch.children) == 2:
        for i in range(0, len(result), 2):
                result[i].append(branch.children[0])
                result[i + 1].append(branch.children[1])
    if (len(branch.children) == 0):
        return result

    new_result = []
    for c in branch.children:
        new_result += flatten_tree(c, result.copy())


    return new_result

def matrix_calculator(matrix: list[list[int]]) -> list[int]:
    done = False

    cols = len(matrix[0])

    result = [0] * (cols - 1)

    pivot_row = 0
    pivot_col = 0

    # order so first is not 0

    c_koef = 0
    for i in range(1, len(matrix)):
        c_koef = matrix[pivot_row][pivot_col]
        if c_koef == 0:
            matrix[pivot_row], matrix[i] = matrix[i], matrix[pivot_row]
        else:
            break

    for j in range(0, cols):
        matrix[pivot_row][j] = Fraction(matrix[pivot_row][j], c_koef)


    for i in range(1, len(matrix)):
        factor = matrix[i][pivot_col]
        for j in range(0, cols):
            matrix[i][j] -= factor * matrix[pivot_row][j]


    for p in matrix:
        print(' '.join([d.__str__() for d in p]))

    return matrix[0]




def matrix_calculator(matrix: list[list[int]]) -> list[int]:
    done = False

    rows = len(matrix)
    cols = len(matrix[0])

    result = [0] * (cols - 1)

    pivot_row = 0

    # order so first is not 0

    for pivot_col in range(cols - 1):
        for i in range(pivot_row, len(matrix)):
            if matrix[i][pivot_col] != 0:
                matrix[pivot_row], matrix[i] = matrix[i], matrix[pivot_row]
                break

        c_koef = matrix[pivot_row][pivot_col]
        if c_koef == 0:
            continue

        for j in range(0, cols):
            matrix[pivot_row][j] = Fraction(matrix[pivot_row][j], c_koef)


        for i in range(rows):
            if i == pivot_row:
                continue
            factor = matrix[i][pivot_col]
            for j in range(0, cols):
                matrix[i][j] -= factor * matrix[pivot_row][j]

        pivot_row += 1

        if pivot_row >= rows:
            break

    for p in matrix:
        print(' '.join([d.__str__() for d in p]))

    return matrix[0]

def matrix_calculator2(matrix: list[list[int]]) -> list[int]:
    rows = len(matrix)
    cols = len(matrix[0])

    result = [0] * (cols - 1)

    pivot_row = 0

    # order so first is not 0

    for pivot_col in range(cols - 2):
        for i in range(pivot_row, len(matrix)):
            if matrix[i][pivot_col] != 0:
                matrix[pivot_row], matrix[i] = matrix[i], matrix[pivot_row]
                break

        c_koef = matrix[pivot_row][pivot_col]
        if c_koef == 0:
            continue

        for j in range(0, cols):
            matrix[pivot_row][j] = Fraction(matrix[pivot_row][j], c_koef)


        for i in range(rows):
            if i == pivot_row:
                continue
            factor = matrix[i][pivot_col]

            if factor == 0:
                continue
            for j in range(0, cols):
                matrix[i][j] -= factor * matrix[pivot_row][j]

        pivot_row += 1

        if pivot_row >= rows:
            break

    for p in matrix:
        print(' '.join([d.__str__() for d in p]))

    return matrix


if __name__ == '__main__':
    lines = open_file('test_3.txt')
    # lines = open_file('test_1.txt')
    # lines = open_file('input.txt')

    commands = []
    locations = []
    defined_locations = []

    start_commands = []
    non_start_commands = []



    for line in lines:
        command = decode(line)
        if command.type == CommandType.START:
            start_commands.append(command)
        elif command.type == CommandType.MOVE:
            non_start_commands.append(command)
            inv = Command(
                command.command + '[INVERTED]',
                command.type,
                command.param1,
                -command.x,
                -command.y,
                command.location,
                ''
            )
            non_start_commands.append(inv)
            commands.append(inv)
        elif command.type == CommandType.BETWEEN:
            non_start_commands.append(command)
        commands.append(command)


    for command in commands:
        if command.type == CommandType.MOVE:
            defined_locations.append(command.location)
            defined_locations.append(command.param1)
        else:
            defined_locations.append(command.location)

    # there can be bad commands - locations do not exists
    # i have to check

    # for command in non_start_commands:
    #     if command.param1 not in defined_locations:
    #         non_start_commands.remove(command)
    #     elif command.param2 != '' and command.param2 not in defined_locations:
    #         non_start_commands.remove(command)


    # and they can be deep, like 'FQNF is between PGGD and HQM', while PGGD is not defined
    # fuck

    # wrong_commands = []
    #
    # for command in non_start_commands:
    #     if (command.param1 not in defined_locations) or (command.param2 != '' and command.param2 not in defined_locations):
    #         non_start_commands.remove(command)
    #         wrong_commands.append(command)
    #
    # print('Initial wrong commands:', len(wrong_commands))
    #
    # while len(wrong_commands) > 0:
    #     for command in wrong_commands:
    #         if (command.param1 not in defined_locations) or (command.param2 != '' and command.param2 not in defined_locations):
    #             if command.location in defined_locations:
    #                 print('removing', command.location)
    #                 defined_locations.remove(command.location)
    #                 others = [c for c in non_start_commands if c.param1 == command.location or c.param2 == command.location]
    #                 for o in others:
    #                     non_start_commands.remove(o)
    #                 wrong_commands += others
    #         wrong_commands.remove(command)


    for command in commands:
        print(command.command, command.location, command.type, command.x, command.y, command.param1, command.param2)

    # start commands are easy just put locations in, no problemo

    for command in start_commands:
        locations.append(Location(
            command.location,
            command.x,
            command.y
        ))

    # now, we can have both move and between, order can be wrong
    # so we need a cycle that will exhaust all the commands that are left
    # technically i did not even need to separate start commands
    # but it is done


    last_count = 0
    while len(non_start_commands) > 0 and last_count != len(non_start_commands):
        last_count = len(non_start_commands)
        for command in non_start_commands:
            res = process_command(command, locations)
            if res[1]:
                non_start_commands.remove(command)
                locations = res[0]

    for location in locations:
        print(location.location, location.x, location.y)


    # so about 500 commands left. Shovel found, but not X
    # main issue will be between type.

    # betweens with one  known
    bwok = [b for b in non_start_commands if b.type == CommandType.BETWEEN and next((l for l in locations if l.location == b.param1 or l.location == b.param2), None)]

    mwok = [b for b in non_start_commands if b.type == CommandType.MOVE]

    shovel = next((l for l in locations if l.location == 'SHOVEL'), None)

    print(shovel)

    for b in bwok:
        print(b)

    # some of betweens have parameters not mentioned anywhere else, prune them


    for b in bwok:
        mentions = [d for d in commands if d.location == b.location or d.location == b.param1 or d.location == b.param2]
        if len(mentions) == 1:
            print('bs', b)
            bwok.remove(b)


    print('--------------')
    for b in bwok:
        print(b)


    # so, i have to find 'giant' X
    # i assume that the coordinates of all the locations form an X
    # then it should be just average, easy
    # unless they added some noise
    # then im fucked

    count = len(locations)
    sum_x = 0
    sum_y = 0

    min_x = 99999
    min_y = 99999
    max_x = 0
    max_y = 0

    for location in locations:
        sum_x += location.x
        sum_y += location.y
        if location.x < min_x:
            min_x = location.x
        if location.y < min_y:
            min_y = location.y

        if location.x > max_x:
            max_x = location.x
        if location.y > max_y:
            max_y = location.y


    average_x = sum_x / count
    average_y = sum_y / count

    print('average x', average_x)
    print('average y', average_y)

    dif_x = max_x - min_x
    dif_y = max_y - min_y

    # img = Image.new('RGB', (dif_x + 1, dif_y + 1))
    #
    # pixels = img.load()
    #
    # for location in locations:
    #     x = max_x - location.x
    #     y = max_y - location.y
    #
    #     for w in range(-20, 20):
    #         for h in range(-20, 20):
    #             if x + w < dif_x + 1 and y + h < dif_y + 1 and x + w > 0 and y + h > 0:
    #                 pixels[x + w, y + h] = (255, 0, 0)
    #
    #
    # img.save('output.bmp')

    # nope, either im plotting wrong, or there is no X
    # another option is to draw lines
    # but how to draw lines in between? makes no sense
    # i blame stupid instructions now, there is not even an example
    # ok, instructions say X is -84,-101 from DNNBJ
    # maybe im just stupid and it is another location...


    giant_x = next((l for l in locations if l.location == 'X'), None)
    print(giant_x)


    # nope. it is in the wrong coordinates group
    # but ... maybe wrong coordinates dont have to be wrong
    # lets say i have A on 10, 10
    # and C that is +1,+1 from A
    # and A that is +1,+1 from D
    # i know D, even though it would be in wrong coords
    # so i fucked up and got lucky with part 1
    # between is difficult, but move is easy, just invert
    # lets try to start from X and move

    x_command = next((l for l in commands if l.location == 'X'), None)

    #find_reachable(x_command, commands, x_command.x, x_command.y)

    # if x_command:
    #     next_commands = [x_command]
    #     is_on_start = False
    #     while len(next_commands) > 0 and not is_on_start:
    #         command_list = ''
    #         x = 0
    #         y = 0
    #         for cmd in next_commands:
    #             next_command = cmd
    #             x += next_command.x
    #             y += next_command.y
    #             commands.remove(next_command)
    #             next_commands = find_next(next_command, commands)


    # res = branchify(x_command, commands)
    # main_branch = Branch(
    #     x_command,
    #     x_command.x,
    #     x_command.y,
    #     res
    # )
    #
    # rt = flatten_tree(main_branch, [[main_branch]])
    #
    # path_count = len(rt)
    # instruction_count = len(rt[0])
    # new_path_calcs = [(0, 0)] * path_count
    #
    #
    #
    # for i in range(instruction_count - 1, -1, -1):
    #
    #     skip = False
    #     for path_iter in range(0, path_count - 1):
    #         if (i < len(rt[path_iter])):
    #             inst = rt[path_iter][i]
    #             curr_value = new_path_calcs[path_iter]
    #             curr_x = curr_value[0]
    #             curr_y = curr_value[1]
    #             lucky = next((d for d in locations if d.location == inst.command.location), None)
    #             if lucky:
    #                 new_path_calcs[path_iter] = (lucky.x, lucky.y)
    #             elif inst.command.type == CommandType.START:
    #                 new_path_calcs[path_iter] = (inst.command.x, inst.command.y)
    #             elif (curr_x != 0 or curr_y != 0) and inst.command.type == CommandType.MOVE:
    #                 new_path_calcs[path_iter] = (curr_x + inst.command.x, curr_y + inst.command.y)
    #             elif (curr_x != 0 or curr_y != 0) and inst.command.type == CommandType.BETWEEN:
    #                 if skip:
    #                     skip = False
    #                     continue
    #                 skip = True
    #                 other_value = new_path_calcs[path_iter + 1]
    #
    #                 new_path_calcs[path_iter] = ((curr_x + other_value[0]) / 2, (curr_y + other_value[1]) / 2)
    #
    #                 new_path_calcs[path_iter + 1] = ((curr_x + other_value[0]) / 2, (curr_y + other_value[1]) / 2)
    #
    #                 step = 2
    #






    # print(new_path_calcs[0])


    # yeah, that is not working
    # maybe i could do 800 rows manually
    # probably would be faster...
    # i start wit x/shovel, that is clear
    # or not
    # fuck X
    # calculate everything
    # if i know every location i just filter
    # i had many wrong locations
    # i think it is because of inverted move commands
    # i will make a test for that and see


    # i just cant get there through map
    # linear equations + gauss elimination
    matrix = [
        [2, -1, 100],
        [-1, 2, 200]
    ]


    matrix_calculator(matrix)
    matrix = [
        [1, 0, 0, 100],
        [0, 2, 4,  20],
        [0, 1, 2,  10]
    ]


    matrix_calculator(matrix)
    matrix = [
        [0, 0, 2, 20],
        [1, 0, 3, 40]
    ]


    matrix_calculator(matrix)

    # restart


    lines = open_file('input.txt')
    instructions = []
    for line in lines:
        instructions.append(decode(line))
    names = set()

    for command in instructions:
        names.add(command.location)

        if command.param1:
            names.add(command.param1)

        if command.param2:
            names.add(command.param2)

    indices = {
        name: i
        for i, name in enumerate(sorted(names))
    }

    print(indices)
    matrix = []

    for command in instructions:
        row = [0] * (len(indices) + 2)

        match command.type:
            case CommandType.START:
                row[indices[command.location]] = 1
                row[-2] = command.x
                row[-1] = command.y

            case CommandType.MOVE:
                row[indices[command.location]] += 1
                row[indices[command.param1]] -= 1
                row[-2] = command.x
                row[-1] = command.y

            case CommandType.BETWEEN:
                row[indices[command.location]] += 2
                row[indices[command.param1]] -= 1
                row[indices[command.param2]] -= 1

        matrix.append(row)

    print(len(matrix))
    print(len(matrix[0]))

    matrix = matrix_calculator2(matrix)

    x_col = indices['X']

    for row in matrix:
        if row[x_col] != 1:
            continue

        if all(
                value == 0
                for i, value in enumerate(row[:-2])
                if i != x_col
        ):
            print('X:', row[-2], row[-1])
            break
    else:
        print('X fail')