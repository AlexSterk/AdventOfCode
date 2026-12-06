from src.setup.day import Day
from src.util.solution import solution

waypoints = "roygbvROYGBV"
ix = {c:i for i, c in enumerate(waypoints)}

class Day2(Day):
    @property
    def day(self):
        return 2

    @solution("")
    def part1(self) -> object:
        cur = "r"
        d, t = 0,0
        x = ""
        for ins in self.raw_input:
            i_c, i_i = ix[cur], ix[ins]
            if i_c == i_i:
                t = 6
                x = "A"
            elif i_c < i_i:
                t = i_i - i_c
                x = "B"
            elif i_c > i_i:
                i_i = ix[ins.upper()]
                t = i_i - i_c
                x = "C"
            d += t
            print(f"{cur} -> {ins} robot travelled {t} ({x})")
            cur = ins
        return d

    @solution("")
    def part2(self) -> object:
        return None

Day2("test").run()
Day2().run()