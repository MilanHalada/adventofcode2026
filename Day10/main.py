import sys
from dataclasses import dataclass, field
from collections import deque


def open_file(file_name):
    file = open(file_name, 'r')
    return file.read().splitlines()








@dataclass
class Tile:
    index: int
    char: str

    neighbors: list[int]

@dataclass
class Path:
    instructions: str
    current_tile: Tile
    start_index: int
    history: list[int] = field(default_factory=list)
    reached_target: bool = False
    last_tile: Tile | None = None




def get_neighbors(index: int, max_width: int, max_height: int) -> list[int]:
    result = []
    if index % max_width - 1 >= 0:
        # on left
        result.append(index - 1)
    else:
        result.append(-1)
    if index % max_width + 1 < max_width:
        # on right
        result.append(index + 1)
    else:
        result.append(-1)
    if index - max_width >= 0:
        # on top
        result.append(index - max_width)
    else:
        result.append(-1)
    if index + max_width < max_height * max_width:
        # on bottom
        result.append(index + max_width)
    else:
        result.append(-1)
    return result

def get_delta(current_index: int, instruction: str, max_width: int, max_height: int) -> int:
    delta = 0

    if instruction == 'R':
        if current_index % max_width + 1 < max_width:
            delta += 1
    elif instruction == 'L':
        if current_index % max_width - 1 >= 0:
            delta -= 1
    elif instruction == 'U':
        if current_index - max_width >= 0:
            delta -= max_width
    elif instruction == 'D':
        if current_index + max_width < max_height * max_width:
            delta += max_width

    return delta


def get_instruction(last_index: int, current_index: int) -> str:
    if current_index - last_index == -1:
        return 'L'
    elif current_index - last_index == 1:
        return 'R'
    elif current_index - last_index > 1:
        return 'D'
    elif current_index - last_index < 1:
        return 'U'
    else:
        return 'X'




def read_maps(file_name) -> list[list[str]]:
    lines = open_file(file_name)
    maps = [[] * 1]
    for line in lines:
        if not line.startswith('#'):
            maps.append([])
        else:
            if len(line) > 0:
                maps[-1].append(line)

    return maps

def pathing(path: Path, tiles: list[Tile], ignore_history: bool = False) -> list[Path]:
    if path.current_tile.char == 'S':
        path.reached_target = True
        return [path]

    neighbors = path.current_tile.neighbors.copy()
    if path.last_tile and path.last_tile.index in neighbors:
        neighbors.remove(path.last_tile.index)


    neighbors = [n for n in neighbors if (tiles[n].char == '.' or tiles[n].char == 'S') and (n not in path.history or ignore_history)]

    count_neighbors = len(neighbors)
    if count_neighbors == 0:
        # path ended
        return []
    elif count_neighbors == 1:
        # only one way
        instruction = get_instruction(path.current_tile.index, neighbors[0])
        path.instructions = path.instructions + instruction
        path.last_tile = path.current_tile
        path.current_tile = tiles[neighbors[0]]
        path.history.append(path.current_tile.index)
        return [path]
    else:
        # branching
        result = []
        for i in range(0, count_neighbors):
            instruction = get_instruction(path.current_tile.index, neighbors[i])
            p = Path(
                start_index = path.start_index,
                instructions = path.instructions + instruction,
                current_tile = tiles[neighbors[i]],
                last_tile = path.current_tile,
            )
            p.history = path.history.copy() + [neighbors[i]]
            result.append(p)
        return result




