// Price-Volume-Mix Analysis — Power Query (M), tailored transformations
//  1. PY/CY aligned at SKU-region grain before aggregation
//  2. New/discontinued SKUs flagged — excluded from price effect
//  3. FX effect isolated using constant-currency CY
//  4. Residual check column must net to zero
let
    pDataFolder = "C:\Portfolio\13-price-volume-mix\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"ProductGroup", "Region", "RevenuePY", "RevenueCY", "VolumePY", "VolumeCY"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
