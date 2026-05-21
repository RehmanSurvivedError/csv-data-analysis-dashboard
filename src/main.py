from src.data_loader import (
    load_csv,
    preview_df,
    get_shape,
    get_columns
)

from src.data_cleaner import (
    check_missing_values,
    remove_duplicates,
    fill_missing_values
)

from src.analyzer import (
    statistics_report,
    get_mean
)

from src.report_generator import (
    generate_summary_report,
    generate_insights,
    export_report
)

from src.visualizer import (
    create_bar_chart,
    create_line_chart,
    create_histogram
)


def main() -> None:


    df = load_csv("data/raw/Dirty dataset.csv")
    df = df.loc[:, ~df.columns.duplicated()]

    preview_df(df)

    print("\nShape:", get_shape(df))
    print("\nColumns:", get_columns(df))


    print("\nMissing Values:")
    print(check_missing_values(df))


    df = remove_duplicates(df)

    if "Age" in df.columns:
        df = fill_missing_values(df, "Age", df["Age"].mean())

    print("\nStatistics Report:")
    print(statistics_report(df))

    if "Age" in df.columns:
        print("\nMean Age:", get_mean(df, "Age"))

    report = generate_summary_report(df)

    insights = generate_insights(df)

    report += "\n\nINSIGHTS\n"
    report += "-" * 40 + "\n"

    for insight in insights:
        report += f"- {insight}\n"
    export_report(report, "reports/summary_report.txt")

    print(df.columns)

    if "Section" in df.columns:
        create_bar_chart(
            df,
            "Section",
            "reports/charts/bar_chart.png"
        )

    if "CGPA" in df.columns:

        create_line_chart(
            df,
            "CGPA",
            "reports/charts/line_chart.png"
        )

        create_histogram(
            df,
            "CGPA",
            "reports/charts/histogram.png"
        )

    print("\nProject executed successfully.")


if __name__ == "__main__":
    main()