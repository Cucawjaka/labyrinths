from typing import TYPE_CHECKING

import pytest

from domain.point import Point
from domain.solvers.astar import AStarSolver
from exceptions.domain_errors import DomainError, PointError

if TYPE_CHECKING:
    from domain.path import Path


def test_solve(astar: AStarSolver) -> None:
    """Тест проверяет решение лабиринта алгоритмом A*."""
    astar.set_start(Point(0, 0))
    astar.set_end(Point(0, 2))
    path: Path = astar.solve()

    assert path.start.x == 0
    assert path.start.y == 0
    assert path.end.x == 0
    assert path.end.y == 2  # noqa: PLR2004
    assert path.path[1].x == 0
    assert path.path[1].y == 1


@pytest.mark.parametrize(
    ("point", "error"), [(Point(0, 0), None), (Point(5, 5), PointError)]
)
def test_set_start(
    astar: AStarSolver, point: Point, error: type[DomainError] | None
) -> None:
    """Тест проверяет установку стартовой точки и вызов исключений."""
    if not error:
        astar.set_start(point)
        assert astar._start == point
    else:
        with pytest.raises(error):
            astar.set_start(point)


@pytest.mark.parametrize(
    ("point", "error"),
    [(Point(0, 0), None), (Point(1, 1), PointError), (Point(5, 5), PointError)],
)
def test_set_end(
    astar: AStarSolver, point: Point, error: type[DomainError] | None
) -> None:
    """Тест проверяет установку конечной точки и вызов исключений."""
    if not error:
        astar.set_end(point)
        assert astar._end == point
    else:
        with pytest.raises(error):
            astar.set_end(point)
