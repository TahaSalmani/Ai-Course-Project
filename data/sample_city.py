from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Pharmacy:
    name: str
    node: str
    stock: dict[str, int]  # drugname to  quantity


COORDS: dict[str, tuple[float, float]] = {
    "N0": (0, 0),
    "N1": (2, 1),
    "N2": (1.5, 4),
    "N3": (5, 1.5),
    "N4": (4.5, 4.5),
    "N5": (8, 2),
    "N6": (7.5, 6),
    "N7": (10, 4),
}

GRAPH: dict[str, list[tuple[str, float]]] = {
    "N0": [("N1", 2.5), ("N2", 4.2)],     ## from n0 to n1 costs 2.5
    "N1": [("N0", 2.5), ("N3", 3.2), ("N4", 4.0)],
    "N2": [("N0", 4.2), ("N4", 3.1), ("N6", 6.5)],
    "N3": [("N1", 3.2), ("N4", 3.3), ("N5", 3.1)],
    "N4": [("N1", 4.0), ("N2", 3.1), ("N3", 3.3), ("N5", 4.2), ("N6", 3.5)],
    "N5": [("N3", 3.1), ("N4", 4.2), ("N7", 3.0)],
    "N6": [("N2", 6.5), ("N4", 3.5), ("N7", 3.6)],
    "N7": [("N5", 3.0), ("N6", 3.6)],
}

SUBSTITUTES: dict[str, list[tuple[str, float]]] = {
    "Drug_A": [("Drug_A_Generic", 1.5)],
    "Drug_B": [("Drug_B_Alt", 2.0)],
}

PHARMACIES: list[Pharmacy] = [
    Pharmacy("Pharmacy_Center", "N1", {"Drug_C": 10}),
    Pharmacy("Pharmacy_North", "N2", {"Drug_A_Generic": 4}),
    Pharmacy("Pharmacy_East", "N5", {"Drug_A": 2, "Drug_B_Alt": 5}),
    Pharmacy("Pharmacy_South", "N7", {"Drug_A": 8, "Drug_B": 3}),
]


def dist(a: str, b: str) -> float:  ### destination
    x1, y1 = COORDS[a]
    x2, y2 = COORDS[b]
    return math.hypot(x2 - x1, y2 - y1)
