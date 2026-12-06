from typing import *
from itertools import product


def get_input(filename: str) ->List[str]:
    with open(filename) as file:
        return file.read().splitlines()


def validate_substr(substr: str, line: str) -> Optional[str]:
    candidate = [item for item in substr]
    for ii in range(0, len(line), len(substr)):
        for jj in range(len(substr)):
            line_index = ii + jj
            if line_index >= len(line):
                continue
            if line[line_index] == '?':
                continue
            elif candidate[jj] == '?':
                candidate[jj] = line[line_index]
            elif candidate[jj] != line[line_index]:
                return None
    return ''.join(candidate)


def find_shortest(line: str) -> str:
    for ii in range(1, len(line)):
        substr = line[:ii]
        new_substr = validate_substr(substr, line)
        if new_substr:
            return new_substr

    return None

def main():
    lines = get_input('input.txt')
    line = ''.join(lines)
    shortest = find_shortest(line)
    print(len(shortest), shortest)
    # print(validate_substr('rrovbrgogryybvro', line))


main()