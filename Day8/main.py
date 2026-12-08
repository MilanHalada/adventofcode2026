import math

seed_1 = 'abcde'
pass_start_1 = 60
pass_length_1 = 8

seed_2 = 'nhvfdcbj'
pass_start_2 = 1241
pass_length_2 = 16

add = 100000000000000

# n * (n + 1) / 2 = target
# 2 * target = sqr(n) + n
# 0 = sqr(n) + n - 2 * target
# n = (-1 + sqrt(8 * target + 1)) / 2
def count_steps(target):
    if target < 0: return 0
    steps = math.floor((-1 + math.sqrt(8 * target + 1)) / 2)

    return steps

def step_end(step):
    start = step * (step + 1) / 2
    return int(start)


# step 1 -  1 is 1
# step 2 -  1 is 3, 2 is 2
# step 3 -  1 is 5, 2 is 4, 3 is 3
# step 4 -  1 is 3, 2 is 1, 3 is 5, 4 is 4
# step 5 -  1 is 1, 2 is 2, 3 is 3, 4 is 1, 5 is 5
# step 6 -  1 is 3, 2 is 4, 3 is 5, 4 is 2, 5 is 3, 6 is 1
# step 7 -  1 is 1, 2 is 3, 3 is 3, 4 is 4, 5 is 5, 6 is 2, 7 is 3


# step 1 -  1 is 1 = before + char_position + (step - 1) = 0 + 1 + 0
# step 2 -  1 is 3, 2 is 2  = before + 1 + (step - 1) = 1 + 1 + 1,
# step 3 -  1 is 5, 2 is 4, 3 is 3
# step 4 -  1 is 3, 2 is 1, 3 is 5, 4 is 4
# step 5 -  1 is 1, 2 is 2, 3 is 3, 4 is 1, 5 is 5
# step 6 -  1 is 3, 2 is 4, 3 is 5, 4 is 2, 5 is 3, 6 is 1
# step 7 -  1 is 1, 2 is 3, 3 is 3, 4 is 4, 5 is 5, 6 is 2, 7 is 3

# it is reversed so maybe position + (pass_length - pass_position)
# lets call it G = position_in_seed + (pass_length - pass_position)



if __name__ == '__main__':

    # orig_seed = seed_1
    #
    # start = pass_start_1 + add
    # end = start + pass_length_1
    #
    # buffer = ''
    #
    # current_start = 0
    # current_count = 1
    #
    # seed_len = len(seed_1)
    #
    # steps = count_steps(end - len(seed_1))
    #
    # for i in range(steps):
    #     buffer = seed_1[current_start:current_start + current_count]
    #     reversed_buffer = reversed(buffer)
    #     added_this_step = ''.join(reversed_buffer)
    #     before_this_step = seed_1
    #     seed_1 += added_this_step
    #     current_start += 1
    #     current_count += 1
    #     print('step ', i + 1, ': ', seed_1)
    #
    #     print('separated: ', orig_seed, ' ', before_this_step[len(orig_seed):], ' ', added_this_step)
    #
    #
    #
    #
    #
    # res = seed_1[start - 1:end - 1]
    #
    # print(res)

    # for part 2 it is impossible to use string
    # i need to get the algorythm how each char is generated
    # i got position, step, and seed
    # current idea is to iterate through steps for each password character position
    # so i make cycle for pass characters
    # in each there will be cycle for steps





    # lets say i want 1 char pass from position 6
    # that is step 2(?) from count_steps - but really step 1
    # position 8 is step 2 (3 from count_steps)

    # lets iterate through steps again
    # 1: a = 6 is 1, was not in prev step
    # 2: c = 7 is 3 was not in prev step
    # 2: b = 8 is 2 was not in prev step,
    # 3: e = 9 is 5 was not in prev step
    # 3: d = 10 is 4 was not in prev step
    # 3: c = 11 is 7 which was 3 in prev step
    # 4: c = 12 is 11 is 7 is 3 in prev step
    # 4: a = 13 is 6 is 1
    # 4: e = 14 is 9 is 5
    # 4: d = 15 is 10 is 4
    # 5: e = 16 is 14 is 10 is 5
    # 5: b = 17 is 8 is 2
    # 5: c = 18 is 12 is 11 is 7 is 3

    # nope. lets try where were they taken from
    # 1: a = 1 = 6 <- 1 total seed length is seed + step
    # 2: c = 2 = 7 <- 3 sl = seed + 2 + 1, position is step + (step - pass_position)
    # 2: b = 3 = 8 <- 2 2*2 - 2
    # 3: e = 4 = 9 <- 5 sl = seed + 3 + 2 + 1, position = 2 * 3 - 1
    # 3: d = 5 = 10 <- 4, position = 3 + 3 - 2, 2 * 3 - 2
    # 3: c = 6 = 11 <- 3, posititon = 3 + 3 - 3, 2 * 3 - 3
    # 4: c = 7 = 12 <- 7 sl = seed + 4 + 3 + 2 + 1, position = 4 + 4 - 1
    # 4: a = 8 = 13 <- 6, 4 + 4 - 2
    # 4: e = 9 = 14 <- 5, 4 + 4 - 3
    # 4: d = 10 = 15 <- 4, 4 + 4 - 4
    # 5: e = 11 = 16 <- 9, 5 + 5 - 1
    # 5: b = 12 = 17 <- 8
    # 5: c = 13 = 18 <- 7 10 - 3
    # 5: a = 14 = 19 <- 6 5 + 5 - 4
    # 5: e = 15 = 20 <- 5

    curr_seed = seed_2

    start = pass_start_2 + add
    end = start + pass_length_2

    buffer = seed_2

    current_start = 0
    current_count = 1

    seed_len = len(seed_2)

    steps = count_steps(end - len(seed_2))
    for i in range(20):
        print('steps for', i + 1 + seed_len, ':', count_steps(i) + 1)

    result = []

    for position in range(start, end):
        orig_position = position
        while position - 1 >= seed_len:
            char_step = count_steps(position - seed_len - 1) + 1
            step_e = step_end(char_step) + seed_len
            step_s = step_e - char_step + 1
            pass_position = position - step_s + 1
            position = 2 * char_step - pass_position

        res = seed_2[position - 1]
        print('position', orig_position, ':', res)
        result.append(res)

    print(''.join(result))






