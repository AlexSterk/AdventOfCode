import re

from src.setup.day import Day
from src.util.solution import solution


class Range:
    """Every integer from low through high, treated as one value.

    acc + k shifts both ends. A - acc swaps them, so the low end becomes
    A - high. A complex number cannot do that swap with normal arithmetic.
    """

    def __init__(self, low, high):
        self.low = low
        self.high = high

    def __bool__(self):
        return self.low <= self.high

    def __sub__(self, amount):
        return Range(self.low - amount, self.high - amount)

    def __rsub__(self, amount):
        return Range(amount - self.high, amount - self.low)

    def at_least(self, threshold):
        return Range(max(self.low, threshold), self.high)

    def at_most(self, threshold):
        return Range(self.low, min(self.high, threshold))

    def below(self, threshold):
        return Range(self.low, min(self.high, threshold - 1))

    def above(self, threshold):
        return Range(max(self.low, threshold + 1), self.high)

    def __len__(self):
        return self.high - self.low + 1 if self else 0


def merge_ranges(ranges):
    """Join overlapping or touching inclusive ranges into the smallest list."""
    merged = []
    for span in sorted(ranges, key=lambda span: (span.low, span.high)):
        if not span:
            continue
        if merged and span.low <= merged[-1].high + 1:
            merged[-1].high = max(merged[-1].high, span.high)
        else:
            merged.append(Range(span.low, span.high))
    return merged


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

            op = lambda l, r: l + r
            if op1 == "-":
                op = lambda l, r: l - r

            if op2 == '<':
                op2 = lambda l, r: l < r
            if op2 == '>':
                op2 = lambda l, r: l > r

            if op2:
                if op2(acc, c):
                    acc = op(val1, val2)
            else:
                acc = op(val1, val2)
        return acc

    @solution("207873533846238")
    def part2(self) -> object:
        pattern = re.compile(r"acc = (-?\w+) ([-+]) (-?\w+)( if acc ([<>]) (-?\w+))?")
        # Inclusive ranges of values acc could have at the current line.
        # After the last line it must be exactly 2026. Walking upward,
        # each line replaces those ranges with every value that could
        # have produced them. The possible values stay contiguous, so
        # ranges are enough: there are far too many IDs to list.
        possible = [Range(2026, 2026)]
        for line in reversed(self.input):
            left, operator, right, _, comparison, threshold = pattern.match(line).groups()
            threshold = int(threshold) if threshold is not None else None
            previous = []
            for acc in possible:
                # The line was skipped, so acc was already in this range.
                # That only happens where the condition is false.
                if comparison == "<":
                    previous.append(acc.at_least(threshold))
                elif comparison == ">":
                    previous.append(acc.at_most(threshold))

                # The line ran. Undo acc + k, or A - acc, and keep the part
                # where the condition would have been true.
                if operator == "+":
                    undone = acc - int(right)
                else:
                    undone = int(left) - acc
                if comparison == "<":
                    undone = undone.below(threshold)
                elif comparison == ">":
                    undone = undone.above(threshold)
                previous.append(undone)
            possible = merge_ranges(previous)
        return sum(len(acc) for acc in possible)


Day11("test").run()
# Day11().run()
