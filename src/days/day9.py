import networkx as nx
from matplotlib import pyplot as plt

from src.setup.day import Day
from src.util.point import Point
from src.util.solution import solution
from src.util.directions import cardinal as DIRS

N, S, E, W = DIRS["N"], DIRS["S"], DIRS["E"], DIRS["W"]

PIPE_DIRS = {
    "-": frozenset({E, W}),
    "|": frozenset({N, S}),
    "F": frozenset({S, E}),
    "7": frozenset({W, S}),
    "L": frozenset({N, E}),
    "J": frozenset({N, W}),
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


def pipe_for_neighbors(node: Point, neighbors) -> str:
    return DIRS_TO_PIPE[frozenset(n - node for n in neighbors)]


class Day9(Day):
    @property
    def day(self):
        return 9

    def build_graph(self) -> nx.Graph:
        height, width = len(self.input), len(self.input[0])
        self.graph = nx.relabel_nodes(
            nx.grid_2d_graph(width, height), lambda p: Point(*p)
        )

        for node in list(self.graph.nodes):
            tile = self.input[node.y][node.x]
            self.graph.nodes[node]["label"] = tile
            if tile == "#":
                self.graph.remove_edges_from(list(self.graph.edges(node)))
            elif tile in PIPE_DIRS:
                self.assign_pipe(node, tile)

        return self.graph

    def assign_pipe(self, node: Point, pipe: str) -> None:
        self.graph.nodes[node]["label"] = pipe
        allowed = PIPE_DIRS[pipe]
        invalid_edges = [
            (u, v) for u, v in list(self.graph.edges(node)) if (v - u) not in allowed
        ]
        self.graph.remove_edges_from(invalid_edges)
        self.graph.nodes[node]['color'] = 'green'

    def follow_pipe_chain(self, start: Point, first_step: Point) -> Point:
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
            TILE_PRICES.get(tile, 0) * (1 + 1000 * node.x + node.y)
            for node, tile in self.graph.nodes(data="label")
        )

    @solution("8013614396")
    def part1(self) -> object:
        self.build_graph()
        self.resolve_pipes()

        # self.draw_graph()

        return self.total_price()

    def draw_graph(self):
        pos = {(x, y): (x, -y) for x, y in self.graph}
        node_colors = [
            self.graph.nodes[node]['color'] if 'color' in self.graph.nodes[node] else "blue"
            for node in self.graph.nodes
        ]
        nx.draw(self.graph, pos=pos, with_labels=True, labels=nx.get_node_attributes(self.graph, 'label'),
                node_color=node_colors)
        plt.show()

    @solution("8745620588")
    def part2(self) -> object:
        self.resolve_pipes(break_loops=True)
        return self.total_price()


# Day9("test").run()
Day9().run()
