from collections import defaultdict

from src.setup.day import Day
from src.util.solution import solution

waypoints = "roygbv"
ix = {c: i for i, c in enumerate(waypoints)}


def dist(cur, ins):
    i_cur, i_ins = ix[cur], ix[ins]
    if i_cur >= i_ins:
        i_ins += len(waypoints)
    return i_ins - i_cur


class Day2(Day):
    @property
    def day(self):
        return 2

    @solution("3714")
    def part1(self) -> object:
        distance_matrix = {a: {b: dist(a, b) for b in waypoints} for a in waypoints}
        cur = waypoints[0]
        total = 0
        for ins in self.raw_input:
            total += distance_matrix[cur][ins]
            cur = ins
        return total

    @solution("6097")
    def part2(self) -> object:
        distance_matrix = {a: sorted( [(b, dist(a, b)) for b in waypoints] , key=lambda x: x[1], reverse=True)
                           for a in waypoints}
        counts = defaultdict(int)
        for c in self.raw_input:
            counts[c] += 1
        total = 0
        cur = waypoints[0]
        while any(True for count in counts.values() if count > 0):
            distances = distance_matrix[cur]
            ins, d = next((b, d) for b, d in distances if counts[b] > 0)
            if cur == ins:  # not needed but speeds things up significantly
                total += d * counts[ins]
                counts[ins] = 0
            else:
                total += d
                counts[ins] -= 1
            cur = ins
        return total


# Day2("test").run()
Day2().run()
