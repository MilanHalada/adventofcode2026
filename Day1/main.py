from collections import Counter






def get_list():
    data = open('input.txt', 'r').read()
    return data.splitlines()


def top_3(lst):
    data = Counter(lst)
    return data.most_common(3)

def bottom_3(lst):
    data = Counter(lst)
    return data.most_common()[:-4: -1]

def multiply(lst):
    res = 1
    for item in lst:
        res *= int(item[0])
    return res



if __name__ == '__main__':
    lst = get_list()
    top3 = top_3(lst)
    print(top3)
    top3res = multiply(top3)

    bot3 = bottom_3(lst)
    print(bot3)
    bot3res = multiply(bot3)

    print(top3res)
    print(bot3res)

