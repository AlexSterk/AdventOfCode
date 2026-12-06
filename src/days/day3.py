from itertools import pairwise, product

from src.setup.day import Day
from src.util.solution import solution


class Day3(Day):
    @property
    def day(self):
        return 3

    @solution("355")
    def part1(self) -> object:
        size = len(self.input)
        assert size == len(self.input[0])
        trees = set([(x, y) for (y, l) in enumerate(self.input) for (x, c) in enumerate(l) if c == '#'])
        pairs = [(a, b) for a, b in product(trees, trees) if a < b and a[1] == b[1]]
        count = 0
        for a,b in pairs:
            y1 = a[1]
            x1, x2 = a[0], b[0]
            s = x2-x1
            y2 = y1 + s
            if (x1, y2) in trees and (x2, y2) in trees:
                count += 1
        return count

    @solution("")
    def part2(self) -> object:
        return None


# Day3("test").run()
Day3().run()
