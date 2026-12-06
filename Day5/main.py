from dataclasses import dataclass
from enum import Enum
from typing import Optional
from collections import Counter

import math


def open_file(file_name):
    file = open(file_name, 'r')
    return file.read()

def split_instructions(instruction_row: str):
    instructions = (instruction_row
                    .replace('[', '')
                    .replace(']', '')
                    .split(' '))
    return instructions



# i have to run through all instruction combinations to see what numbers they will produce
# i can use at most 3 buttons, using least buttons possible for every number is not in the assignment, but i will do it that way
# microwave starts with 0, so some instructions are not changing the value at all, maybe group them, they are useless as starting instruction
# result is sum of numbers, ignore 0


class Operation(Enum):
    APPEND = 1
    MULTIPLY = 2
    DIVIDE = 3
    REPLACE = 4
    OCT = 5
    REMOVE = 6

@dataclass
class Instruction:
    string_representation: str
    operation: Operation
    value1: Optional[int] = None
    value2: Optional[int] = None
    is_non_starting: bool = False

    def __str__(self) -> str:
        return self.string_representation


def parse_instruction(instruction: str) -> Instruction:
    if instruction[0] == '*':
        return Instruction(instruction,
                           Operation.MULTIPLY,
                           int(instruction[1:]),
                           None,
                           True)

    if instruction[0] == '/':
        return Instruction(instruction,
                           Operation.DIVIDE,
                           int(instruction[1:]),
                           None,
                           True)

    if instruction[0] == 'o':
        return Instruction(instruction,
                           Operation.OCT,
                           None,
                           None,
                           True)
    if instruction[0] == 'b':
        return Instruction(instruction,
                           Operation.REMOVE,
                           None,
                           None,
                           True)
    if len(instruction) > 1 and instruction[1] == '-':
        values = instruction.split('->')
        value1 = int(values[0])
        value2 = int(values[1])


        return Instruction(instruction,
                           Operation.REPLACE,
                           value1,
                           value2,
                           value1 != 0)

    return Instruction(instruction,
                       Operation.APPEND,
                       int(instruction),
                       None,
                       False)



def process_instruction(start_value: int, instruction: Instruction) -> int:
    result = 0;
    match instruction.operation:
        case Operation.APPEND:
            result = start_value * 10 + instruction.value1
        case Operation.MULTIPLY:
            result = start_value * instruction.value1
        case Operation.DIVIDE:
            result = math.floor(start_value / instruction.value1)
        case Operation.REPLACE:
            start_str = str(start_value)
            value1_str = str(instruction.value1)
            value2_str = str(instruction.value2)
            result = int(start_str.replace(value1_str, value2_str))
        case Operation.OCT:
            result = int(oct(start_value)[2:])
        case Operation.REMOVE:
            result = math.floor(start_value / 10)

    # print('instruction: ', start_value, instruction.string_representation, result,
    #       instruction.value1, instruction.value2, instruction.is_non_starting)
    return result


# instruction tree - a tree of possible instructions
# if just one instruction, then simple array,

@dataclass
class Branch:
    instruction: Instruction
    next: list['Branch']


def add_branches(step: int, max_step: int,
                 instructions: list[Instruction]):


    tree = []
    if step >= max_step: return tree

    for instruction in instructions:
        if step != 0 or not instruction.is_non_starting:
            tree.append(Branch(instruction, add_branches(step + 1, max_step, instructions)))

    return tree

def process_branch(start_value: int, branch: Branch) -> list[int]:
    result = []
    current_value = process_instruction(start_value, branch.instruction)
    if len(branch.next) == 0:
        result.append(current_value)
    else:
        for b2 in branch.next:
            result = result + process_branch(current_value, b2)

    return result


def branch_builder(start_value: int, instruction: Instruction,
                   instructions: list[Instruction], encountered: list[int],
                   depth: int = 0, max_depth = 1, steps: list[str] = []):
    if len(encountered) > 10000:
        print('oops')
        return encountered

    if depth >= 1000:
        print('oops2')
        return encountered

    empty_branch = Branch(instruction, [])
    current_value = process_branch(start_value, empty_branch)[0]
    if (current_value == 0 or current_value > 9999
            or encountered.count(current_value) > 0):
        return encountered
    encountered.append(current_value)

    for next_instruction in instructions:
        encountered = branch_builder(current_value, next_instruction,
                                      instructions, encountered, depth + 1,
                                      max_depth + 1,
                                      steps + [next_instruction.string_representation])


    return encountered

