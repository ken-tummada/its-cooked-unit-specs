# AUTO-GENERATED from units.json. Do not edit by hand.
from typing import Dict
from enum import Enum

class Dimension(Enum):
    COUNT = "count"
    MASS = "mass"
    VOLUME = "volume"

class MeasurementUnit:
    dimension: Dimension
    to_base: float

    def __init__(self, dimension: Dimension, to_base: float) -> None:
        self.dimension = dimension
        self.to_base = to_base

MEASUREMENT_UNITS: Dict[str, MeasurementUnit] = {
    "none": MeasurementUnit(
        dimension=Dimension("count"),
        to_base=1,
    ),
    "tsp": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=4.92892159375,
    ),
    "tbsp": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=14.78676478125,
    ),
    "fl_oz": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=29.5735295625,
    ),
    "cup": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=236.5882365,
    ),
    "pint": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=473.176473,
    ),
    "quart": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=946.352946,
    ),
    "gallon": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=3785.411784,
    ),
    "ml": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=1,
    ),
    "l": MeasurementUnit(
        dimension=Dimension("volume"),
        to_base=1000,
    ),
    "mg": MeasurementUnit(
        dimension=Dimension("mass"),
        to_base=0.001,
    ),
    "g": MeasurementUnit(
        dimension=Dimension("mass"),
        to_base=1,
    ),
    "kg": MeasurementUnit(
        dimension=Dimension("mass"),
        to_base=1000,
    ),
    "mass_oz": MeasurementUnit(
        dimension=Dimension("mass"),
        to_base=28.349523125,
    ),
    "lb": MeasurementUnit(
        dimension=Dimension("mass"),
        to_base=453.59237,
    ),
}