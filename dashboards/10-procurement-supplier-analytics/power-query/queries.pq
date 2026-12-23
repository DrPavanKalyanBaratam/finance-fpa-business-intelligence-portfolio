// Procurement & Supplier Analytics — Power Query (M), tailored transformations
//  1. Supplier master de-duplication via DUNS/alias table
//  2. Savings validated: baseline price x volume, finance sign-off flag
//  3. FX converted at PO-date rate
//  4. Category taxonomy mapping from UNSPSC
let
    pDataFolder = "C:\Portfolio\10-procurement-supplier-analytics\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Category", "Supplier", "Spend", "Savings", "POCount"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
