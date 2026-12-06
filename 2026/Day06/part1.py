from typing import *


def get_input(filename: str) -> Tuple[Set[Tuple[int, int]], Tuple[int, int]]:
    with open(filename) as file:
        lines = file.read().splitlines()
    output = set()
    for r, line in enumerate(lines):
        for c, char in enumerate(line):
            if char == '#':
                output.add((r, c))
    return output, (len(lines), len(lines[0]))


def main():
    points, (height, width) = get_input('input.txt')
    total = 0
    for r, c in points:
        for size in range(1, height-r):
            nr = r + size
            nc = c + size
            new_points = {(r, c), (r, nc), (nr, c), (nr, nc)}
            if new_points.issubset(points):
                print('Found square:', new_points)
                total += 1
    print(total)

main()