import sys; sys.path.insert(0, '..')
import aoc_lib as lib
from pprint import pprint
from collections import Counter

class DayPuzzleSolver():
    def __init__(self):
        self.delimiter = ""

    def solve_part_1(self, raw_input):
        with open("C:\\Users\\Qrexxed\\Downloads\\adventofcode\\my_solutions\\day_01\\input.txt") as f:
            numbers = list(map(int, f.read().split()))
        counter = Counter(numbers)
        top_three = Counter(numbers).most_common(3)
        my_fabulous_magical_answer = top_three[0][0] * top_three[1][0] * top_three[2][0]
        return my_fabulous_magical_answer

    def solve_part_2(self, raw_input):
        with open("C:\\Users\\Qrexxed\\Downloads\\adventofcode\\my_solutions\\day_01\\input.txt") as f:
            numbers = list(map(int, f.read().split()))
        not_top_three = sorted(Counter(numbers).items(), key=lambda item: item[1])[:3]
        my_fabulous_magical_answer = not_top_three[0][0] * not_top_three[1][0] * not_top_three[2][0]
        return my_fabulous_magical_answer