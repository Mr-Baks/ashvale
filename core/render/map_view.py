from collections.abc import Iterable

from core.models import Province
from core.render.content import MapMode, province_content
from core.render.renderer import Renderer


class MapView:
    def __init__(self, renderer: Renderer, mode: MapMode = MapMode.TERRAIN) -> None:
        self.renderer = renderer
        self.mode = mode

    def draw(self, provinces: Iterable[Province]) -> None:
        entries = [(province.coords, province_content(province, self.mode)) for province in provinces]
        self.renderer.draw_map(entries)
