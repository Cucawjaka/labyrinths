from pathlib import Path

from domain.maze import Maze
from exceptions.infrastructure_errors import FileDoesntExistError, RepositoryError
from infrastucture.parser import Parser


class MazeRepository:
    """Класс для сохранения и загрузки лабиринта."""

    def save(self, str_path: str | None, maze: str) -> None:
        """Функция для сохранения лабиринта в файл (или на консоль)."""
        if str_path:
            path: Path = Path(str_path)

            path.parent.mkdir(parents=True, exist_ok=True)

            with path.open("w", encoding="utf-8") as f:
                f.write(maze)
        else:
            print(maze)

    def load(self, str_path: str) -> Maze:
        """Функция для загрузки лабиринта из файла."""
        path: Path = Path(str_path)

        if not path.exists():
            msg = f"File {str_path} doesn't exist"
            raise FileDoesntExistError(msg)

        with path.open("r", encoding="utf-8") as f:
            lines: list[str] = [line.strip() for line in f]

            if not lines or not lines[0]:
                raise RepositoryError

            try:
                maze: Maze = Parser.get_maze_from_lines(lines)
            except KeyError:
                msg = "Incorrect symbols in the maze"
                raise RepositoryError(msg) from None
            return maze
