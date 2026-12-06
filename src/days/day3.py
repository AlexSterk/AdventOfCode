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
        Ts = {Point(x, y) for y, l in enumerate(self.input) for x, c in enumerate(l) if c == '#'}
        self.squares = [d.x == 0 for a in Ts for b in Ts
                        if (d := b - a).x >= 0 and d.y > 0 and {p + d.r for p in (a,b)} < Ts]
        return sum(self.squares)

    @solution("1573")
    def part2(self) -> object:
        return len(self.squares)


# Day3("test").run()
Day3().run()
