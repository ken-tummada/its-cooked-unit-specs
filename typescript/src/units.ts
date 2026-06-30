// AUTO-GENERATED from units.json. Do not edit by hand.
export type Dimension = "mass" | "volume" | "count";

export type MeasurementUnit = "none" | "tsp" | "tbsp" | "fl_oz" | "cup" | "pint" | "quart" | "gallon" | "ml" | "l" | "mg" | "g" | "kg" | "mass_oz" | "lb";

export interface MeasurementUnitValue {
  name: string;
  dimension: Dimension;
  toBase: number;
};

export const MEASUREMENT_UNITS: Record<MeasurementUnit, MeasurementUnitValue> = {
  "none": {
    name: "",
    dimension: "count",
    toBase: 1,
  },
  "tsp": {
    name: "tsp.",
    dimension: "volume",
    toBase: 4.92892159375,
  },
  "tbsp": {
    name: "tbsp.",
    dimension: "volume",
    toBase: 14.78676478125,
  },
  "fl_oz": {
    name: "fl oz.",
    dimension: "volume",
    toBase: 29.5735295625,
  },
  "cup": {
    name: "cup",
    dimension: "volume",
    toBase: 236.5882365,
  },
  "pint": {
    name: "pint",
    dimension: "volume",
    toBase: 473.176473,
  },
  "quart": {
    name: "quart",
    dimension: "volume",
    toBase: 946.352946,
  },
  "gallon": {
    name: "gallon",
    dimension: "volume",
    toBase: 3785.411784,
  },
  "ml": {
    name: "ml",
    dimension: "volume",
    toBase: 1,
  },
  "l": {
    name: "l",
    dimension: "volume",
    toBase: 1000,
  },
  "mg": {
    name: "mg",
    dimension: "mass",
    toBase: 0.001,
  },
  "g": {
    name: "g",
    dimension: "mass",
    toBase: 1,
  },
  "kg": {
    name: "kg",
    dimension: "mass",
    toBase: 1000,
  },
  "mass_oz": {
    name: "oz.",
    dimension: "mass",
    toBase: 28.349523125,
  },
  "lb": {
    name: "lbs.",
    dimension: "mass",
    toBase: 453.59237,
  },
};