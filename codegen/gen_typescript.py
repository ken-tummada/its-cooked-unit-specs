from data import load_units

units = load_units()

dims = set([v["dimension"] for v in units.values()])

lines = [
    "// AUTO-GENERATED from units.json. Do not edit by hand.",
    f"export type Dimension = {' | '.join(f'"{d}"' for d in dims)};",
    "export interface MeasurementUnit {",
    "  dimension: Dimension;",
    "  toBase: number;",
    "};",
    "",
    "export const MEASUREMENT_UNITS: Record<string, MeasurementUnit> = {",
]

for key, spec in units.items():
    lines.append(f'  "{key}": ' + "{")
    lines.append(f'    dimension: "{spec["dimension"]}",')
    lines.append(f"    toBase: {spec['toBase']},")
    lines.append("  },")

lines.append("};")

with open("typescript/src/units.ts", "w") as f:
    f.write("\n".join(lines))
