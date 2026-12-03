from dataclasses import dataclass, replace
from core.render.canvas import ScreenBuffer, Cell


@dataclass(frozen=True, slots=True)
class Span:
    y: int
    left: int
    right: int
    cap: bool = False

    def __post_init__(self):
        if self.width <= 0:
            raise ValueError(f'Span left {self.left} must be higher than right {self.right}')

    @property
    def width(self) -> int:
        return self.right - self.left + 1

    def fill(self, cell: Cell, origin: tuple[int, int], screen: ScreenBuffer) -> None:
        x, y = origin
        x += self.left
        y += self.y

        for dx in range(self.width):
            screen.put(cell, x + dx, y)

    def outline(self, cell: Cell, origin: tuple[int, int], screen: ScreenBuffer) -> None:
        if self.cap:
            self.fill(cell, origin, screen)

        x, y = origin
        y += self.y
        screen.put(cell, x + self.left, y)
        screen.put(cell, x + self.right, y)

    def text(self, cell: Cell, text: str, origin: tuple[int, int], screen: ScreenBuffer, align: str = 'center') -> None:
        x, y = origin
        text = text[:self.width]
        align = align.lower()

        if align == 'left':
            start = self.left
        elif align == 'center':
            start = self.left + round((self.width - len(text)) / 2)
        elif align == 'right':
            start = self.right - len(text) + 1

        x += start
        y += self.y
        for i, sym in enumerate(text):
            sym_cell = replace(cell, sym=sym)
            screen.put(sym_cell, x + i, y)

@dataclass
class HexLayout:
    spans: tuple[Span, ...]
    text_rows: tuple[Span, ...]

    @classmethod
    def build(cls: type[HexLayout], radius: int, aspect_ratio: float = 0.5, text_padding: int = 1, text_rows: int = 3) -> HexLayout:
        if radius <= 0 or aspect_ratio <= 0:
            raise ValueError(f'apsect ratio {aspect_ratio} and radius {radius} must be higher than 0')

        half_height = radius * aspect_ratio * 3 ** 0.5 / 2
        start_text = round(-half_height + text_rows / 2)

        spans = []
        text_spans = []
        for y in range(round(-half_height), round(half_height) + 1):
            dy = min(abs(y), half_height)
            half_width = round(radius * (1 - 0.5 * dy / half_height))
            spans.append(Span(y=y, left=-half_width, right=half_width))

            if y >= start_text and text_rows > 0:
                text_spans.append(Span(y=y, left=-half_width + text_padding, right=half_width - text_padding))
                text_rows -= 1

        spans[0] = replace(spans[0], cap=True)
        spans[-1] = replace(spans[-1], cap=True)

        return cls(spans, text_spans)