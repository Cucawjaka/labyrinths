from domain.path import Path
from domain.point import Point
from domain.solvers.dijkstra import DijkstraSolver


def test_solve(dijkstra: DijkstraSolver) -> None:
    dijkstra.set_start(Point(0,0))
    dijkstra.set_end(Point(0,2))
    path: Path = dijkstra.solve()

    assert path.start.x == 0 and path.start.y == 0
    assert path.end.x == 0 and path.end.y == 2
    assert path.path[1].x == 0 and path.path[1].y == 1