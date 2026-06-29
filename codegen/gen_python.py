from data import load_units

units = load_units()
lines = [
    "# AUTO-GENERATED from units.json. Do not edit by hand.",
    "from typing import Dict",
    "from enum import Enum",
    "",
    "class Dimension(Enum):",
    '    COUNT = "count"',
    '    MASS = "mass"',
    '    VOLUME = "volume"',
    "",
    "class MeasurementUnit:",
    "    dimension: Dimension",
    "    to_base: float",
    "",
    "    def __init__(self, dimension: Dimension, to_base: float) -> None:",
    "        self.dimension = dimension",
    "        self.to_base = to_base",
    "",
    "MEASUREMENT_UNITS: Dict[str, MeasurementUnit] = {",
]

for key, spec in units.items():
    lines.append(f'    "{key}": MeasurementUnit(')
    lines.append(f'        dimension=Dimension("{spec["dimension"]}"),')
    lines.append(f"        to_base={spec['toBase']},")
    lines.append(f"    ),")  # noqa: F541

lines.append("}")

with open("python/src/unit_specs/measurement_units.py", "w") as f:
    f.write("\n".join(lines))
