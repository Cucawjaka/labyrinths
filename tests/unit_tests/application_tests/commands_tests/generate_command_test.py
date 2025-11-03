from argparse import Namespace

import pytest

from application.commands.generate_command import GenerateCommand


@pytest.mark.parametrize(
    ("algorithm", "width", "height"),
    [
        ("dfs", 10, None),
        ("dfs", None, 10),
        ("dfs", -10, 10),
        ("dfs", 10, -10),
        (None, 10, 10),
    ],
)
def test_validate_args_negative(algorithm: str, width: int, height: int) -> None:
    """Проверяет непрохождение валидации при некорректных аргументах генерации."""
    args = Namespace(algorithm=algorithm, width=width, height=height)
    assert not GenerateCommand.validate_args(args)
