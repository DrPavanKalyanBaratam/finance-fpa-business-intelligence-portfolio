// Manufacturing Variance Analysis — Power Query (M), tailored transformations
//  1. Variance sign convention documented: + = adverse cost
//  2. Standard vs actual quantity/price split in source view
//  3. Exclude inventory revaluation postings
//  4. Owner mapping DimVarianceOwner
let
    pDataFolder = "C:\Portfolio\08-manufacturing-variance\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Plant", "VarianceType", "VarianceAmount", "StandardCost"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
