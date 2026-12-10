import matplotlib.pyplot as plt
import networkx as nx

from src.setup.day import Day
from src.util.directions import cardinal as DIR
from src.util.solution import solution


def add(p, q):
    a,b,c,d = *p,*q
    return a + c, b + d

def delta(p, q):
    a, b, c, d = *p, *q
    return a - c, b - d


neighbors = {
    "-": set([DIR[d] for d in DIR if d in "EW"]),
    "|": set([DIR[d] for d in DIR if d in "NS"]),
    "F": set([DIR[d] for d in DIR if d in "SE"]),
    "7": set([DIR[d] for d in DIR if d in "WS"]),
    "L": set([DIR[d] for d in DIR if d in "NE"]),
    "J": set([DIR[d] for d in DIR if d in "NW"])
}

prices = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '#': 0,
    '.': 0
}


class Day9(Day):
    @property
    def day(self):
        return 9

    @solution("8013614396")
    def part1(self) -> object:
        max_y = len(self.input)
        max_x = len(self.input[0])

        def C(x, y):
            if x > max_x or y > max_y:
                return '#'
            return self.input[y][x]

        g: nx.Graph = nx.grid_2d_graph(max_x, max_y)
        nx.set_node_attributes(g, "blue", "color")

        def assign_node(node, c):
            g.nodes[node]["label"] = c
            g.nodes[node]['color'] = 'green'
            edges = g.edges(node)
            remove = [(a, b) for a, b in edges if delta(b, a) not in neighbors[c]]
            g.remove_edges_from(remove)

        for node in list(g.nodes):
            c = C(*node)
            g.nodes[node]['label'] = c
            match c:
                case '#':
                    g.nodes[node]['color'] = 'red'
                    g.remove_edges_from(list(g.edges(node)))
                case 'F' | '7' | 'L' | 'J' | '-' | '|':
                    assign_node(node, c)

        def C(node):
            return g.nodes[node]['label']

        while True:
            updated = False
            for node in g.nodes:
                if C(node) != '.': continue
                ns = list(g.neighbors(node))

                if len(ns) > 2:
                    ns = [n for n in g.neighbors(node) if C(n) != '.']
                    if len(ns) != 2: continue
                    dirs = {delta(n, node) for n in ns}
                    new_c = next(d for d in neighbors if dirs == neighbors[d])
                    assign_node(node, new_c)
                    updated = True

                if len(ns) == 2:
                    dirs = {delta(n, node) for n in ns}
                    new_c = next(d for d in neighbors if dirs == neighbors[d])
                    assign_node(node, new_c)
                    updated = True
            if not updated:
                break

        # pos = {(x, y): (x, -y) for x, y in g.nodes}
        # node_colors = [
        #     g.nodes[node]['color']
        #     for node in g.nodes
        # ]
        # nx.draw(g, pos=pos, with_labels=True, labels=nx.get_node_attributes(g, 'label'), node_color=node_colors)
        # plt.show()

        def price(node):
            base = prices[C(node)]
            x, y = node
            f = 1 + 1000*x + y
            return base * f

        self.g = g

        return sum(map(price, g.nodes))

    @solution("8745620588")
    def part2(self) -> object:
        g = self.g

        def C(node):
            return g.nodes[node]['label']

        def assign_node(node, c):
            g.nodes[node]["label"] = c
            g.nodes[node]['color'] = 'green'
            edges = g.edges(node)
            remove = [(a, b) for a, b in edges if delta(b, a) not in neighbors[c]]
            g.remove_edges_from(remove)


        while True:
            updated = False
            for node in g.nodes:
                if C(node) != '.': continue
                ns = set(g.neighbors(node))

                if len(ns) > 2:
                    res = {n for n in g.neighbors(node) if C(n) != '.'}
                    if len(res) == 2:
                        dirs = {delta(n, node) for n in res}
                        new_c = next(d for d in neighbors if dirs == neighbors[d])
                        assign_node(node, new_c)
                        updated = True
                        continue
                    if len(res) == 1:
                        c = node
                        n = next(iter(res))
                        while C(n) != '.':
                            ms = set(g.neighbors(n)) - {c}
                            c = n
                            n = next(iter(ms))
                        if n in ns:
                            g.remove_edge(node, n)
                        continue
                if len(ns) == 2:
                    dirs = {delta(n, node) for n in ns}
                    new_c = next(d for d in neighbors if dirs == neighbors[d])
                    assign_node(node, new_c)
                    updated = True
            if not updated:
                break

        # pos = {(x, y): (x, -y) for x, y in g.nodes}
        # node_colors = [
        #     g.nodes[node]['color']
        #     for node in g.nodes
        # ]
        # nx.draw(g, pos=pos, with_labels=True, labels=nx.get_node_attributes(g, 'label'), node_color=node_colors)
        # plt.show()

        def price(node):
            base = prices[C(node)]
            x, y = node
            f = 1 + 1000*x + y
            return base * f

        return sum(map(price, g.nodes))


# Day9("test").run()
Day9().run()
