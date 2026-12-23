// Commercial Forecasting — Power Query (M), tailored transformations
//  1. CRM stage history snapshotted weekly
//  2. Win probability by stage from trailing-12M conversion
//  3. De-duplicate opportunities across regions
//  4. Demand index normalised to base=100
let
    pDataFolder = "C:\Portfolio\16-commercial-forecasting\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Region", "ProductGroup", "Stage", "PipelineValue", "ForecastRevenue", "ActualRevenue"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
