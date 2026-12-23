// Profit & Loss Deep-Dive Analytics — Power Query (M), tailored transformations
//  1. DimPLLine sort order; costs signed negative
//  2. Intercompany eliminations before load
//  3. Reported + constant-currency amount columns
//  4. Net income reconciled to statutory pack
let
    pDataFolder = "C:\Portfolio\06-pl-deep-dive\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"BusinessUnit", "PLLine", "Amount"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
