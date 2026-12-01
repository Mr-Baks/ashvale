from core.models import HexCoords, Province


class HexMap:
    def __init__(self, *hex_coords: tuple[int, int]) -> None:
        self.hexes: dict[str, HexCoords] = {}
        self._init_map(hex_coords)

    def _init_map(self, coords: tuple[tuple[int, int], ...]) -> None:
        for q, r in coords:
            self.add(HexCoords(q, r))

    def __getitem__(self, key: tuple[int, int]) -> HexCoords | None:
        q, r = key
        return self.hexes.get(f"{q}_{r}")

    def get(self, id: str) -> HexCoords | None:
        return self.hexes.get(id)

    def add(self, hex: HexCoords) -> None:
        if hex.id in self.hexes:
            raise ValueError(f"Hex {hex.id} has already existed")

        self.hexes[hex.id] = hex

    def get_neighbours(self, id: str, radius: int = 1, include_center: bool = False) -> list[HexCoords]:
        center = self.get(id)
        if not center:
            raise ValueError(f"Hex {id} does not exist")

        if radius < 0:
            return []

        result = []
        for dq in range(-radius, radius + 1):
            r_min = max(-radius, -dq - radius)
            r_max = min(radius, -dq + radius)
            for dr in range(r_min, r_max + 1):
                if dq == 0 and dr == 0 and not include_center:
                    continue

                neighbour = self[center.q + dq, center.r + dr]
                if neighbour:
                    result.append(neighbour)

        return result

    def distance(self, id1: str, id2: str) -> int:
        hex1 = self.get(id1)
        hex2 = self.get(id2)

        if not (hex1 and hex2):
            raise ValueError(f"One of IDs ({id1} or {id2}) does not exist")

        distance = (
            abs(hex1.q - hex2.q)
            + abs(hex1.r - hex2.r)
            + abs(hex1.c - hex2.c)
        )
        return distance // 2


class WorldMap:
    def __init__(self, provinces: list[Province]) -> None:
        self.hex_map: HexMap = HexMap()
        self.provinces: dict[str, Province] = {}
        self._init_provinces(provinces)

    def _init_provinces(self, provinces: list[Province]) -> None:
        for province in provinces:
            self.add(province)

    def get(self, id: str) -> Province | None:
        return self.provinces.get(id)

    def add(self, province: Province) -> None:
        self.provinces[province.id] = province
        self.hex_map.add(province.coords)
