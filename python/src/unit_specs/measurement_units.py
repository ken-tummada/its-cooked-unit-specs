# AUTO-GENERATED from units.json. Do not edit by hand.
from typing import Dict
from enum import Enum

class Dimension(Enum):
    MASS = "mass"
    VOLUME = "volume"
    COUNT = "count"

class MeasurementUnit(Enum):
    NONE = "none"
    TSP = "tsp"
    TBSP = "tbsp"
    FL_OZ = "fl_oz"
    CUP = "cup"
    PINT = "pint"
    QUART = "quart"
    GALLON = "gallon"
    ML = "ml"
    L = "l"
    MG = "mg"
    G = "g"
    KG = "kg"
    MASS_OZ = "mass_oz"
    LB = "lb"

class MeasurementUnitValue:
    dimension: Dimension
    to_base: float

    def __init__(self, name: str, dimension: Dimension, to_base: float) -> None:
        self.name = name
        self.dimension = dimension
        self.to_base = to_base

MEASUREMENT_UNITS: Dict[MeasurementUnit, MeasurementUnitValue] = {
    MeasurementUnit("none"): MeasurementUnitValue(
        name="",
        dimension=Dimension("count"),
        to_base=1,
    ),
    MeasurementUnit("tsp"): MeasurementUnitValue(
        name="tsp.",
        dimension=Dimension("volume"),
        to_base=4.92892159375,
    ),
    MeasurementUnit("tbsp"): MeasurementUnitValue(
        name="tbsp.",
        dimension=Dimension("volume"),
        to_base=14.78676478125,
    ),
    MeasurementUnit("fl_oz"): MeasurementUnitValue(
        name="fl oz.",
        dimension=Dimension("volume"),
        to_base=29.5735295625,
    ),
    MeasurementUnit("cup"): MeasurementUnitValue(
        name="cup",
        dimension=Dimension("volume"),
        to_base=236.5882365,
    ),
    MeasurementUnit("pint"): MeasurementUnitValue(
        name="pint",
        dimension=Dimension("volume"),
        to_base=473.176473,
    ),
    MeasurementUnit("quart"): MeasurementUnitValue(
        name="quart",
        dimension=Dimension("volume"),
        to_base=946.352946,
    ),
    MeasurementUnit("gallon"): MeasurementUnitValue(
        name="gallon",
        dimension=Dimension("volume"),
        to_base=3785.411784,
    ),
    MeasurementUnit("ml"): MeasurementUnitValue(
        name="ml",
        dimension=Dimension("volume"),
        to_base=1,
    ),
    MeasurementUnit("l"): MeasurementUnitValue(
        name="l",
        dimension=Dimension("volume"),
        to_base=1000,
    ),
    MeasurementUnit("mg"): MeasurementUnitValue(
        name="mg",
        dimension=Dimension("mass"),
        to_base=0.001,
    ),
    MeasurementUnit("g"): MeasurementUnitValue(
        name="g",
        dimension=Dimension("mass"),
        to_base=1,
    ),
    MeasurementUnit("kg"): MeasurementUnitValue(
        name="kg",
        dimension=Dimension("mass"),
        to_base=1000,
    ),
    MeasurementUnit("mass_oz"): MeasurementUnitValue(
        name="oz.",
        dimension=Dimension("mass"),
        to_base=28.349523125,
    ),
    MeasurementUnit("lb"): MeasurementUnitValue(
        name="lbs.",
        dimension=Dimension("mass"),
        to_base=453.59237,
    ),
}