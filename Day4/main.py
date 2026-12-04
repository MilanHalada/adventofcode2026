import math
from collections import Counter

def open_file(file_name):
    data = open(file_name, 'r')
    return data.read().splitlines()

# read lines, find shortest repetition, repeat repetition
# each character is a instruction, lovest amount of instructions win
# total length is always length of line
# ? char can be any char

def one_instruction_possible(line: str):
    line_length = len(line)

    counter = Counter(line.replace('?', ''))
    items = counter.most_common()

    return len(items) <= 1

# brute force - 1 instruction already tested, start with 2, check next 2
# if same, continue checking until end
# if not same, go for 3 instructions, 4, 5, ...
# if length - 1 instructions are not working, return length
# last repetition can be trimmed because of line length

def find_repetition(line: str):
    line_length = len(line)
    if line_length == 2:
        return line
    for cur_rep_len in range(2, line_length - 1):
        cur_rep = line[:cur_rep_len]
        pot_rep_cnt = math.floor(line_length / cur_rep_len)
        mod = line_length % cur_rep_len
        check_len = line_length
        if mod != 0:
            check_len = mod

        print(line_length, cur_rep, pot_rep_cnt, mod)
        if mod != 0:
            pot_rep_cnt += 1

        found = True
        for i in range(1, pot_rep_cnt):
            start = i * cur_rep_len
            cur_check = line[start:start + cur_rep_len]
            same = compare_repetition(cur_rep, cur_check, check_len)
            print(start, i, cur_rep, cur_check, same)
            if not same:
                found = False
                break
        if found:
            return cur_rep


    return line



def find_repetition2(line: str):
    line_length = len(line)
    if line_length == 2:
        return line_length
    for cur_rep_len in range(2, line_length):
        arr = split_line(line, cur_rep_len)

        #print(line_length, cur_rep_len, arr)

        if compare_arr(arr, cur_rep_len):
            return cur_rep_len

    return line_length

# [not working] compare strings - if one contains ? put a ? into other on the same position
def compare_repetition(rep: str, check: str, check_len: int):
    for i in range(check_len):
        rep_char = rep[i:i+1]
        check_char = check[i:i+1]
        if rep_char != '?':
            if check_char != '?':
                if rep_char != check_char:
                    return False

    return True

# split string into x substrings - compare each char position, if not same then false, if same or one is ? then true
def split_line(line: str, length: int):
    arr = []
    line_length = len(line)
    count = math.floor(line_length / length)
    mod = line_length % length
    for i in range(0, count):
        arr.append(line[i * length:(i + 1) * length])

    if mod != 0:
        #print('mod add', line_length, mod, line[line_length - mod:])
        arr.append(line[line_length - mod:])

    return arr

def compare_arr(arr: list, length: int):
    for i in range(0, length):
        check_str = ''
        for j in range(0, len(arr)):
            if i < len(arr[j]):
                check_str += arr[j][i]

        counter = Counter(check_str.replace('?', ''))
        items = counter.most_common()

        #print('compare_arr', arr, length, check_str, items, )

        if len(items) > 1:
            return False

    return True

if __name__ == '__main__':
    lines = open_file('input.txt')
    instruction_count = 0
    for line in lines:
        print(line)
        if one_instruction_possible(line):
            print('Result:', 1, instruction_count)
            instruction_count += 1
            continue
        instructions_len = find_repetition2(line)
        print('Result:', instructions_len, instruction_count)
        instruction_count += instructions_len


    print('Total: ', instruction_count)

    big_line = ''.join(lines)
    big_total = find_repetition2(big_line)

    print('Result2:', big_total)
