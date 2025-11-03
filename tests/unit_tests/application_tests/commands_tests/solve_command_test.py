from argparse import Namespace

import pytest

from application.commands.solve_command import SolveCommand


@pytest.mark.parametrize(
    ("algorithm", "file", "start", "end"),
    [
        ("astar", "file.txt", "1,1", None),
        ("astar", "file.txt", None, "2,2"),
        ("astar", None, "1,1", "2,2"),
        (None, "file.txt", "1,1", "2,2"),
    ],
)
def test_validate_args_negative(
    algorithm: str, file: str, start: str, end: str
) -> None:
    """Проверяет непрохождение валидации при некорректных аргументах решения."""
    args = Namespace(file=file, algorithm=algorithm, start=start, end=end)
    assert not SolveCommand.validate_args(args)
