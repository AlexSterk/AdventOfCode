import math

from src.setup.day import Day
from src.util.solution import solution


def T(n):
    return (n * (n + 1)) // 2


class Passphrase:
    def __init__(self, seed):
        self.seed = seed

    def __getitem__(self, p):
        # single character
        if type(p) == int:
            l = len(self.seed)
            if p < l:
                return self.seed[p]

            q = p - l  # index in entire string appended to seed. Absolute position
            m = (math.isqrt(8 * q + 1) - 1) // 2  # block number of block of character (every iteration in pt 1 adds a block)
            k = q - T(m)  # Relative position of character inside the block. T(m) = index of first character in block
            # block m is a flipped copy of entire passphrase[m:2m]
            # bc flipped: k = 0 --> new_p = 2m, k = 1 --> new_p = 2m-1 ---> new_p = 2m-k
            return self[2 * m - k]

        # slices
        elif type(p) == slice:
            s = ""
            for i in range(p.start, p.stop):
                s += self[i]
            return s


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
        password_start = int(password_start) - 1
        password_len = int(password_len)

        passphrase = seed
        n = 0
        while len(passphrase) < password_start + password_len:
            sub = passphrase[n:2 * n + 1]
            sub = sub[::-1]
            passphrase += sub
            n += 1
        return passphrase[password_start:password_start + password_len]

    @solution("psgcdpskfjjscdps")
    def part2(self) -> object:
        l1, l2, l3 = self.input
        _, seed = l1.split(": ")
        _, password_start = l2.split(": ")
        _, password_len = l3.split(": ")
        password_start = int(password_start) - 1 + 100000000000000
        password_len = int(password_len)

        passphrase = Passphrase(seed)
        return passphrase[password_start:password_start + password_len]


# Day8("test").run()
Day8().run()
