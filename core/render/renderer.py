import math
from abc import ABC, abstractmethod
from collections.abc import Iterable
from dataclasses import dataclass

from core.models import HexCoords
from core.render.camera import Camera
from core.render.canvas import Cell, ScreenBuffer
from core.render.content import HexContent
from core.render.layout import HexLayout


@dataclass(frozen=True, slots=True)
class TerminalBuffer:
    lines: tuple[str, ...]

    def to_str(self) -> str:
        return '\n'.join(self.lines)


class Presenter(ABC):
    @abstractmethod
    def encode(self, screen: ScreenBuffer) -> TerminalBuffer:
        pass


class PlainPresenter(Presenter):
    def encode(self, screen: ScreenBuffer) -> TerminalBuffer:
        lines = tuple(''.join(cell.sym for cell in row) for row in screen.buffer)
        return TerminalBuffer(lines)


class Renderer:
    def __init__(self, camera: Camera, base_hex_radius: float = 4.0, hex_inset: int = 0) -> None:
        self.camera = camera
        self.base_radius = base_hex_radius
        self.hex_inset = hex_inset
        self.buffer = ScreenBuffer(camera.viewport_w, camera.viewport_h)
        self._layouts: dict[tuple[int, float], HexLayout] = {}

    def layout(self, radius: int) -> HexLayout:
        key = (radius, self.camera.aspect_ratio)
        if key not in self._layouts:
            self._layouts[key] = HexLayout.build(radius, self.camera.aspect_ratio)
        return self._layouts[key]

    def draw_map(self, entries: Iterable[tuple[HexCoords, HexContent]]) -> None:
        prepared = [(self.hex_center(coords), content) for coords, content in entries]
        radius = max(1, round(self.base_radius * self.camera.zoom) - self.hex_inset)
        layout = self.layout(radius)

        for origin, content in prepared:
            for span in layout.spans:
                span.fill(content.fill, origin, self.buffer)

        for origin, content in prepared:
            for span in layout.spans:
                span.outline(content.border, origin, self.buffer)

        for origin, content in prepared:
            start = max(0, (len(layout.text_rows) - len(content.lines)) // 2)
            for span, line in zip(layout.text_rows[start:], content.lines, strict=False):
                span.text(content.text, line, origin, self.buffer, content.align)

    def draw_line(self, x1: int, y1: int, x2: int, y2: int, cell: Cell) -> None:
        dx = x2 - x1
        dy = y2 - y1
        steps = max(abs(dx), abs(dy))

        if steps == 0:
            self.buffer.put(cell, x1, y1)
            return

        for i in range(steps + 1):
            t = i / steps
            x = round(x1 + dx * t)
            y = round(y1 + dy * t)
            self.buffer.put(cell, x, y)

    @staticmethod
    def hex_to_pixel(coords: HexCoords, size: float) -> tuple[float, float]:
        x = 1.5 * size * coords.q
        y = math.sqrt(3) * size * (coords.r + coords.q / 2)

        return x, y

    def world_to_screen(self, px: float, py: float, center_px: tuple[float, float]) -> tuple[float, float]:
        dx = px - center_px[0]
        dy = (py - center_px[1]) * self.camera.aspect_ratio

        return self.camera.viewport_w / 2 + dx, self.camera.viewport_h / 2 + dy

    def hex_center(self, coords: HexCoords) -> tuple[int, int]:
        size = self.base_radius * self.camera.zoom
        px, py = self.hex_to_pixel(coords, size)
        center_px = self.hex_to_pixel(self.camera.coords, size)
        sx, sy = self.world_to_screen(px, py, center_px)

        return round(sx), round(sy)

    def hex_points(self, coords: HexCoords, radius: float) -> list[tuple[int, int]]:
        points = []
        cx, cy = self.hex_center(coords)
        base_angle = math.pi / 3

        for i in range(6):
            angle = base_angle * i
            x = round(cx + math.cos(angle) * radius)
            y = round(cy + math.sin(angle) * radius * self.camera.aspect_ratio)
            points.append((x, y))

        return points

    def draw_hex(self, coords: HexCoords, radius: float, cell: Cell) -> None:
        points = self.hex_points(coords, radius)

        for i in range(6):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % 6]
            self.draw_line(x1, y1, x2, y2, cell)
