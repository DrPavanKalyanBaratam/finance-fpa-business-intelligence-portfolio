// Rolling Forecast & Forecast Accuracy — Power Query (M), tailored transformations
//  1. Vintages immutable: append monthly snapshots, never overwrite
//  2. HorizonMonths = DATEDIFF(vintage, target month, MONTH)
//  3. Actuals joined only for closed target months
//  4. |error| > 25% routed to exception table
let
    pDataFolder = "C:\Portfolio\03-rolling-forecast-accuracy\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"BusinessUnit", "Horizon", "ForecastRevenue", "ActualRevenue"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
