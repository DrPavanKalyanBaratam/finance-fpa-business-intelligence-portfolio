// Commercial Forecasting — Power Query (M)
// In Power BI Desktop: Transform data > New Source > Blank Query > Advanced Editor, paste, set pFolder.
let
    pFolder = "C:\\PowerBI\\16-commercial-forecasting\\data",   // <-- point to this dashboard's data folder
    Source = Csv.Document(
        File.Contents(pFolder & "\\fact_data.csv"),
        [Delimiter = ",", Columns = 7 + 3, Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {
        {"Date", type date}, {"Year", Int64.Type}, {"Month", Int64.Type},
        {"Month Name", type text}, {"Quarter", type text},
        {"Channel", type text}, {"Scenario", type text}
    }),
    Measures = Table.TransformColumnTypes(Typed,
        List.Transform({"Forecast Revenue", "Actual Revenue", "Pipeline Value"}, each {_, type number})),
    Cleaned = Table.SelectRows(Measures, each [Date] <> null),
    Sorted = Table.Sort(Cleaned, {{"Date", Order.Ascending}, {"Channel", Order.Ascending}})
in
    Sorted
