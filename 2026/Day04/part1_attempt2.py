from typing import *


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
            line_char = line[line_index]
            candidate_char = candidate[jj]
            if line_char == '?':
                continue
            elif candidate_char == '?':
                candidate[jj % len(substr)] = line_char
            elif candidate_char != line_char:
                return None
    return ''.join(candidate)


def find_shortest(line: str) -> str:
    for ii in range(1, len(line)+1):
        substr = line[:ii]
        new_substr = validate_substr(substr, line)
        if new_substr:
            return new_substr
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