import networkx as nx

from src.setup.day import Day
from src.util import directions
from src.util.solution import solution

DIRS = directions.complex_cardinal


class Day12(Day):
    @property
    def day(self):
        return 12

    @solution("990240950358056")
    def part1(self) -> object:

        global hh, hw
        rooms = {}

        for room in self.raw_input.split("\n\n\n"):
            name, rec, mun = room.split("\n\n")
            _, name, _ = name.split("\"")
            rec, mun = rec.split("\n"), mun.split("\n")
            rec = {x + y * 1j: c for y, line in enumerate(rec) for x, c in enumerate(line)}
            mun = {x + y * 1j: c for y, line in enumerate(mun) for x, c in enumerate(line)}

            rooms[name] = (rec, mun)

        dist = {}
        for r, (_, mun) in rooms.items():
            w, h = max(int(p.real) for p in mun) + 1, max(int(p.imag) for p in mun) + 1
            g = nx.grid_2d_graph(w, h)
            g = nx.relabel_nodes(g, lambda p: p[0] + p[1] * 1j)
            g.remove_nodes_from(p for p, c in mun.items() if c == '#')

            w, h = max(int(p.real) for p in mun), max(int(p.imag) for p in mun)
            hw, hh = w // 2, h // 2

            doors = {d: hw * (d.real + 1) + hh * (d.imag + 1) * 1j for d in DIRS.values()}
            # distance matrix: entering room from door 1, going to door 2 = d
            #  {(d1,d2: d}
            dist[r] = self.distances(g, doors)

        for i in range(9):
            dist_0 = {}
            for name, (rec, _) in rooms.items():
                g = nx.Graph()
                for p, c in rec.items():
                    # going from one door to another in the same room gets an edge with weight
                    # distance calculated in previous step
                    g.add_weighted_edges_from(
                        ((p, d1), (p, d2), d)
                        for (d1, d2), d in dist[c].items()
                    )
                    # going in any direction to another room
                    for d in DIRS.values():
                        if (q := p + d) in rec:  # there is a room in this direction
                            # 1 step going from 1 room to another
                            g.add_edge((p, d), (q, -d), weight=1)
                # room has 4 entry/exit points
                doors = {d: (hw * (d.real + 1) + hh * (d.imag + 1) * 1j, d) for d in DIRS.values()}
                # compute distances
                dist_0[name] = self.distances(g, doors)

            # recursive step
            dist = dist_0

        # total distance in final room T, going from entry WEST (-1) to exit EAST (1)
        return dist["T"][-1, 1]

    # compute distances between doors
    def distances(self, g, doors):
        g.add_nodes_from(doors.values())
        return {
            (d1, d2): D[v]  # going from d1->d2 takes D steps
            for d1, u in doors.items()
            for d2, v in doors.items()
            if d1 != d2 and v in (D := nx.single_source_dijkstra_path_length(g, u))
        }

    @solution("")
    def part2(self) -> object:
        return None


Day12("test").run()
# Day12().run()
