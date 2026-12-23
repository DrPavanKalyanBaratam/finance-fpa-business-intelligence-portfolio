// Revenue Growth & Sales Performance — Power Query (M)
// In Power BI Desktop: Transform data > New Source > Blank Query > Advanced Editor, paste, set pFolder.
let
    pFolder = "C:\\PowerBI\\12-revenue-growth-sales-performance\\data",   // <-- point to this dashboard's data folder
    Source = Csv.Document(
        File.Contents(pFolder & "\\fact_data.csv"),
        [Delimiter = ",", Columns = 7 + 3, Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {
        {"Date", type date}, {"Year", Int64.Type}, {"Month", Int64.Type},
        {"Month Name", type text}, {"Quarter", type text},
        {"Sales Region", type text}, {"Scenario", type text}
    }),
    Measures = Table.TransformColumnTypes(Typed,
        List.Transform({"Revenue", "Units Sold", "New Customers"}, each {_, type number})),
    Cleaned = Table.SelectRows(Measures, each [Date] <> null),
    Sorted = Table.Sort(Cleaned, {{"Date", Order.Ascending}, {"Sales Region", Order.Ascending}})
in
    Sorted
