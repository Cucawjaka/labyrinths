from domain.generators.prim import PrimGenerator
from domain.maze import Maze
from domain.point import Point


def test_generate(prim: PrimGenerator, mock_maze) -> None:
    returned_maze: Maze = prim.generate()

    assert returned_maze is mock_maze
    assert mock_maze.set_cell.call_count > 0
    mock_maze.set_walls.assert_called_once()
    mock_maze.get_neighbors.assert_any_call(Point(0, 0), 2)