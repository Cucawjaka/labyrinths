class ApplicationError(BaseException):
    """Базовое исключение уровня приложения."""

    def __init__(self, msg: str) -> None:
        super().__init__(msg)

        self.msg = msg


class FactoryError(ApplicationError):
    """Исключение при попытке создать несуществиющий обьект через фабрику."""


class WrongArgsError(ApplicationError):
    """Исключение при запуске приложения с неправильными аргументами."""
