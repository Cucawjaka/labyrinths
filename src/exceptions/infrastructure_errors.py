class InfrastructureError(BaseException):
    """Базовое исключение уровня инфраструктуры."""

    def __init__(self, msg: str) -> None:
        super().__init__(msg)

        self.msg = msg


class FileDoesntExistError(InfrastructureError):
    """Исключение, вызываемое при отсутствии файла."""


class RepositoryError(InfrastructureError):
    """Ошибка чтения из файла."""

    def __init__(self, msg: str = "File is empty.") -> None:
        super().__init__(msg)
