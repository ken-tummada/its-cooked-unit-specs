export type Dimension = "mass" | "volume" | "count";
export type MeasurementUnit = "none" | "tsp" | "tbsp" | "fl_oz" | "cup" | "pint" | "quart" | "gallon" | "ml" | "l" | "mg" | "g" | "kg" | "mass_oz" | "lb";
export interface MeasurementUnitValue {
    name: string;
    dimension: Dimension;
    toBase: number;
}
export declare const MEASUREMENT_UNITS: Record<MeasurementUnit, MeasurementUnitValue>;
