from typing import TYPE_CHECKING

from pytest_mock import MockType

from domain.generators.prim import PrimGenerator
from domain.point import Point

if TYPE_CHECKING:
    from domain.maze import Maze


def test_generate(prim: PrimGenerator, mock_maze: MockType) -> None:
    """Тест проверяет вызов необходимых функций в процессе генерации."""
    returned_maze: Maze = prim.generate()

    assert returned_maze is mock_maze
    assert mock_maze.set_cell.call_count > 0
    mock_maze.set_walls.assert_called_once()
    mock_maze.get_neighbors.assert_any_call(Point(0, 0), 2)
