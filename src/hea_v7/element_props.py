from __future__ import annotations

from dataclasses import dataclass
from math import nan

import pandas as pd


PROPERTIES = [
    "atomic_number",
    "atomic_weight",
    "atomic_radius",
    "metallic_radius",
    "electronegativity_pauling",
    "valence_electrons",
    "melting_point_K",
    "boiling_point_K",
    "density_g_cm3",
    "cohesive_energy_kj_mol",
    "bulk_modulus_GPa",
    "shear_modulus_GPa",
]


@dataclass(frozen=True)
class ElementRecord:
    element: str
    atomic_number: float
    atomic_weight: float
    atomic_radius: float
    metallic_radius: float
    electronegativity_pauling: float
    valence_electrons: float
    melting_point_K: float
    boiling_point_K: float
    density_g_cm3: float
    cohesive_energy_kj_mol: float
    bulk_modulus_GPa: float
    shear_modulus_GPa: float


# Internal deterministic property table. Values are used only as descriptors; missing
# unavailable values remain NaN and are surfaced by feature coverage reports.
_RECORDS = [
    ElementRecord("Ag", 47, 107.8682, 144, 144, 1.93, 11, 1234.93, 2435, 10.49, 285, 100, 30),
    ElementRecord("Al", 13, 26.9815385, 143, 143, 1.61, 3, 933.47, 2743, 2.70, 326, 76, 26),
    ElementRecord("As", 33, 74.921595, 119, nan, 2.18, 5, 1090, 887, 5.73, nan, 22, nan),
    ElementRecord("Au", 79, 196.96657, 144, 144, 2.54, 11, 1337.33, 3129, 19.30, 368, 180, 27),
    ElementRecord("B", 5, 10.81, 87, nan, 2.04, 3, 2349, 4200, 2.34, 565, 320, nan),
    ElementRecord("Be", 4, 9.0121831, 112, 112, 1.57, 2, 1560, 2742, 1.85, 324, 130, 132),
    ElementRecord("C", 6, 12.011, 67, nan, 2.55, 4, 3915, 4300, 2.26, 716, 33, nan),
    ElementRecord("Ca", 20, 40.078, 197, 197, 1.00, 2, 1115, 1757, 1.55, 178, 17, 7),
    ElementRecord("Cd", 48, 112.414, 151, 151, 1.69, 12, 594.22, 1040, 8.65, 112, 42, 19),
    ElementRecord("Ce", 58, 140.116, 181, 181, 1.12, 4, 1068, 3716, 6.77, 398, 22, 14),
    ElementRecord("Co", 27, 58.933194, 125, 125, 1.88, 9, 1768, 3200, 8.90, 424, 180, 75),
    ElementRecord("Cr", 24, 51.9961, 128, 128, 1.66, 6, 2180, 2944, 7.19, 397, 160, 115),
    ElementRecord("Cu", 29, 63.546, 128, 128, 1.90, 11, 1357.77, 2835, 8.96, 337, 140, 48),
    ElementRecord("Dy", 66, 162.5, 178, 178, 1.22, 3, 1680, 2840, 8.54, 291, 41, 25),
    ElementRecord("Er", 68, 167.259, 176, 176, 1.24, 3, 1802, 3141, 9.07, 316, 44, 28),
    ElementRecord("Eu", 63, 151.964, 185, 185, 1.20, 2, 1099, 1802, 5.24, 176, 8, 7),
    ElementRecord("Fe", 26, 55.845, 126, 126, 1.83, 8, 1811, 3134, 7.87, 413, 170, 82),
    ElementRecord("Ga", 31, 69.723, 135, 135, 1.81, 3, 302.91, 2477, 5.91, 277, 56, 29),
    ElementRecord("Gd", 64, 157.25, 180, 180, 1.20, 3, 1585, 3273, 7.90, 398, 38, 22),
    ElementRecord("Ge", 32, 72.630, 125, 125, 2.01, 4, 1211.40, 3106, 5.32, 377, 75, 41),
    ElementRecord("Hf", 72, 178.49, 159, 159, 1.30, 4, 2506, 4876, 13.31, 619, 110, 30),
    ElementRecord("Ho", 67, 164.93033, 176, 176, 1.23, 3, 1734, 2993, 8.80, 301, 40, 26),
    ElementRecord("In", 49, 114.818, 167, 167, 1.78, 3, 429.75, 2345, 7.31, 243, 48, 12),
    ElementRecord("Ir", 77, 192.217, 136, 136, 2.20, 9, 2719, 4403, 22.56, 669, 320, 210),
    ElementRecord("La", 57, 138.90547, 187, 187, 1.10, 3, 1193, 3737, 6.15, 431, 28, 14),
    ElementRecord("Li", 3, 6.94, 152, 152, 0.98, 1, 453.65, 1603, 0.53, 159, 11, 4),
    ElementRecord("Lu", 71, 174.9668, 174, 174, 1.27, 3, 1925, 3675, 9.84, 428, 48, 27),
    ElementRecord("Mg", 12, 24.305, 160, 160, 1.31, 2, 923, 1363, 1.74, 147, 45, 17),
    ElementRecord("Mn", 25, 54.938044, 127, 127, 1.55, 7, 1519, 2334, 7.30, 281, 120, nan),
    ElementRecord("Mo", 42, 95.95, 139, 139, 2.16, 6, 2896, 4912, 10.28, 658, 230, 126),
    ElementRecord("N", 7, 14.007, 56, nan, 3.04, 5, 63.15, 77.36, 0.00125, nan, nan, nan),
    ElementRecord("Na", 11, 22.98976928, 186, 186, 0.93, 1, 370.87, 1156, 0.97, 108, 6, 3),
    ElementRecord("Nb", 41, 92.90637, 146, 146, 1.60, 5, 2750, 5017, 8.57, 733, 170, 38),
    ElementRecord("Nd", 60, 144.242, 181, 181, 1.14, 3, 1297, 3347, 7.01, 328, 32, 16),
    ElementRecord("Ni", 28, 58.6934, 124, 124, 1.91, 10, 1728, 3186, 8.91, 430, 180, 76),
    ElementRecord("O", 8, 15.999, 48, nan, 3.44, 6, 54.36, 90.20, 0.00143, nan, nan, nan),
    ElementRecord("Os", 76, 190.23, 135, 135, 2.20, 8, 3306, 5285, 22.59, 791, 400, 222),
    ElementRecord("Pb", 82, 207.2, 175, 175, 2.33, 4, 600.61, 2022, 11.34, 195, 46, 5.6),
    ElementRecord("Pd", 46, 106.42, 137, 137, 2.20, 10, 1828.05, 3236, 12.02, 376, 180, 44),
    ElementRecord("Pt", 78, 195.084, 139, 139, 2.28, 10, 2041.4, 4098, 21.45, 565, 230, 61),
    ElementRecord("Re", 75, 186.207, 137, 137, 1.90, 7, 3459, 5869, 21.02, 775, 370, 178),
    ElementRecord("Rh", 45, 102.9055, 134, 134, 2.28, 9, 2237, 3968, 12.41, 556, 270, 150),
    ElementRecord("Ru", 44, 101.07, 134, 134, 2.20, 8, 2607, 4423, 12.37, 650, 320, 173),
    ElementRecord("Sc", 21, 44.955908, 162, 162, 1.36, 3, 1814, 3109, 2.99, 378, 57, 29),
    ElementRecord("Si", 14, 28.085, 111, 111, 1.90, 4, 1687, 3538, 2.33, 446, 100, nan),
    ElementRecord("Sn", 50, 118.710, 158, 158, 1.96, 4, 505.08, 2875, 7.31, 302, 58, 18),
    ElementRecord("Ta", 73, 180.94788, 146, 146, 1.50, 5, 3290, 5731, 16.69, 782, 200, 69),
    ElementRecord("Tb", 65, 158.92535, 177, 177, 1.20, 3, 1629, 3503, 8.23, 391, 38, 22),
    ElementRecord("Ti", 22, 47.867, 147, 147, 1.54, 4, 1941, 3560, 4.51, 470, 110, 44),
    ElementRecord("V", 23, 50.9415, 134, 134, 1.63, 5, 2183, 3680, 6.11, 515, 160, 47),
    ElementRecord("W", 74, 183.84, 139, 139, 2.36, 6, 3695, 5828, 19.25, 849, 310, 161),
    ElementRecord("Y", 39, 88.90584, 180, 180, 1.22, 3, 1799, 3609, 4.47, 422, 41, 26),
    ElementRecord("Yb", 70, 173.045, 176, 176, 1.10, 2, 1097, 1469, 6.90, 152, 31, 10),
    ElementRecord("Zn", 30, 65.38, 134, 134, 1.65, 12, 692.68, 1180, 7.14, 130, 70, 43),
    ElementRecord("Zr", 40, 91.224, 160, 160, 1.33, 4, 2128, 4682, 6.52, 608, 92, 33),
]


def element_property_table() -> pd.DataFrame:
    return pd.DataFrame([record.__dict__ for record in _RECORDS]).set_index("element")


def known_elements() -> set[str]:
    return set(element_property_table().index)
