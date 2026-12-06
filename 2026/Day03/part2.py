from typing import *


Point = Tuple[int, int]
Square = Tuple[Point, Point, Point, Point]

class Grid:
    def __init__(self, lines: List[str]):
        self.height = len(lines)
        self.width = len(lines[0])
        self.points: Set[Point] = set()
        for r, line in enumerate(lines):
            for c, char in enumerate(line):
                if char == '#':
                    self.points.add((r, c))

    def point_is_valid(self, point: Point) -> bool:
        r, c = point
        return 0 <= r < self.width and 0 <= c < self.height

    def square_is_valid(self, square: Square) -> bool:
        for point in square:
            if not self.point_is_valid(point):
                return False
        return True

    def create_square(self, anchor: Point, corner: Point) -> Square:
        row, col = anchor
        corner_row, corner_col = corner
        dr = corner_row - row
        dc = corner_col - col

        bottom_right_row = corner_row + dc
        bottom_right_col = corner_col - dr

        bottom_left_row = bottom_right_row - dr
        bottom_left_col = bottom_right_col - dc

        bottom_right = (bottom_right_row, bottom_right_col)
        bottom_left = (bottom_left_row, bottom_left_col)

        square = (anchor, corner, bottom_right, bottom_left)
        return square

    def run(self):
        found_squares = set()
        for ii, point in enumerate(self.points):
            (row, col) = point
            print(ii, len(self.points))
            for anchor_col in range(col, self.width):
                for anchor_row in range(row, self.height):
                    anchor = (anchor_row, anchor_col)
                    if anchor == point:
                        continue
                    square = self.create_square(point, anchor)
                    if not self.square_is_valid(square):
                        continue
                    square_set = set(square)
                    square_hash = str(sorted(square_set))
                    if square_hash in found_squares:
                        # print('Duplicate Found:', square, square_set)
                        continue
                    if square_set.issubset(self.points):
                        # print('Found new square:', square)
                        found_squares.add(square_hash)
        return found_squares



def get_input(filename: str) -> Grid:
    with open(filename) as file:
        lines = file.read().splitlines()
    return Grid(lines)


def main():
    grid = get_input('input.txt')
    squares = grid.run()
    for square in squares:
        print(square)
    print(len(squares))



main()