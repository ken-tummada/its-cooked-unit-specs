// AUTO-GENERATED from units.json. Do not edit by hand.
export type Dimension = "volume" | "count" | "mass";
export interface MeasurementUnit {
  dimension: Dimension;
  toBase: number;
};

export const MEASUREMENT_UNITS: Record<string, MeasurementUnit> = {
  "none": {
    dimension: "count",
    toBase: 1,
  },
  "tsp": {
    dimension: "volume",
    toBase: 4.92892159375,
  },
  "tbsp": {
    dimension: "volume",
    toBase: 14.78676478125,
  },
  "fl_oz": {
    dimension: "volume",
    toBase: 29.5735295625,
  },
  "cup": {
    dimension: "volume",
    toBase: 236.5882365,
  },
  "pint": {
    dimension: "volume",
    toBase: 473.176473,
  },
  "quart": {
    dimension: "volume",
    toBase: 946.352946,
  },
  "gallon": {
    dimension: "volume",
    toBase: 3785.411784,
  },
  "ml": {
    dimension: "volume",
    toBase: 1,
  },
  "l": {
    dimension: "volume",
    toBase: 1000,
  },
  "mg": {
    dimension: "mass",
    toBase: 0.001,
  },
  "g": {
    dimension: "mass",
    toBase: 1,
  },
  "kg": {
    dimension: "mass",
    toBase: 1000,
  },
  "mass_oz": {
    dimension: "mass",
    toBase: 28.349523125,
  },
  "lb": {
    dimension: "mass",
    toBase: 453.59237,
  },
};