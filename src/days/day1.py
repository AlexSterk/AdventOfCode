from collections import defaultdict

from src.setup.day import Day
from src.util.solution import solution

class Day1(Day):
    @property
    def day(self):
        return 1

    def read_input(self):
        return [int(x) for x in super().read_input()]

    @solution("236505828")
    def part1(self) -> object:
        counts = defaultdict(int)
        for id in self.input:
            counts[id] += 1
        self.sorted = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        return self.sorted[0][0] * self.sorted[1][0] * self.sorted[2][0]

    @solution("275757876")
    def part2(self) -> object:
        self.sorted = self.sorted[::-1]
        return self.sorted[0][0] * self.sorted[1][0] * self.sorted[2][0]

Day1("test").run()
Day1().run()