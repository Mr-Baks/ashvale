from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Cell:
    sym: str = ' '
    fg: tuple[int, int, int] | None = None
    bg: tuple[int, int, int] | None = None


@dataclass
class ScreenBuffer:
    w: int
    h: int
    background_sym: str = ' '
    buffer: list[list[Cell]] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.clear()

    def clear(self) -> None:
        self.buffer = [[Cell(sym=self.background_sym) for _ in range(self.w)] for _ in range(self.h)]

    def put(self, cell: Cell, x: int, y: int) -> None:
        if 0 <= x < self.w and 0 <= y < self.h:
            self.buffer[y][x] = cell