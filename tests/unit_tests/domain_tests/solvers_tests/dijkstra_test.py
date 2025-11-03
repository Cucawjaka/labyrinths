from typing import TYPE_CHECKING

from domain.point import Point
from domain.solvers.dijkstra import DijkstraSolver

if TYPE_CHECKING:
    from domain.path import Path


def test_solve(dijkstra: DijkstraSolver) -> None:
    """Тест проверяет решение лабиринта алгоритмом Дейкстры."""
    dijkstra.set_start(Point(0, 0))
    dijkstra.set_end(Point(0, 2))
    path: Path = dijkstra.solve()

    assert path.start.x == 0
    assert path.start.y == 0
    assert path.end.x == 0
    assert path.end.y == 2  # noqa: PLR2004
    assert path.path[1].x == 0
    assert path.path[1].y == 1
