// Executive Financial Performance — Power Query (M), tailored transformations
//  1. Parameterise pDataFolder + scenario list
//  2. Unpivot ERP scenario columns into Scenario attribute
//  3. Merge DimBusinessUnit for BU hierarchy/ownership
//  4. Flag current month; fiscal year/quarter from DimDate
let
    pDataFolder = "C:\Portfolio\01-executive-financial-performance\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"BusinessUnit", "Scenario", "Revenue", "EBITDA", "NetIncome", "FreeCashFlow", "Capex"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
