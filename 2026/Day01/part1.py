from typing import *


def get_input(filename: str) -> List[int]:
    with open(filename) as file:
        return [int(value) for value in file.read().splitlines()]


def main():
    ids = get_input('input.txt')
    counts = {}
    for _id in ids:
        if _id in counts:
            counts[_id] += 1
        else:
            counts[_id] = 1

    sorted_counts = sorted(counts.items(), key=lambda item: item[1])
    items = sorted_counts[-3:]
    total = 1
    for (_id, _) in items:
        total *= _id
    print(items, total)



main()