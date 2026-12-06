import math
from dataclasses import dataclass


def open_file(file_name):
    file = open(file_name, 'r')
    return file.read().splitlines()


# map out every node, 4 of them only have 2 connection = corners
# some have 3 connection = edges
# should be able to tell square size from that, and possibly create empty square
# then fill it
# sounds too eazy, i will fuck up in a new and original way

# when parsing maybe create all connections first, even duplicates - 1<->2 = 2<->1

# again finding a path throug a tree
# i have nodes with neighbours, i can go from one corner to next through edges?
# or i have orner and 2 edges. there should be just a single possible inner part
# i add inner part. Next only 1 possible edge for each side, and one inner part again.
# now i look for an inner part with 2 known already
# if i remove from available list and only continue this way, i should get to middle
# i dont have to finish full, from edges i kow where middle is

# 2 dimensional array, 1 random corner as start, continue, ez


@dataclass
class Node:
    value: str
    neighbour_count: int
    neighbours: list['Node']
    coords: int = 0

def add_connections(value, connections):
    result = []
    for con in connections:
        result.append([value, con])
        result.append([con, value])
    return result

def parse_line(line, existing_connections) -> list[Node]:
    arr = line.split('-')
    arr2 = arr[1].split(',')

    connections = add_connections(arr[0], arr2)

    for connection in connections:
        exists = next((c for c in existing_connections if c.value == connection[0]), None)
        if exists is not None:
            exists.neighbour_count += 1
            exists.neighbours.append(connection[1])
        else:
            existing_connections.append(Node(
                connection[0],
                1,
                [connection[1]]
            ))

    return existing_connections

corners = []
edges = []
inner = []

cords = []
def find_corner(neighbours: list[int]):
    for neighbour in neighbours:
        exists = next((c for c in corners if c.value == neighbour), None)
        if exists is not None:
            corners.remove(exists)
            return exists
    return None

def find_edge(neighbours: list[int]):
    for neighbour in neighbours:
        exists = next((c for c in edges if c.value == neighbour), None)
        if exists is not None:
            edges.remove(exists)
            return exists
    return None

def find_inner(neighbours: list[int], neighbours2: list[int]):
    for neighbour in neighbours:
        for neighbour2 in neighbours2:
            exists = next((c for c in inner if c.value == neighbour and c.value == neighbour2), None)
            if exists is not None:
                inner.remove(exists)
                return exists
    return None

def get_all_nodes(matrix: list[list[Node]]) -> list[Node]:
    result = []
    for row in matrix:
        result += row
    return result


def matrix_flip(matrix,direction):
    temp = matrix.copy()
    if direction =='h':
        for i in range(0,len(temp),1):
                temp[i].reverse()
    elif direction == 'v':
        temp.reverse()
    elif direction == 'd':
        for i in range(0, len(temp) ,1):
            for j in range(0, i, 1):
                if i != j:
                    t = temp[i][j]
                    temp[i][j] = temp[j][i]
                    temp[j][i] = t

    return temp


id1_x = 47
id1_y = 30
id2_x = 29
id2_y = 59
id3_x = 56
id3_y = 35

# id1_x = 11
# id1_y = 20
# id2_x = 10
# id2_y = 22
# id3_x = 12
# id3_y = 20
# id7_x = 12
# id7_y = 22

# tan2 = (20 - 22) / (11 - 10)
# tan3 = (20 - 20) / (20 - 12)

should_dir_1_2_x = id1_x - id2_x
should_dir_1_2_y = id1_y - id2_y
should_dir_1_3_x = id1_x - id3_x
should_dir_1_3_y = id1_y - id3_y

