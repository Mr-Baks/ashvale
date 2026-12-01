from dataclasses import dataclass

from core.models import HexCoords


@dataclass
class Camera:
    coords: HexCoords
    viewport_w: int
    viewport_h: int
    zoom: float = 1.0
    aspect_ratio: float = 0.5
