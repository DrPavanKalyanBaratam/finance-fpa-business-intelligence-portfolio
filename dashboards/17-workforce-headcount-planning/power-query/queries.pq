// Workforce and Headcount Planning — Power Query (M)
// In Power BI Desktop: Transform data > New Source > Blank Query > Advanced Editor, paste, set pFolder.
let
    pFolder = "C:\\PowerBI\\17-workforce-headcount-planning\\data",   // <-- point to this dashboard's data folder
    Source = Csv.Document(
        File.Contents(pFolder & "\\fact_data.csv"),
        [Delimiter = ",", Columns = 7 + 4, Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {
        {"Date", type date}, {"Year", Int64.Type}, {"Month", Int64.Type},
        {"Month Name", type text}, {"Quarter", type text},
        {"Function", type text}, {"Scenario", type text}
    }),
    Measures = Table.TransformColumnTypes(Typed,
        List.Transform({"Headcount", "Payroll Cost", "Open Roles", "Attrition"}, each {_, type number})),
    Cleaned = Table.SelectRows(Measures, each [Date] <> null),
    Sorted = Table.Sort(Cleaned, {{"Date", Order.Ascending}, {"Function", Order.Ascending}})
in
    Sorted
