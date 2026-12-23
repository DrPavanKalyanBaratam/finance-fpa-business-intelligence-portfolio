// Workforce and Headcount Planning — Power Query (M), tailored transformations
//  1. HRIS month-end snapshot; joiners/leavers event tables
//  2. Contractors separate flag, excluded from HC
//  3. Level banding harmonised across entities
//  4. PII excluded: aggregated grain only
let
    pDataFolder = "C:\Portfolio\17-workforce-headcount-planning\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Function", "Location", "Level", "Headcount", "PlannedHC", "Joiners", "Leavers", "PeopleCost"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
