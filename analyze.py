"""Reproduce the 2025 Baltimore City coursework analysis."""
from pathlib import Path
import argparse
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
CHARTS = ROOT / "charts"
DISTRICTS = ["Central", "Eastern", "Northeast", "Northern", "Northwest",
             "Southeast", "Southern", "Southwest", "Western"]
PERIODS = ["Morning", "Afternoon", "Evening", "Night"]
KEYS = ["Year", "Month_Number"]
LABOR = ["Labor_Force", "Employed", "Unemployed", "Unemployment_Rate"]


def aggregate_crime(paths):
    # Read only the date/time and district fields needed for aggregation.
    if isinstance(paths, Path):
        paths = [paths]
    crime = pd.concat([pd.read_csv(path, usecols=["CrimeDateTime", "New_District"])
                       for path in paths], ignore_index=True)
    dates = pd.to_datetime(crime["CrimeDateTime"], errors="coerce", format="mixed")
    if dates.isna().any():
        raise ValueError("Some crime dates could not be parsed.")
    crime["Year"] = dates.dt.year
    crime["Month_Number"] = dates.dt.month
    crime["Month"] = dates.dt.month_name()
    crime = crime[crime["Year"] == 2025].copy()
    crime["New_District"] = crime["New_District"].str.strip().str.title()
    # Derive time bands from hour rather than relying on an existing label.
    crime["Period"] = pd.cut(dates[crime.index].dt.hour,
                             bins=[-1, 5, 11, 17, 23],
                             labels=["Night", "Morning", "Afternoon", "Evening"])
    if not crime["New_District"].isin(DISTRICTS).all():
        raise ValueError("Unexpected or missing police district.")
    monthly = crime.groupby(KEYS + ["Month"]).size().rename("Crime_Record_Count").reset_index()
    district = pd.crosstab([crime["Year"], crime["Month_Number"]], crime["New_District"])
    district = district.reindex(columns=DISTRICTS, fill_value=0).add_prefix("Crime_")
    time = pd.crosstab([crime["Year"], crime["Month_Number"]], crime["Period"])
    time = time.reindex(columns=PERIODS, fill_value=0).add_prefix("Crime_")
    return monthly.merge(district.reset_index(), on=KEYS).merge(time.reset_index(), on=KEYS)


def combine(crime):
    labor = pd.read_csv(DATA / "employment_monthly.csv")
    population = pd.read_csv(DATA / "population.csv")
    # Retain October crime data even though employment data is unavailable.
    df = crime.merge(labor, on=KEYS, how="left", validate="one_to_one")
    df = df.merge(population[["Year", "Population_Estimate"]], on="Year", validate="many_to_one")
    df["Crime_Records_Per_100k"] = df["Crime_Record_Count"] / df["Population_Estimate"] * 100000
    df = df.sort_values("Month_Number")
    districts = ["Crime_" + d for d in DISTRICTS]
    periods = ["Crime_" + p for p in PERIODS]
    assert df["Month_Number"].tolist() == list(range(1, 13))
    assert (df[districts].sum(axis=1) == df["Crime_Record_Count"]).all()
    assert (df[periods].sum(axis=1) == df["Crime_Record_Count"]).all()
    return df