if __name__ == '__main__':

    maps = read_maps('input.txt')

    total_counts = []


    # part 1
    # for map in maps:
    #     instructions_sum = 0
    #     width = len(map[0])
    #     height = len(map)
    #
    #     tiles = []
    #
    #     for y in range(height):
    #         for x in range(width):
    #             index = y * width + x
    #
    #             char = map[y][x]
    #             tiles.append(Tile(
    #                 index = index,
    #                 char = char,
    #                 neighbors = get_neighbors(index, width, height),
    #             ))
    #
    #     robots = [t for t in tiles if t.char == '@']
    #     targets = [t for t in tiles if t.char == 'S']
    #
    #
    #     for robot in robots:
    #         paths = []
    #         last_index = -1
    #         current_index = robot.index
    #         current_tile = robot
    #
    #         next_paths = []
    #
    #         for neighbor in robot.neighbors:
    #             if tiles[neighbor].char == '.' or tiles[neighbor].char == 'S':
    #                 next_paths.append(Path(
    #                     start_index = robot.index,
    #                     instructions = get_instruction(robot.index, neighbor),
    #                     current_tile = tiles[neighbor],
    #                     last_tile = robot,
    #                     history = [robot.index]
    #                 ))
    #
    #         success_paths = []
    #         new_paths = len(next_paths)
    #         while new_paths > 0:
    #             next_path = next_paths.pop(0)
    #             if next_path.reached_target:
    #                 success_paths.append(next_path)
    #                 new_paths -= 1
    #                 continue
    #             else:
    #                 next_paths += pathing(next_path, tiles)
    #                 new_paths = len(next_paths)
    #
    #         best = sorted(success_paths, key=lambda x: len(x.instructions))[0]
    #         print(best)
    #
    #         instructions_sum += len(best.instructions)
    #
    #     total_counts.append(instructions_sum)
    #
    # total = 1;
    # for cnt in total_counts:
    #     print(cnt)
    #     total *= cnt
    #
    # print(total)

    # part 2
    # there has to be at least one robot moving. If there is a wall, robot hitting it stays on the same place
    # others move

    for map in maps:
        instructions_sum = 0
        width = len(map[0])
        height = len(map)

        tiles = []

        for y in range(height):
            for x in range(width):
                index = y * width + x

                char = map[y][x]
                tiles.append(Tile(
                    index=index,
                    char=char,
                    neighbors=get_neighbors(index, width, height),
                ))

        robot_tiles = [t for t in tiles if t.char == '@']
        targets = [t for t in tiles if t.char == 'S']

        robots = []

        for rt in robot_tiles:
            robots.append(Path(
                start_index = rt.index,
                current_tile = rt,
                instructions = '',
                history = []
            ))

        is_stuck = False
        forced_instruction = ''
        success_pats = []
        all_safe = False

        last_indexes = [-1] * len(robots)
        current_indexes = [-1] * len(robots)
        current_tiles = []
        are_stuck = [False] * len(robots)

        all_next_paths = []
        all_new_paths = []


        history = []
        history_row = []
        for r in range(len(robots)):
            history_row.append(robots[r].current_tile.index)
        history.append(history_row)


        success_paths = []


        start_indexes = tuple(t.current_tile.index for t in robots)

        frontier = deque([(start_indexes, 0, '')])

        paths = [[start_indexes]]
        visited = {start_indexes}


        def get_next(current_indexes):
            next_indexes = []

            for i, instruction in enumerate('LRUD'):
                indexes = []

                for c in current_indexes:
                    ni = tiles[c].neighbors[i]

                    if ni == -1 or tiles[ni].char == '#':
                        indexes.append(c)
                    else:
                        indexes.append(ni)

                indexes = tuple(indexes)

                if indexes != current_indexes:
                    next_indexes.append((indexes, instruction))

            return next_indexes


        while frontier:
            current_indexes, steps, instructions = frontier.popleft()

            if all(tiles[index].char == 'S' for index in current_indexes):
                print('solved in', steps, 'steps')
                print('instructions:', instructions)
                total_counts.append(steps)
                break

            next_indexes = get_next(current_indexes)

            for state, instruction in next_indexes:
                if state not in visited:
                    visited.add(state)

                    frontier.append((
                        state,
                        steps + 1,
                        instructions + instruction
                    ))

    total = 1
    for cnt in total_counts:
        print(cnt)
        total *= cnt

    print(total)

