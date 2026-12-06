from typing import *
from itertools import combinations_with_replacement


def parse_buttons(buttons_str: str) -> List[str]:
    return [item[1:-1] for item in buttons_str.replace(']', '] ').split()]


def get_input(filename: str) -> List[str]:
    with open(filename) as file:
        return parse_buttons(file.read())
        # return [item[1:-1] for item in file.read().split()]





def evaluate(value: int, buttons: List[str]) -> int:
    if len(buttons) == 0:
        return value
    button = buttons[0]
    val_str = str(value)
    if button.isdigit():
        new_value = int(val_str + button)
    elif button[0] == '*':
        new_value = value * int(button[1:])
    elif button[0] == '/':
        new_value = int(value // int(button[1:]))
    elif '->' in button:
        a, b = button.split('->')
        new_value = int(val_str.replace(a, b))
    elif button == 'oct':
        new_value = int(oct(value)[2:])
    elif button == 'bksp':
        if len(val_str) == 1:
            new_value = 0
        else:
            new_value = int(val_str[:-1])
    else:
        raise Exception(f'Unhandled button: {button}, value: {value}')
    return evaluate(new_value, buttons[1:])


def validate():
    with open('validation.txt') as file:
        lines = file.read().splitlines()[1:]

    for line in lines:
        val_str, button_str = line.split(': ')
        value = int(val_str)
        buttons = parse_buttons(button_str)
        print(value, buttons, value == evaluate(0, buttons))


def run(buttons: List[str], max_length: int, results: Dict[int, List[List[str]]], current_path: Optional[List] = None):
    if current_path is None:
        current_path = []
    if len(current_path) == max_length:
        return
    for button in buttons:
        new_path = current_path + [button]
        value = evaluate(0, new_path)
        if value not in results:
            results[value] = [new_path]
        else:
            results[value].append(new_path)
        run(buttons, max_length, results, current_path=new_path)


def main():
    buttons = get_input('input.txt')
    results = {}
    run(buttons, 3, results)
    # for value in sorted(results):
    #     print(value)
    print(sum(results))

main()