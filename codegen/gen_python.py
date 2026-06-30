from data import load_units

units = load_units()
lines = [
    "# AUTO-GENERATED from units.json. Do not edit by hand.",
    "from typing import Dict",
    "from enum import Enum",
    "",
    "class Dimension(Enum):",
]

dims = set([v["dimension"] for v in units.values()])

for dim in dims:
    lines.append(f'    {dim.upper()} = "{dim}"')

lines += [
    "",
    "class MeasurementUnit(Enum):",
]

for key in units:
    lines.append(f'    {key.upper()} = "{key}"')

lines += [
    "",
    "class MeasurementUnitValue:",
    "    dimension: Dimension",
    "    to_base: float",
    "",
    "    def __init__(self, name: str, dimension: Dimension, to_base: float) -> None:",
    "        self.name = name",
    "        self.dimension = dimension",
    "        self.to_base = to_base",
    "",
    "MEASUREMENT_UNITS: Dict[MeasurementUnit, MeasurementUnitValue] = {",
]

for key, spec in units.items():
    lines.append(f'    MeasurementUnit("{key}"): MeasurementUnitValue(')
    lines.append(f'        name="{spec["name"]}",')
    lines.append(f'        dimension=Dimension("{spec["dimension"]}"),')
    lines.append(f"        to_base={spec['toBase']},")
    lines.append(f"    ),")  # noqa: F541

lines.append("}")

with open("python/src/unit_specs/measurement_units.py", "w") as f:
    f.write("\n".join(lines))
