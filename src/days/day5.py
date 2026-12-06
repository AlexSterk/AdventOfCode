import re
from enum import Enum
from itertools import product

from src.setup.day import Day
from src.util.solution import solution

class Button:
    def __init__(self, txt):
        self.txt = txt
        self.fun = to_button(txt)

    def __repr__(self):
        return self.txt

    def __call__(self, screen):
        return self.fun(screen)


def to_button(txt):
    if m := re.match(r"\[(\d+)]", txt):
        value = m.group(1)
        return lambda screen: screen + value if screen != "0" else value
    elif m := re.match(r"\[\*(\d+)]", txt):
        value = int(m.group(1))
        return lambda screen: str(int(screen) * value)
    elif m := re.match(r"\[/(\d+)]", txt):
        value = int(m.group(1))
        return lambda screen: str(int(screen) // value)
    elif m := re.match(r"\[(\d)->(\d)]", txt):
        return lambda screen: screen.replace(m.group(1), m.group(2))
    elif txt == "[oct]":
        return lambda screen: oct(int(screen))[2:]
    elif txt == "[bksp]":
        return lambda screen: screen[:-1] if len(screen) > 1 else "0"


class Day5(Day):
    @property
    def day(self):
        return 5

    @solution("23444")
    def part1(self) -> object:
        buttons = [Button(b) for b in self.raw_input.split(" ")]
        valid = set()
        for option in product(buttons, buttons, buttons):
            screen = "0"
            for o in option:
                screen = o(screen)
            valid.add(screen)
        return sum(int(x) for x in valid)

    @solution("")
    def part2(self) -> object:
        return None


# Day5("test").run()
Day5().run()