encountered = [0]

def stepper(current_instruction_set: list[list[Instruction]],
            possible_instructions: list[Instruction]) -> list[list[Instruction]]:
    result = []

    if len(current_instruction_set) == 0:
        for instruction in possible_instructions:
            if not instruction.is_non_starting:
                set = [instruction]
                if evaluate_set(set):
                    result.append(set)
    else:
        for current_instruction in current_instruction_set:
            for instruction in possible_instructions:
                set = current_instruction + [instruction]
                if evaluate_set(set):
                    result.append(set)

    return result

def evaluate_set(set: list[Instruction]) -> bool:
    value = process_instructions(0, set)
    if 0 < value < 10000 and value not in encountered:
        encountered.append(value)
        return True
    return False

def build_instruction_list(count: int, current_instructions: list[Instruction],
                           possible_instructions: list[Instruction]) -> list[list[Instruction]]:
    result = []
    if count > 100:
        return []
    new_found = 0

    for pins in possible_instructions:
        new_set = current_instructions + [pins]
        value = process_instructions(0, new_set)
        if value > 0 and value < 10000 and value not in encountered:
            encountered.append(value)
            result.append(new_set)
            new_found += 1

    if new_found > 0:
        print('found ', new_found, ' more sets at level ', count)
        for r in result:
            result += build_instruction_list(count + 1, r, possible_instructions)
        return result
    else:
        print('no more sets at level ', count)
        return []


def process_instructions(start_value: int, instruction_list: list[Instruction]):
    current_value = start_value
    for instruction in instruction_list:
        current_value = process_instruction(current_value, instruction)

    return current_value



# optimized - with llm consultation
def find_reachable(instructions, max_steps=None, max_value=None):
    visited = {0}
    frontier = {0} # starts from 0, go through multiple 'paths'
    step = 0

    while frontier:
        if max_steps is not None and step >= max_steps:
            break

        next_frontier = set() # next path preparation

        for value in frontier:
            for instruction in instructions: #runs every instruction for current value
                result = process_instruction(value, instruction)

                if max_value is not None and result > max_value:
                    continue

                if result not in visited: # passes check, so added as new start for next cycle and to result list
                    visited.add(result)
                    next_frontier.add(result)

        frontier = next_frontier
        step += 1

    return sum(visited)



if __name__ == '__main__':
    instruction_row = open_file('input.txt')

    instructions_arr = split_instructions(instruction_row)
    instr_count = len(instructions_arr)

    instructions = []

    for instruction in instructions_arr:
        instructions.append(parse_instruction(instruction))

    tree = add_branches(0, 3, instructions)

    result_list = []

    for branch in tree:
        results = process_branch(0, branch)
        print(results)
        result_list += results

    counter = Counter(result_list)
    values = counter.most_common()

    sum1 = 0
    result_ints = []
    for value in values:
        sum1 += value[0]
        result_ints.append(value[0])

    print(sum1)
    print(sorted(result_ints))

    print('--------------------- Part 2 ----------------------')


    already_encountered = [0]


    # ok, so my idea is that if a number had been already and finished, we dont have to process it anymore
    # finished means, that there is no other operation possible for that number
    # results for instructions are either too high/low or already in the already_encountered array
    # in the end we should end up wit no more ways to continue
    # like some freaking pathfinding through math

    # but that means we can not pre-build the tree
    # that sucks

    # for instruction in instructions:
    #     if not instruction.is_non_starting:
    #         already_encountered = branch_builder(0, instruction, instructions, already_encountered)

    # recursion sucks too for this - unlimited number of button presses is difficult to handle
    # maybe just a cycle for number of instructions up to a limit
    # can break sooner if no new number appears

    starting_instruction = []
    for ins in instructions:
        if not ins.is_non_starting:
            starting_instruction.append(ins)

    #instruction_list = build_instruction_list(0, [], instructions)

    more = True
    current_set = []
    while more:
        new_set = stepper(current_set, instructions)
        more = len(new_set) > 0
        current_set = new_set

    counter2 = Counter(encountered)
    sum2 = 0
    for value in counter2.most_common():
        sum2 += value[0]

    print(sum2)
    print('--------------------- Optimized ----------------------')

    sum3 = find_reachable(instructions, max_steps=3)
    print(sum3)

    sum4 = find_reachable(instructions, max_value=10000)
    print(sum4)











