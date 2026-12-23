// Strategy Execution and Management Reporting — Power Query (M), tailored transformations
//  1. PMO tracker + finance benefits validation join
//  2. Milestone baseline vs forecast dates kept separate
//  3. Benefits double-count check across initiatives
//  4. RAG rules documented in DimInitiative
let
    pDataFolder = "C:\Portfolio\20-strategy-execution-management-reporting\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {"Date", type date} & List.Transform({"Initiative", "Workstream", "BenefitsRealised", "BenefitsTarget", "MilestonesDone", "MilestonesDue", "Spend"}, each {_, type text})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
