import math

from src.setup.day import Day
from src.util.solution import solution

class Day8(Day):
    @property
    def day(self):
        return 8

    @solution("sjgdckfjgdpsdcsj")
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

    @solution("psgcdpskfjjscdps")
    def part2(self) -> object:
        l1, l2, l3 = self.input
        _, seed = l1.split(": ")
        _, password_start = l2.split(": ")
        _, password_len = l3.split(": ")
        password_start = int(password_start)
        password_len = int(password_len)

        def nth_character(n, l=len(seed)):
            if n <= l:
                return seed[n - 1]

            n = n - l
            i = round((2 * n) ** 0.5)
            n = i * (i + 1) // 2 - n + i
            return nth_character(n)

        p = ""
        password_start += 100000000000000
        for i in range(password_start, password_start + password_len):
           p += nth_character(i)

        return p

# Day8("test").run()
Day8().run()