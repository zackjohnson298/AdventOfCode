from typing import *


def get_input(filename: str) -> List[str]:
    with open(filename) as file:
        return file.read().splitlines()


def run_program(program: str) -> int:
    waypoints = 'roygbv'
    current_index = 0
    total = 0
    # print(program)
    for waypoint in program:
        index = waypoints.index(waypoint)
        if index == current_index:
            steps = len(waypoints)
        else:
            steps = (index - current_index) % len(waypoints)
        total += steps
        current_index = index
    #     print(waypoint, steps, total)
    # print()
    return total



def main():
    programs = get_input('input.txt')
    for program in programs:
        print(run_program(program))


main()