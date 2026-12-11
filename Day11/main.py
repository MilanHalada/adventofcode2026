import re

def open_file(file_name):
    file = open(file_name)
    return file.read().splitlines()

START_REGEX = r'acc = ([\w]+|[-\d]*) [\+\-] ([\w]+|[-\d]*)[ if acc ]*([<>]*)[ ]*([-\d]*)'



def parse(line: str) -> tuple:
    match = re.search(START_REGEX, line)
    if not match:
        raise ValueError('Invalid line format')

    return (match.group(1), match.group(2), match.group(3), match.group(4))

def execute(acc: int, params: tuple) -> int:
    is_run = True
    # has condition?
    if params[2] != '':
        val = int(params[3])
        if params[2] == '<':
            is_run = acc < val
        elif params[2] == '>':
            is_run = acc > val

    if (is_run):
        # which type?
        if (params[0] == 'acc'):
            val = int(params[1])
            acc += val
        elif (params[1] == 'acc'):
            val = int(params[0])
            acc = val - acc

    return acc

def reverse_execute(acc: tuple[int, int], params: tuple) -> list[tuple[int, int]]:
    old_acc = acc
    old_lo = acc[0]
    old_hi = acc[1]
    result = []
    lo = old_lo
    hi = old_hi
    # which type?
    if (params[0] == 'acc'):
        val = int(params[1])
        lo -= val
        hi -= val
    elif (params[1] == 'acc'):
        val = int(params[0])
        lo, hi = val - hi, val - lo

    # has condition?
    if params[2] == '<':
        val = int(params[3])
        result.append((lo, min(hi, val - 1)))
        result.append((max(old_lo, val), old_hi))

    elif params[2] == '>':
        val = int(params[3])
        result.append((max(lo, val + 1), hi))
        result.append((old_lo, min(old_hi, val)))

    else:
        result.append((lo, hi))

    return [(lo, hi) for lo, hi in result if lo <= hi]

def merge_intervals(intervals):
    result = []

    for lo, hi in sorted(intervals):
        if result and lo <= result[-1][1] + 1:
            old_lo, old_hi = result[-1]
            result[-1] = (old_lo, max(old_hi, hi))
        else:
            result.append((lo, hi))

    return result

if __name__ == '__main__':
    lines = open_file('input.txt')

    acc = 2026
    print(acc)

    for line in lines:
        params = parse(line)
        acc = execute(acc, params)

        print(acc)

    options = [(2026, 2026)]

    print('-----------------------------')
    for step in range(len(lines) - 1, -1, -1):
        line = lines[step]
        params = parse(line)
        next_options = set()

        for option in options:
            next_options.update(reverse_execute(option, params))
        options = merge_intervals(next_options)
        print('step:', step)
        print('options:', len(options))
        minimum = options[0][0]
        maximum = options[-1][1]
        span = maximum - minimum + 1

        count = sum(hi - lo + 1 for lo, hi in options)

        print('intervals:', len(options))
        print('options:', count)
        print('range:', minimum, maximum)
        print('density:', count / span)

    print(sum(hi - lo + 1 for lo, hi in options))