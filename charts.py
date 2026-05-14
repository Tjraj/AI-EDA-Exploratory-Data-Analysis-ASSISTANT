import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

def plot_nulls(df):
    fig, ax = plt.subplots(figsize=(8, 3))
    null_counts = df.isnull().sum()
    null_counts = null_counts[null_counts > 0]
    if null_counts.empty:
        ax.text(0.5, 0.5, "No missing values found ✅",
                ha="center", va="center", fontsize=13,
                transform=ax.transAxes)
        ax.axis("off")
    else:
        null_counts.plot(kind="bar", ax=ax, color="tomato", edgecolor="white")
        ax.set_title("Missing Values per Column", fontsize=12)
        ax.set_ylabel("Count")
        plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    return fig

def plot_distributions(df):
    numeric_cols = list(df.select_dtypes(include="number").columns[:4])
    if not numeric_cols:
        fig, ax = plt.subplots()
        ax.text(0.5, 0.5, "No numeric columns found",
                ha="center", va="center", transform=ax.transAxes)
        return fig
    n = len(numeric_cols)
    fig, axes = plt.subplots(1, n, figsize=(4 * n, 3))
    if n == 1:
        axes = [axes]
    for i, col in enumerate(numeric_cols):
        axes[i].hist(df[col].dropna(), bins=30, color="steelblue", edgecolor="white")
        axes[i].set_title(col, fontsize=11)
        axes[i].set_xlabel("Value")
        axes[i].set_ylabel("Frequency")
    plt.tight_layout()
    return fig

def plot_correlation(df):
    numeric_df = df.select_dtypes(include="number")
    if numeric_df.shape[1] < 2:
        fig, ax = plt.subplots()
        ax.text(0.5, 0.5, "Not enough numeric columns for correlation",
                ha="center", va="center", transform=ax.transAxes)
        return fig
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.heatmap(numeric_df.corr(), annot=True, fmt=".2f",
                cmap="coolwarm", ax=ax, linewidths=0.5)
    ax.set_title("Correlation Matrix", fontsize=12)
    plt.tight_layout()
    return fig