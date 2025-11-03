class DomainError(BaseException):
    """Базовое исключение доменного уровня."""

    def __init__(self, msg: str) -> None:
        super().__init__(msg)

        self.msg = msg


class PointError(DomainError):
    """Ошибка, связанная с координатами точки."""

    def __init__(self, msg: str = "Incorrect point coordinates") -> None:
        super().__init__(msg)


class InvalidPointFormatError(DomainError):
    """Ошибка неверного формата координат точки."""


class SolverError(DomainError):
    """Ошибка решения лабиринта."""

    def __init__(self, msg: str = "The end and start points are not specified") -> None:
        super().__init__(msg)
