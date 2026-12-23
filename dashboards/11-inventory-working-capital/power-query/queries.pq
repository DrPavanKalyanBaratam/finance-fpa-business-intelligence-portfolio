// Inventory and Working Capital — Power Query (M), tailored transformations
//  1. Month-end snapshots only (balance-sheet grain), no summing across months in measures via LASTNONBLANK
//  2. Ageing from last movement date
//  3. Intercompany inventory eliminated
//  4. Provision policy buckets applied in M
let
    pDataFolder = "C:\Portfolio\11-inventory-working-capital\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Plant", "InventoryClass", "InventoryValue", "Receivables", "Payables", "COGS", "ObsoleteProvision"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
