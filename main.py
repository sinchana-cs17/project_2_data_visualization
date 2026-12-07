from pathlib import Path
import argparse
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs"
DATA_DIR.mkdir(exist_ok=True)
OUT_DIR.mkdir(exist_ok=True)

def load_data():
    """Load the official Seaborn tips example dataset; cache it locally."""
    csv_path = DATA_DIR / "tips.csv"
    if csv_path.exists():
        df = pd.read_csv(csv_path)
    else:
        try:
            df = sns.load_dataset("tips")
        except Exception as exc:
            raise RuntimeError(
                "Could not download the Seaborn tips dataset. Connect to the internet "
                "once and run again, or place the official tips.csv file in the data folder."
            ) from exc
        df.to_csv(csv_path, index=False)

    required = {"total_bill", "tip", "sex", "smoker", "day", "time", "size"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    return df

def create_charts(df):
    sns.set_theme(style="whitegrid", palette="colorblind", context="notebook")
    plt.rcParams.update({"figure.dpi": 120, "axes.titleweight": "bold",
                         "axes.titlesize": 12, "axes.labelsize": 10})

    # 1. Histogram: distribution of bills
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=df, x="total_bill", bins=20, kde=True, color="#3977A8", ax=ax)
    ax.set(title="Most restaurant bills are concentrated at lower values",
           xlabel="Total bill (USD)", ylabel="Number of meals")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "01_bill_histogram.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # 2. Box plot: compare tips across days
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x="day", y="tip", order=["Thur", "Fri", "Sat", "Sun"],
                color="#8BB8A8", ax=ax)
    ax.set(title="Tip amounts vary across days",
           xlabel="Day of week", ylabel="Tip (USD)")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "02_tips_by_day_boxplot.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # 3. Scatter plot: bill and tip relationship
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(data=df, x="total_bill", y="tip", hue="time",
                    palette="colorblind", alpha=.8, s=55, ax=ax)
    ax.set(title="Larger bills generally come with larger tips",
           xlabel="Total bill (USD)", ylabel="Tip (USD)")
    ax.legend(title="Meal time")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "03_bill_vs_tip_scatter.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # 4. Correlation heatmap
    numeric_corr = df.select_dtypes(include="number").corr()
    fig, ax = plt.subplots(figsize=(7, 5.5))
    sns.heatmap(numeric_corr, annot=True, fmt=".2f", cmap="Blues",
                vmin=-1, vmax=1, square=True, linewidths=.5, ax=ax)
    ax.set_title("Correlation between numerical variables")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "04_correlation_heatmap.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Combined 2x2 dashboard requested in the learner guide
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    sns.histplot(data=df, x="total_bill", bins=20, kde=True,
                 color="#3977A8", ax=axes[0, 0])
    axes[0, 0].set(title="Bill distribution", xlabel="Total bill (USD)", ylabel="Meals")

    sns.boxplot(data=df, x="day", y="tip", order=["Thur", "Fri", "Sat", "Sun"],
                color="#8BB8A8", ax=axes[0, 1])
    axes[0, 1].set(title="Tips by day", xlabel="Day", ylabel="Tip (USD)")

    sns.scatterplot(data=df, x="total_bill", y="tip", hue="time",
                    palette="colorblind", alpha=.8, ax=axes[1, 0])
    axes[1, 0].set(title="Bill amount vs tip", xlabel="Total bill (USD)", ylabel="Tip (USD)")

    sns.heatmap(numeric_corr, annot=True, fmt=".2f", cmap="Blues",
                vmin=-1, vmax=1, ax=axes[1, 1])
    axes[1, 1].set_title("Numerical correlation")

    fig.suptitle("Restaurant Tips — Data Visualization Dashboard",
                 fontsize=16, fontweight="bold", y=1.02)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "tips_dashboard.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

def write_takeaways(df):
    corr = df[["total_bill", "tip"]].corr().iloc[0, 1]
    avg_tip_by_day = df.groupby("day")["tip"].mean().sort_values(ascending=False)
    strongest_day = avg_tip_by_day.index[0]
    median_bill = df["total_bill"].median()
    text = f"""PROJECT 02 — DATA VISUALIZATION WITH MATPLOTLIB & SEABORN
Dataset: Seaborn Tips dataset
Rows analysed: {len(df)}

CHART TAKEAWAYS
1. Histogram: The median total bill is ${median_bill:.2f}; the histogram shows how bill amounts are distributed.
2. Box plot: {strongest_day} has the highest average tip in this dataset (${avg_tip_by_day.iloc[0]:.2f}); distributions overlap, so this is descriptive rather than proof of cause.
3. Scatter plot: Total bill and tip have a positive correlation of {corr:.2f}; larger bills generally tend to be associated with larger tips.
4. Correlation heatmap: The strongest positive relationship among the numeric columns is identified by comparing the annotated correlation values.

INTERPRETATION NOTE
Correlation describes association, not causation. The dataset represents recorded restaurant bills and should not be treated as a universal rule about tipping.
"""
    (OUT_DIR / "takeaways.txt").write_text(text, encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description="Create restaurant tips data visualizations.")
    parser.add_argument("--show", action="store_true", help="Display the combined dashboard after saving.")
    args = parser.parse_args()
    df = load_data()
    create_charts(df)
    write_takeaways(df)
    print(f"Loaded {len(df)} records.")
    print("Created charts and takeaways in the outputs/ folder.")
    if args.show:
        image = plt.imread(OUT_DIR / "tips_dashboard.png")
        plt.figure(figsize=(13, 9))
        plt.imshow(image)
        plt.axis("off")
        plt.show()

if __name__ == "__main__":
    main()
