from collections import Counter

input = 'vygyrrvgvggvyogooyvgrygvygyyyygvyyvgogyyrgvrggoyyvgvgvrovvygoyrygroggyvgvoyyorggoygovgygvgygvyrvyrryyvyvgyyorvvyyvrygvvvvyggvggygvovygogyvyvovyoyggvrvgvvggyogvvooyryyggyvyygrgygvgvgryyyyvvvyogrvyyoggyyvvovrvygrvyvgrgrvvovvygrrvogrgggryyvggvyggogyoryvgyyvovvggyvgvyoogygroyvvggyoyvgvoogvgyyygrgyvvrrgoovgyggogryryvgygvyrgvorygyyogggovyyyyvyvgyvgyvygoovgvooryroyygvvvvovgoyyygvyrovrvggovvgooyygovyovgyrgyyvygyovoygvyvggoyrygrygoryrvryvvyrryoygggovvyyvgogyyyovvygvygggyoyyvvryyvyggvrygyvgoyygvvgogvvooyvyyygyvvvvoovvvgrvgvgyvgvygvyyvvvgoyyoygovgvrgygggroygyoooyvrggvoyggyvrvvyryyoyygvyvgroyvyvoyovrvvvvvyygyvvrvyygrvvryvrovvoyoyyooyygggvvrrgygvvvygyoyyyyovggyvyyyvvvryogyygyvggvgoyrggyyyoorvygyvgogyrggggggyroogvgygvgggyyyyrovoygovrrrggggyyvvrvgygyyvvvvvyoggryrogyvrgvygrggrryyrvvogvgggyvvygoryygogovgyyyooyvvyggyrgryogvoyvryggovvvrrrgyggvrrgryyoryvgryoyyvyvvoovygvrgvooygyvyyryvgvvyrvvyygrrrygoryrvgvorvroyrvygggyygyvyyyrygyrvgyoyyyvgvyyvyvgryygvoggyyrygyoryroyyygvgyggovyyvgvvyvygvroyyygggvgvrygrrvrgyogyogvygroyvgy'
sample_input = 'vygyrr'
sample_input_2 = 'vrvbvg'
sample_input_3 = 'groovyyoyo'
sample_input_4 = 'roygbvroygbvroygbv'
sample_input_ordered = 'rryygv'
sample_input_ordered_2 = 'rvvvbg'
sample_input_ordered_3 = 'rvgyyyoooo'
expected_sample_result = 24
expected_sample_longes_result = 23
expected_sample_longes_result_2 = 6 + 5 + 6 + 6 + 5 + 5
expected_sample_longes_result_3 = 6 + 5 + 4 + 2 + 6 + 6 + 1 + 6 + 6 + 6

pattern = 'roygbvroygbv'
current_position = 'r'
steps = 0

def distance_to(start_position, next_position):
    curr_index = pattern.find(start_position)
    next_index = pattern.find(next_position, curr_index + 1)

    distance = next_index - curr_index
    print(start_position, ',', next_position, ',', distance)
    return distance


def counts(input):
    counter = Counter(input)

    keys_only = ''
    for tpl in counter:
        keys_only = keys_only + tpl[0]

    ordered = order_by_furthest(keys_only)
    print('ordered: ', keys_only, ',', ordered)

    sorted_counter = sorted(counter.items(),
                            key=lambda x: (ordered.find(x[0]), x[1]),
                            reverse=False)

    return sorted_counter


def order_by_furthest(keys: str):
    current_key = 'r'
    result = ''
    if keys.find(current_key) != -1:
        result = 'r'
        keys = keys.replace('r', '')
    for curr in keys:
        l = longest_distance_from(current_key, keys)
        result = result + l
        current_key = l
    return result

def longest_distance_from(char: str, c:  str):
    char_index = pattern.find(char)
    for x in [5, 4, 3, 2, 1]:
        key = pattern[char_index + x]
        l_index = pattern[char_index + x]
        if c.find(l_index) != -1:
            return key
    return ''



def calculate_longest_distance(c:  list[tuple[str, int]]):
    longest_distance = 0
    last_char = 'r'

    for count in c:
        current_char = count[0]
        print(last_char, ',',current_char, ',', longest_distance, ',', count)
        if last_char == current_char:
            longest_distance += 6 * count[1]
        else:
            longest_distance += distance_to(last_char, current_char)
            longest_distance += 6 * (count[1] - 1)
        last_char = current_char

    return longest_distance





if __name__ == '__main__':
    distance = 0
    for char in input:
        distance += distance_to(current_position, char)
        current_position = char
    print(distance)
    counts_res = counts(input)
    print(counts_res)
    longest_distance = calculate_longest_distance(counts_res)
    print(longest_distance)


