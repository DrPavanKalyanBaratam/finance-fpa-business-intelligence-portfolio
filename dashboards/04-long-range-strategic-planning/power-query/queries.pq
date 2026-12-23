// Long-Range Strategic Financial Planning — Power Query (M), tailored transformations
//  1. Scenario submissions appended with Scenario key; base year = actuals
//  2. Drivers in parameter table, never hard-coded in measures
//  3. Planning FX rates by year from DimFX
//  4. Tie scenario revenue to BU submission control totals
let
    pDataFolder = "C:\Portfolio\04-long-range-strategic-planning\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Scenario", "BusinessUnit", "Revenue", "EBITDA", "Capex", "FreeCashFlow", "NetDebt"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
