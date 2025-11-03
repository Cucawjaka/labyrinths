import pytest

from domain.cell_type import CellType
from domain.maze import Maze
from domain.path import Path
from domain.point import Point


def test_validate_point(maze: Maze, point: Point) -> None:
    """Тест проверяет позитивный сценарий проверки принадлежности точки лабиринту."""
    assert maze.validate_point(point)


@pytest.mark.parametrize("point", [Point(-1, -1), Point(3, 3)])
def test_validate_point_negative(maze: Maze, point: Point) -> None:
    """Тест проверяет негативный сценарий проверки принадлежности точки лабиринту."""
    assert not maze.validate_point(point)


def test_set_cell(maze: Maze, point: Point) -> None:
    """Тест проверяет корректную работу функции set_cell()."""
    maze.set_cell(CellType.EMPTY, point)

    assert maze._maze[1][1] == CellType.EMPTY


def test_get_neighbors(maze: Maze, point: Point) -> None:
    """Тест проверяет работу функции, возвращающей соседей точки."""
    neighbors: list[Point] = maze.get_neighbors(point)

    assert len(neighbors) == 2  # noqa: PLR2004


def test_set_walls(maze: Maze) -> None:
    """Тест проверяет правильность установки стен вокруг лабиринта."""
    maze.set_cell(CellType.EMPTY, Point(0, 0))
    maze.set_walls()

    assert len(maze._maze) == 3  # noqa: PLR2004
    assert len(maze._maze[0]) == 3  # noqa: PLR2004


def test_is_cell_wall(maze: Maze, point: Point) -> None:
    """Тест проверяет корректную работу функции is_cell_wall()."""
    assert maze.is_cell_wall(point)


def test_get_random_point(maze: Maze) -> None:
    """Тест проверяет генератор рандомных точек в лабиринте."""
    random_point: Point = maze.get_random_point()

    assert 0 <= random_point.x < len(maze._maze)
    assert 0 <= random_point.y < len(maze._maze[0])


def test_accept_path(maze: Maze) -> None:
    """Тест проверяет отрисовывание пути в лабиринте."""
    path: Path = Path([Point(0, 1), Point(1, 1)], Point(0, 0), Point(1, 0))

    maze.accept_path(path)

    assert maze._maze[1][0] == CellType.END
    assert maze._maze[0][0] == CellType.START
    assert maze._maze[0][1] == CellType.IN_PATH