def flipper(matrix):
    temp = matrix.copy()
    all_nodes = get_all_nodes(temp)
    side_length = len(temp[0])


    node_1 = next((n for n in all_nodes if n.value == '1'), None)
    node_2 = next((n for n in all_nodes if n.value == '2'), None)
    node_3 = next((n for n in all_nodes if n.value == '3'), None)
    node_2026 = next((n for n in all_nodes if n.value == '2026'), None)

    idx_1 = all_nodes.index(node_1)
    idx_2 = all_nodes.index(node_2)
    idx_3 = all_nodes.index(node_3)

    idx_2026 = all_nodes.index(node_2026)




    decoded_coords_1_x = idx_1 % side_length
    decoded_coords_1_y = math.floor(idx_1 / side_length)

    print(node_1, decoded_coords_1_x, decoded_coords_1_y)

    decoded_coords_2_x = idx_2 % side_length
    decoded_coords_2_y = math.floor(idx_2 / side_length)

    print(node_2, decoded_coords_2_x, decoded_coords_2_y)

    decoded_coords_3_x = idx_3 % side_length
    decoded_coords_3_y = math.floor(idx_3 / side_length)

    print(node_3, decoded_coords_3_x, decoded_coords_3_y)
    # if they do then it is easy part 2 - coordinates for value 2026 - i need full map for that probably
    # print(result[id1_y][id1_x].value)
    # print(result[id2_y][id2_x].value)
    # print(result[id3_y][id3_x].value)

    # diff_x = decoded_coords_1_x - id1_x
    # diff_y = decoded_coords_1_y - id1_y
    #
    # diff_x_2 = decoded_coords_2_x - diff_x
    # diff_y_2 = decoded_coords_2_y - diff_y
    #
    # diff_x_3 = decoded_coords_3_x - diff_x
    # diff_y_3 = decoded_coords_3_y - diff_y
    #
    # diff_x_7 = decoded_coords_7_x - diff_x
    # diff_y_7 = decoded_coords_7_y - diff_y

    print('2: ', decoded_coords_2_x, decoded_coords_2_y)
    print('3: ', decoded_coords_3_x, decoded_coords_3_y)

    # print('2: ', diff_x_2, diff_y_2, 'should be', id2_x, id2_y)
    # print('3: ', diff_x_3, diff_y_3, 'should be', id3_x, id3_y)
    # print('7: ', diff_x_7, diff_y_7, 'should be', id7_x, id7_y)

    redo = False

    # checking orientation seems fucked
    # i got 3 points I either need to flip or rotate, or both
    # when to do what?
    # my idea is get one point right by flipping
    # then if other is still not right, flip diagonaly
    # sound so stupid it might just work

    # if diff_x_2 != id2_x:
    #     temp = matrix_flip(matrix, 'v')
    #     redo = True
    # else:
    #     if diff_y_2 != id2_y:
    #         temp = matrix_flip(matrix, 'h')
    #         redo = True
    #     else:
    #         if diff_x_3 != id3_x or diff_y_3 != id3_y:
    #             temp = matrix_flip(matrix, 'd')
    #             redo = True


    # nope it wont, because i calculated diff and i dont know if 1 is on right position
    # so i need to get position without knowing  diff
    # which sucks
    # this is math thing, right?
    # triangles?
    # vectors! it has to be vectors
    # so when vector 1->2 goes other direction than 11,20 -> 10,22 i have to do the flipendo
    # and how i know direction? MATH AND TRIANGLES!
    # tan x = (20 - 22) / (10 - 11) maybe?
    # should be same as tan x of my coords
    #
    # tan2_t = (decoded_coords_1_y - decoded_coords_2_y) / (decoded_coords_1_x - decoded_coords_2_x)
    # tan3_t = (decoded_coords_1_y - decoded_coords_3_y) / (decoded_coords_1_x - decoded_coords_3_x)
    #
    # print('tan2 is', tan2_t, 'should be', tan2)
    # print('tan3 is', tan3_t, 'should be', tan3)
    #
    # if (tan2 < 0 and tan2_t > 0) or (tan2 > 0 and tan2_t < 0):
    #     temp = matrix_flip(temp, 'h')
    #     redo = True

    # or not. maybe just differences should be fine

    direction_1_2_x =  decoded_coords_1_x - decoded_coords_2_x
    direction_1_2_y =  decoded_coords_1_y - decoded_coords_2_y
    direction_1_3_x =  decoded_coords_1_x - decoded_coords_3_x
    direction_1_3_y =  decoded_coords_1_y - decoded_coords_3_y


    print('dir 1->2 x is', direction_1_2_x, 'should be', should_dir_1_2_x)
    print('dir 1->2 y is', direction_1_2_y, 'should be', should_dir_1_2_y)
    print('dir 1->3 x is', direction_1_3_x, 'should be', should_dir_1_3_x)
    print('dir 1->3 y is', direction_1_3_y, 'should be', should_dir_1_3_y)

    diff_x = decoded_coords_1_x - id1_x
    diff_y = decoded_coords_1_y - id1_y

    decoded_coords_7_x = idx_2026 % side_length
    decoded_coords_7_y = math.floor(idx_2026 / side_length)

    print('2026', decoded_coords_7_x - diff_x, decoded_coords_7_y - diff_y)


    if (direction_1_2_x > 0 and should_dir_1_2_x < 0) or (direction_1_2_x < 0 and should_dir_1_2_x > 0):
        temp = matrix_flip(temp, 'h')
        redo = True
    elif (direction_1_2_y > 0 and should_dir_1_2_y < 0) or (direction_1_2_y < 0 and should_dir_1_2_y > 0):
        temp = matrix_flip(temp, 'v')
        redo = True
    elif (direction_1_3_x > 0 and should_dir_1_3_x < 0) or (direction_1_3_x < 0 and should_dir_1_3_x > 0):
        temp = matrix_flip(temp, 'd')
        redo = False


    for x in temp:
        print(' '.join([n.value for n in x]))

    return (temp, redo)



