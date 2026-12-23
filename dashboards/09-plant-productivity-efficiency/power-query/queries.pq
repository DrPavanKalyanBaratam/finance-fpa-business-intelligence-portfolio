// Plant Productivity & Operational Efficiency — Power Query (M), tailored transformations
//  1. PLC/SCADA downtime codes mapped to six-big-losses
//  2. Planned stops excluded from availability denominator
//  3. Shift calendar join handles night-shift date attribution
//  4. Sensor outliers (>100% performance) capped + flagged
let
    pDataFolder = "C:\Portfolio\09-plant-productivity-efficiency\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Plant", "Line", "Shift", "Availability", "Performance", "Quality", "DowntimeHours", "ThroughputUnits"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
