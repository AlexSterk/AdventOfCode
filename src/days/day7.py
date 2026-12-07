import re

import z3

from src.setup.day import Day
from src.util.point import Point
from src.util.solution import solution


class Reference:
    def __init__(self, name, coords: Point = None, refs=None, delta=None):
        self.name = name
        self.coords = coords
        self.refs = refs
        self.delta = delta

    def resolve(self, locations: dict[str, "Reference"]) -> Point:
        if self.coords:
            pass
        elif self.delta:
            other = self.refs
            self.coords = locations[other].resolve(locations) + self.delta
        elif len(self.refs) == 2:
            a, b = self.refs
            a, b = locations[a], locations[b]
            a, b = a.resolve(locations), b.resolve(locations)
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

    @solution("19350,11895")
    def part1(self) -> object:
        locations = {}

        for line in self.input:
            if m := re.match(r"(\w+) is at (\d+),(\d+)", line):
                name, x, y = m.groups()
                locations[name] = Reference(name, Point(int(x), int(y)))
            elif m := re.match(r"(\w+) is ([-+]\d+),([-+]\d+) from (\w+)", line):
                name, d_x, d_y, ref = m.groups()
                locations[name] = Reference(name, None, ref, Point(int(d_x), int(d_y)))
            elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
                name, a, b = m.groups()
                locations[name] = Reference(name, None, (a, b))

        return locations['SHOVEL'].resolve(locations).simple()

    @solution("12949,12233")
    def part2(self) -> object:
        z = z3.Solver()
        vars = {}

        def var(n):
            return vars.setdefault(n, z3.Complex(n))

        for line in self.input:
            if m := re.match(r"(\w+) is at (\d+),(\d+)", line):
                name, x, y = m.groups()
                v = var(name)
                z.add(v == z3.ComplexVal(int(x), int(y)))
            elif m := re.match(r"(\w+) is ([-+]\d+),([-+]\d+) from (\w+)", line):
                name, d_x, d_y, ref = m.groups()
                v = var(name)
                z.add(v == var(ref) + z3.ComplexVal(int(d_x), int(d_y)))
            elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
                name, a, b = m.groups()
                v = var(name)
                z.add(v == var(a) + (var(b) - var(a)) / 2)
        z.check()
        m = z.model()

        X: z3.ComplexRef = m.eval(var('X'))
        x, y = m.eval(X.real_part()), m.eval(X.imag_part())

        return f"{x},{y}"


# Day7("test").run()
Day7().run()
