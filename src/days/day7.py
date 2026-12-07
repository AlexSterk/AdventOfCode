import re

from src.setup.day import Day
from src.util.point import Point
from src.util.solution import solution


class Reference:
    def __init__(self, name, coords: Point = None, refs=None, delta=None):
        self.name = name
        self.coords = coords
        self.refs = refs
        self.delta = delta

    def resolve(self, resolutions: dict[str, "Reference"]) -> Point:
        if self.coords:
            pass
        elif self.delta:
            other = self.refs
            self.coords = resolutions[other].resolve(resolutions) + self.delta
        elif len(self.refs) == 2:
            a, b = self.refs
            a, b = resolutions[a], resolutions[b]
            a, b = a.resolve(resolutions), b.resolve(resolutions)
            d = b - a
            d //= 2
            self.coords = a + d
        else:
            assert False, "No branch taken!"
        return self.coords

    def __repr__(self):
        return f"{self.name}{{{self.coords},{self.refs},{self.delta}}}"


class Day7(Day):
    @property
    def day(self):
        return 7

    @solution("")
    def part1(self) -> object:
        resolutions = {}

        for line in self.input:
            if m := re.match(r"(\w+) is at (\d+),(\d+)", line):
                name, x, y = m.groups()
                resolutions[name] = Reference(name, Point(int(x), int(y)))
            elif m := re.match(r"(\w+) is ([-+]\d+),([-+]\d+) from (\w+)", line):
                name, d_x, d_y, ref = m.groups()
                resolutions[name] = Reference(name, None, ref, Point(int(d_x), int(d_y)))
            elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
                name, a, b = m.groups()
                resolutions[name] = Reference(name, None, (a,b))
        return resolutions['SHOVEL'].resolve(resolutions).simple()

    @solution("")
    def part2(self) -> object:
        return None


# Day7("test").run()
Day7().run()
