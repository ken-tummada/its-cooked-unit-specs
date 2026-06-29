export type Dimension = "volume" | "count" | "mass";
export interface MeasurementUnit {
    dimension: Dimension;
    toBase: number;
}
export declare const MEASUREMENT_UNITS: Record<string, MeasurementUnit>;