def save_chart(fig, name):
    fig.tight_layout()
    fig.savefig(CHARTS / name, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def analyze(df):
    complete = df.dropna(subset=["Unemployment_Rate"])
    district = df[["Crime_" + d for d in DISTRICTS]].sum()
    district.index = DISTRICTS
    period = df[["Crime_" + p for p in PERIODS]].sum()
    period.index = PERIODS
    r = complete["Unemployment_Rate"].corr(complete["Crime_Record_Count"])
    print("Missing values:\n", df.isna().sum())
    print("\nDescriptive statistics:\n", df[["Crime_Record_Count"] + LABOR].describe().round(2))
    print("\nTotal crime records:", df["Crime_Record_Count"].sum())
    print("Annual records per 100,000:", round(df["Crime_Records_Per_100k"].sum(), 2))
    print("District counts:\n", district.sort_values(ascending=False))
    print("Time-of-day counts:\n", period)
    print("Employment comparisons (Pearson correlation):\n",
          complete[["Crime_Record_Count"] + LABOR].corr()["Crime_Record_Count"].round(3))
    print(f"Unemployment rate vs. crime count: r={r:.3f}, n={len(complete)}")
    print("Correlation is observational and does not establish causation.")
    CHARTS.mkdir(exist_ok=True)
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
    navy, teal = "#164760", "#137C83"
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.plot(df["Month"].str[:3], df["Crime_Record_Count"], marker="o", color=navy, linewidth=2)
    ax.set(title="Monthly reported crime records | Baltimore City, 2025", ylabel="Crime records", ylim=(0, 5500))
    ax.grid(axis="y", alpha=.2)
    save_chart(fig, "monthly_crime.png")

    fig, ax = plt.subplots(figsize=(8, 4.8))
    district.sort_values().plot.barh(ax=ax, color=teal)
    ax.set(title="Reported crime records by police district", xlabel="Crime records (not district rates)", ylabel="")
    ax.grid(axis="x", alpha=.2)
    save_chart(fig, "district_counts.png")

    fig, ax = plt.subplots(figsize=(8, 4.4))
    period.plot.bar(ax=ax, color=navy, rot=0)
    ax.set(title="Reported crime records by time of day", ylabel="Crime records", xlabel="")
    ax.grid(axis="y", alpha=.2)
    save_chart(fig, "time_of_day.png")

    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.plot(df["Month"].str[:3], df["Unemployment_Rate"], marker="o", color=navy, linewidth=2)
    ax.set(title="Monthly unemployment rate | Baltimore City, 2025", ylabel="Unemployment rate (%)", ylim=(0, 7))
    ax.text(9, 0.35, "Oct: unavailable", ha="center", fontsize=9)
    ax.grid(axis="y", alpha=.2)
    save_chart(fig, "monthly_unemployment.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(complete["Unemployment_Rate"], complete["Crime_Records_Per_100k"], s=55, color=teal)
    for _, row in complete.iterrows():
        ax.annotate(row["Month"][:3], (row["Unemployment_Rate"], row["Crime_Records_Per_100k"]),
                    xytext=(5, 4), textcoords="offset points", fontsize=9)
    ax.set(title="Unemployment vs. monthly crime record rate (11 months)",
           xlabel="Unemployment rate (%)", ylabel="Crime records per 100,000 residents")
    ax.set_ylim(620, 920)
    ax.text(.02, .97, f"Pearson r = {r:.2f} | n = {len(complete)}", transform=ax.transAxes, va="top")
    ax.grid(alpha=.2)
    save_chart(fig, "unemployment_vs_crime.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--crime-file", type=Path, help="A single local raw or cleaned incident CSV.")
    source.add_argument("--incident-dir", type=Path, help="Directory of the supplied monthly incident-level CSV.gz files.")
    args = parser.parse_args()
    if args.incident_dir:
        files = sorted(args.incident_dir.glob("crime_2025_*.csv.gz"))
        if len(files) != 12:
            raise ValueError("Expected twelve monthly incident-level files.")
        crime = aggregate_crime(files)
    elif args.crime_file:
        crime = aggregate_crime(args.crime_file)
    else:
        crime = pd.read_csv(DATA / "crime_monthly.csv")
    result = combine(crime)
    reference = pd.read_csv(DATA / "monthly_combined_reference.csv")
    pd.testing.assert_frame_equal(result[reference.columns].reset_index(drop=True),
                                  reference, check_dtype=False, atol=.0001, rtol=0)
    result[reference.columns].to_csv(DATA / "monthly_combined.csv", index=False, float_format="%.4f")
    analyze(result)


if __name__ == "__main__":
    main()
