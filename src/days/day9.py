import networkx as nx

from src.setup.day import Day
from src.util.directions import cardinal as DIR
from src.util.solution import solution

PIPE_DIRS = {
    "-": frozenset({DIR["E"], DIR["W"]}),
    "|": frozenset({DIR["N"], DIR["S"]}),
    "F": frozenset({DIR["S"], DIR["E"]}),
    "7": frozenset({DIR["W"], DIR["S"]}),
    "L": frozenset({DIR["N"], DIR["E"]}),
    "J": frozenset({DIR["N"], DIR["W"]}),
}

DIRS_TO_PIPE = {dirs: pipe for pipe, dirs in PIPE_DIRS.items()}

TILE_PRICES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def direction(src, dst):
    a, b = src
    c, d = dst
    return c - a, d - b


def pipe_for_neighbors(node, neighbors):
    dirs = frozenset(direction(node, neighbor) for neighbor in neighbors)
    return DIRS_TO_PIPE[dirs]


class Day9(Day):
    @property
    def day(self):
        return 9

    def build_graph(self) -> nx.Graph:
        height, width = len(self.input), len(self.input[0])
        self.graph = nx.grid_2d_graph(width, height)

        for node in list(self.graph.nodes):
            x, y = node
            tile = self.input[y][x]
            self.graph.nodes[node]["label"] = tile
            if tile == "#":
                self.graph.remove_edges_from(list(self.graph.edges(node)))
            elif tile in PIPE_DIRS:
                self.assign_pipe(node, tile)

        return self.graph

    def assign_pipe(self, node, pipe: str) -> None:
        self.graph.nodes[node]["label"] = pipe
        allowed = PIPE_DIRS[pipe]
        invalid_edges = [
            (u, v)
            for u, v in list(self.graph.edges(node))
            if direction(u, v) not in allowed
        ]
        self.graph.remove_edges_from(invalid_edges)

    def follow_pipe_chain(self, start, first_step):
        prev, curr = start, first_step
        while self.graph.nodes[curr]["label"] != ".":
            next_node = next(n for n in self.graph.neighbors(curr) if n != prev)
            prev, curr = curr, next_node
        return curr

    def resolve_pipes(self, *, break_loops: bool = False) -> None:
        while True:
            updated = False
            for node in self.graph.nodes:
                if self.graph.nodes[node]["label"] != ".":
                    continue

                neighbors = list(self.graph.neighbors(node))
                if len(neighbors) == 2:
                    self.assign_pipe(node, pipe_for_neighbors(node, neighbors))
                    updated = True
                elif len(neighbors) > 2:
                    known = [
                        n for n in neighbors if self.graph.nodes[n]["label"] != "."
                    ]
                    if len(known) == 2:
                        self.assign_pipe(node, pipe_for_neighbors(node, known))
                        updated = True
                    elif break_loops and len(known) == 1:
                        chain_end = self.follow_pipe_chain(node, known[0])
                        if chain_end in neighbors:
                            self.graph.remove_edge(node, chain_end)
                            updated = True

            if not updated:
                break

    def total_price(self) -> int:
        return sum(
            TILE_PRICES.get(tile, 0) * (1 + 1000 * x + y)
            for (x, y), tile in self.graph.nodes(data="label")
        )

    @solution("8013614396")
    def part1(self) -> object:
        self.build_graph()
        self.resolve_pipes()
        return self.total_price()

    @solution("8745620588")
    def part2(self) -> object:
        self.resolve_pipes(break_loops=True)
        return self.total_price()


# Day9("test").run()
Day9().run()
