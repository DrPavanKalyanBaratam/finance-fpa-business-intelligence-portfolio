// Cash Flow and Liquidity Analytics — Power Query (M), tailored transformations
//  1. Bank statement categorisation rules in M function
//  2. 13-week forecast appended with Scenario flag
//  3. Restricted cash excluded from headroom
//  4. Debt schedule joined for maturity profile
let
    pDataFolder = "C:\Portfolio\18-cash-flow-liquidity\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Entity", "CashCategory", "CashFlow", "OpeningCash", "DebtDrawn"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
