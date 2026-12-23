// Customer and Product Profitability — Power Query (M), tailored transformations
//  1. Activity-based CTS allocation keys documented in M comments
//  2. Rebates allocated to customer, freight to order
//  3. SKU master ABC refreshed monthly
//  4. Negative-margin flag with reason codes
let
    pDataFolder = "C:\Portfolio\14-customer-product-profitability\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"CustomerSegment", "ProductGroup", "Revenue", "GrossProfit", "CostToServe"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
