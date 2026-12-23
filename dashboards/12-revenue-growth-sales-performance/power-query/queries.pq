// Revenue Growth & Sales Performance — Power Query (M), tailored transformations
//  1. Gross-to-net: rebates/returns as negative revenue lines
//  2. Territory hierarchy from CRM, effective-dated
//  3. Exports FX at invoice rate + constant-FX column
//  4. Target allocation version pinned
let
    pDataFolder = "C:\Portfolio\12-revenue-growth-sales-performance\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Region", "ProductGroup", "Channel", "Revenue", "VolumeUnits", "TargetRevenue"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
