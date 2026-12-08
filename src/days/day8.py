from src.setup.day import Day
from src.util.solution import solution

class Day8(Day):
    @property
    def day(self):
        return 8

    @solution("")
    def part1(self) -> object:
        l1, l2, l3 = self.input
        _, seed = l1.split(": ")
        _, password_start = l2.split(": ")
        _, password_len = l3.split(": ")
        password_start = int(password_start)
        password_len = int(password_len)

        passphrase = seed
        n = 0
        while len(passphrase) < password_start + password_len:
            sub = passphrase[n:2*n+1]
            sub = sub[::-1]
            passphrase += sub
            n += 1
        return passphrase[password_start-1:password_start-1 + password_len]

    @solution("")
    def part2(self) -> object:
        return None

Day8("test").run()
# Day8().run()