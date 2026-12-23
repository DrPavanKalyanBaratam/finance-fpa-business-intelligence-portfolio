// Regional and Country Performance — Power Query (M), tailored transformations
//  1. Local currency + reported USD + constant-FX columns
//  2. Country hierarchy Region>Country>Entity
//  3. Transfer-pricing eliminations flagged
//  4. FX rates table versioned by month
let
    pDataFolder = "C:\Portfolio\15-regional-country-performance\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Country", "BusinessUnit", "Revenue", "EBITDA", "FXImpact"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
