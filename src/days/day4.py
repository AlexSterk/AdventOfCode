from src.setup.day import Day
from src.util.solution import solution


def try_all(barcode, min_length):
    while True:
        nth_characters = [barcode[i::min_length] for i in range(min_length)]
        uniq_nths = [set(x) - {"?"} for x in nth_characters]
        # print(barcode, min_length, nth_characters, uniq_nths)
        if all(len(s) <= 1 for s in uniq_nths):
            return min_length
        min_length += 1


class Day4(Day):
    @property
    def day(self):
        return 4

    @solution("8142")
    def part1(self) -> object:
        total = 0
        for barcode in self.input:
            min_length = len(set(barcode) - {"?"})
            if min_length <= 1:
                total += 1
                continue
            total += try_all(barcode.strip("?"), min_length)
        return total

    @solution("1799")
    def part2(self) -> object:
        barcode = self.raw_input.replace("\n", "")
        min_length = len(set(barcode) - {"?"})
        if min_length <= 1:
            return 1
        return try_all(barcode.strip("?"), min_length)


# Day4("test").run()
Day4().run()
