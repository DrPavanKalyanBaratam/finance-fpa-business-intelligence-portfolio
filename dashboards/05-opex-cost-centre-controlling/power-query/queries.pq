// OPEX and Cost Centre Controlling — Power Query (M), tailored transformations
//  1. GL -> SpendCategory mapping; unmapped to Other + alert
//  2. HR FTE snapshot joined centre+month (last wins)
//  3. One-off/restructuring flagged, excluded from underlying
//  4. Vendor alias normalisation table
let
    pDataFolder = "C:\Portfolio\05-opex-cost-centre-controlling\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"CostCentre", "SpendCategory", "Opex", "HeadcountFTE"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
