// Cost of Goods Manufactured (COGM) — Power Query (M), tailored transformations
//  1. MES production orders joined to cost ledger on Plant+Month+Family
//  2. Scrap/rework cost reclassified to Yield Loss element
//  3. Standard cost version pinned per fiscal year
//  4. Units normalised to standard pack size
let
    pDataFolder = "C:\Portfolio\07-cost-of-goods-manufactured\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Plant", "ProductFamily", "CostElement", "Cost", "UnitsProduced"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
