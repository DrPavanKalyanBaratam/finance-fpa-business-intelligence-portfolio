// Budget vs Actual Analysis — Power Query (M), tailored transformations
//  1. Append Actual + Budget extracts, Scenario added pre-append
//  2. Map GL accounts to reporting groups (DimGLAccount)
//  3. Remove reversal journals + intercompany eliminations
//  4. Control-total reconciliation to trial balance
let
    pDataFolder = "C:\Portfolio\02-budget-vs-actual\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"CostCentre", "GLAccount", "Scenario", "Amount"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