if __name__ == '__main__':
    lines = open_file('input.txt')
    print(lines)
    connections = []
    for line in lines:
        connections = parse_line(line, connections)


    sorted_list = sorted(connections,
                         key=lambda x: x.neighbour_count)


    print(sorted_list)

    corners = [c for c in sorted_list if c.neighbour_count == 2]

    print(len(corners))

    edges = [c for c in sorted_list if c.neighbour_count == 3]

    print(len(edges))

    inner = [c for c in sorted_list if c.neighbour_count == 4]

    print(len(inner))

    side_length = int(len(edges) / 4 + 2)
    print('side length: ', side_length)

    target = math.floor(side_length / 2)

    print('target: ', target, ',', target)

    result = []
    all_nodes = []

    for x in range(side_length):
        for y in range(side_length):
            node = corners[0]
            if x == 0:
                result.append([])
                if y == 0:
                    corners.remove(node)
                else:
                    if y == side_length - 1:
                        node = find_corner(result[y - 1][0].neighbours)
                    else:
                        node = find_edge(result[y - 1][0].neighbours)
            else:
                if x == side_length - 1:
                    if y == side_length - 1 or y == 0:
                        node = find_corner(result[y][x - 1].neighbours)
                    else:
                        node = find_edge(result[y][x - 1].neighbours)
                else:
                    if y == side_length - 1 or y == 0:
                        # if x == side_length - 1:
                        #     node = find_corner(result[y][x - 1].neighbours)
                        # else:
                        node = find_edge(result[y][x - 1].neighbours)
                    else:
                        if x == side_length - 1:
                            node = find_corner(result[y][x - 1].neighbours)
                        else:
                            node = find_inner(result[y][x - 1].neighbours, result[y - 1][x].neighbours)


            node.coords = y * side_length + x
            result[y].append(node)
            all_nodes.append(node)




    print(result)
    print(result[target][target].value)

    print(len(result), len(result[0]))

    for x in result:
        print(' '.join([n.value for n in x]))


    # looking for specific values 1-2, they should have coordinates like this
    # they dont start at 0,0 - find 1 and get diff

    # 1 coordinate should be right, wrong decides which axis to flip


    blag = flipper(result)

    while blag[1]:
        blag = flipper(blag[0])

    # if diff_x_3 != id3_x:
    #     flipped_matrix = matrix_flip(result, 'h')
    #
    # if diff_y_3 != id3_y:
    #     flipped_matrix = matrix_flip(result, 'v')




