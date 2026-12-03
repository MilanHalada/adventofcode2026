


def open_file(fileName):
    file = open(fileName, 'r')
    return file.read()



# get corners of square with width w <= max_width
# move square from x = 0 to x = max_width - w by 1 step
# same for height
# lower width by 1 and repeat


def square_count(map_size, rows):
    count = 0
    for side_len in range(1, map_size + 1):
        #print(i, end=' ')
        max_x = map_size - side_len
        for x in range(max_x):
            for y in range(max_x):
                if is_square(x, y, side_len, rows):
                    count += 1
    return count

# rotation - rotated square is a square that has all 'corners' moved by 1 in same direction
# cant be done on 1x1 square, max is max_width square, rotation can be 0(not rotated) to width - 1

def rotated_square_count(map_size, rows):
    count = 0
    for side_len in range(1, map_size + 1):
        #print(i, end=' ')
        max_x = map_size - side_len
        for x in range(max_x):
            for y in range(max_x):
                for rotation in range(0, side_len):
                    if is_rotated_square(x, y, rotation, side_len, rows):
                        count += 1
    return count


def is_square(x, y, side_len, rows):
    #print('is_square: ', x, y, side_len, len(rows))
    top_left = rows[y][x]
    top_right = rows[y][x + side_len]
    bottom_left = rows[y + side_len][x]
    bottom_right = rows[y + side_len][x + side_len]

    return top_left == top_right == bottom_left == bottom_right == '#'

def is_rotated_square(x, y, rotation, side_len, rows):
    #print('is_square: ', x, y, rotation, side_len, len(rows))
    if rotation >= side_len:
        return False

    #print('top_left[', x + rotation, ', ', y, ']')
    #print('top_right[', x + side_len + rotation, ', ', y, ']')
    #print('bottom_left[', y + side_len + rotation, ', ', x, ']')
    #print('bottom_right[', y + side_len + rotation, ', ', x, ']')


    top_left = rows[y][x + rotation]
    top_right = rows[y + rotation][x + side_len]
    bottom_right = rows[y + side_len][x + side_len - rotation]
    bottom_left = rows[y + side_len - rotation][x]

    result = top_left == top_right == bottom_left == bottom_right == '#'
    #print('is_rotated_square: ', x, y, rotation, side_len, len(rows), result)
    return result


if __name__ == '__main__':
    for file in [
        #'test_1.txt',
        #'test_2.txt',
        #'test_3.txt',
        #'test_4.txt',
        #'test_rotation_1.txt',
        #'test_rotation_2.txt',
        #'test_rotation_3.txt',
        #'test_rotation_4.txt',
        #'test_rotation_5.txt',
        'input.txt'
    ]:
        data = open_file(file)
        #print(data)

        rows = data.split('\n')
        charCount = len(rows[0])
        if (len(rows) != charCount):
            raise 'not square map'

        print(file, ': ', rows)

        count = rotated_square_count(charCount, rows)
        print('count: ', count)




