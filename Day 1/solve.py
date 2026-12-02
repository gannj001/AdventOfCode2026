import math

def count_ids(input):
    ids = {}
    for id in input:
        if id in ids.keys():
            ids[id] += 1
        else:
            ids[id] = 1
    return ids

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        input = [line.rstrip() for line in f]
    ids = count_ids(input)
    sorted_ids = dict(sorted(ids.items(), key=lambda item: item[1], reverse=True))
    top_3 = list(sorted_ids.items())[:3]
    bottom_3 = list(sorted_ids.items())[-3:]
    i = 1
    for k, _ in top_3:
        i *= int(k)
    j = 1
    for k, _ in bottom_3:
        j *= int(k)
    print(f'Answer #1: {i}')
    print(f'Answer #2: {j}')
