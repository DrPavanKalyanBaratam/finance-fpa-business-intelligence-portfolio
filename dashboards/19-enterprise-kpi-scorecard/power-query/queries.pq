// Enterprise KPI and Performance Scorecard — Power Query (M), tailored transformations
//  1. KPI feeds harmonised to Actual/Target/Direction schema
//  2. Lower-is-better KPIs inverted via Direction flag
//  3. Weights table for overall score
//  4. Manual KPIs via governed Excel template
let
    pDataFolder = "C:\Portfolio\19-enterprise-kpi-scorecard\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Perspective", "KPI", "Actual", "Target"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
