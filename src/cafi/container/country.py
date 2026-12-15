from typing import Self, final
from cafi.container.fun.country import load_active_countries


@final
class CountryCodes:
    __slots__ = ("__codes", "_initialized")
    __instance: Self | None = None
    _initialized: bool

    def __init__(self) -> None:
        if not self._initialized:
            self.__codes = load_active_countries()
            self._initialized = True

    def __new__(cls, *_args: str) -> Self:
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance._initialized = False
        return cls.__instance

    def is_code(self, code: str) -> str:
        if code not in self.__codes:
            raise ValueError(f"Code: {code} is not an known active code")
        return code
