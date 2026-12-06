from itertools import pairwise, product

from src.setup.day import Day
from src.util.point import Point
from src.util.solution import solution


class Day3(Day):
    @property
    def day(self):
        return 3

    @solution("355")
    def part1(self) -> object:
        size = len(self.input)
        assert size == len(self.input[0])
        self.t = {Point(x, y) for y, l in enumerate(self.input) for x, c in enumerate(l) if c == '#'}
        return sum(1 for a in self.t for b in self.t if
                   (d := b - a).x == 0 and d.y > 0  # x1 == x2 && y2>y1
                   and a + d.r in self.t and b + d.r in self.t)

    @solution("1573")
    def part2(self) -> object:
        return sum(1 for a in self.t for b in self.t if
                   (d := b - a).x >= 0 and d.y > 0
                   and a + d.r in self.t and b + d.r in self.t)


# Day3("test").run()
Day3().run()
