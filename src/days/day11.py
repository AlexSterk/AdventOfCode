import re

from src.setup.day import Day
from src.util.solution import solution

class Ref:
    def __init__(self, var):
        self.var = var

class Num:
    def __init__(self, n):
        self.n = n

class Plus:
    def __init__(self, l, r):
        self.l = l
        self.r = r

class Min:
    def __init__(self, l, r):
        self.l = l
        self.r = r

class If:
    def __init__(self, l, op, r):
        self.l = l
        self.op = op
        self.r = r

class Lt:
    def __init__(self, l, r):
        self.l = l
        self.r = r

class Gt:
    def __init__(self, l, r):
        self.l = l
        self.r = r

class Assign:
    def __init__(self, l, r):
        self.l = l
        self.r = r

class Day11(Day):
    @property
    def day(self):
        return 11

    @solution("")
    def part1(self) -> object:
        registers = {"acc": 2026}
        pattern = re.compile(r"acc = (-?\w+) ([-+]) (-?\w+)( if acc ([<>]) (-?\w+))?")

        acc = 2026

        for line in self.input:
            m = pattern.match(line)
            val1, op1, val2, _, op2, c = m.groups()

            val1 = acc if val1 == "acc" else int(val1)
            val2 = acc if val2 == "acc" else int(val2)
            c = int(c) if c is not None else None

            op = lambda l,r: l +r
            if op1 == "-":
                op = lambda l,r: l - r

            if op2 == '<':
                op2 = lambda l,r: l < r
            if op2 == '>':
                op2 = lambda l,r: l > r

            if op2:
                if op2(acc, c):
                    acc = op(val1, val2)
            else:
                acc = op(val1, val2)
        return acc

    @solution("")
    def part2(self) -> object:
        return None

# Day11("test").run()
Day11().run()