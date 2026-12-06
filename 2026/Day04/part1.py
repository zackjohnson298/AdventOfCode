from typing import *
from itertools import product


def get_input(filename: str) ->List[str]:
    with open(filename) as file:
        return file.read().splitlines()


def validate_substr(substr: str, line: str) -> bool:
    for ii, char in enumerate(line):
        if char != '?' and substr[ii % len(substr)] != char:
            return False
    return True


def find_shortest(line: str) -> str:
    options = list(set(line.replace('?', '')))
    if not options:
        return 'r'
    for ii in range(1, len(line)+1):
        for option in product(options, repeat=ii):
            substr = ''.join(option)
            if validate_substr(substr, line):
                return substr

    return None


def main():
    lines = get_input('input.txt')
    total = 0
    for line in lines:
        output = find_shortest(line)
        print(line, output, len(output))
        total += len(output)

    print(total)

main()