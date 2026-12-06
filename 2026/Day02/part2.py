from typing import *


def get_input(filename: str) -> List[str]:
    with open(filename) as file:
        return file.read().splitlines()


def run_program(program: str) -> int:
    waypoints = 'roygbv'
    current_index = 0
    total = 0
    counts = {value: program.count(value) for value in set(program)}
    path = ''
    while counts:
        for ii in range(0, len(waypoints)):
            next_index = (current_index - ii) % len(waypoints)
            next_waypoint = waypoints[next_index]
            if next_waypoint in counts:
                break
        # print(waypoints[current_index], next_waypoint)
        if next_index == current_index:
            distance = len(waypoints)
        else:
            distance = (next_index - current_index) % 6
        total += distance
        current_index = next_index
        counts[next_waypoint] -= 1
        if counts[next_waypoint] == 0:
            counts.pop(next_waypoint)
        path = path + next_waypoint
    # print(path)
    return total



def main():
    programs = get_input('input.txt')
    for program in programs:
        # print('-------------------------')
        print(run_program(program))


main()