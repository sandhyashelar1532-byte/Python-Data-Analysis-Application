from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

def create_visualizations(df, output_dir):
    """Save subject comparison, score distribution and correlation charts."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    created = []

    subjects = [c for c in ["math_score", "science_score", "english_score"] if c in df.columns]
    if subjects:
        averages = df[subjects].mean()
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.barplot(x=averages.index.str.replace("_score", "").str.title(),
                    y=averages.values, ax=ax)
        ax.set_title("Average Score by Subject")
        ax.set_xlabel("Subject")
        ax.set_ylabel("Average score")
        ax.set_ylim(0, 100)
        fig.tight_layout()
        path = output_dir / "subject_comparison.png"
        fig.savefig(path, dpi=150)
        plt.close(fig)
        created.append(path)

        fig, ax = plt.subplots(figsize=(8, 5))
        for column in subjects:
            sns.histplot(df[column].dropna(), kde=True, label=column.replace("_score", "").title(),
                         ax=ax, element="step", stat="density", common_norm=False)
        ax.set_title("Student Score Distributions")
        ax.set_xlabel("Score")
        ax.legend()
        fig.tight_layout()
        path = output_dir / "score_distribution.png"
        fig.savefig(path, dpi=150)
        plt.close(fig)
        created.append(path)

        if len(subjects) > 1:
            fig, ax = plt.subplots(figsize=(7, 5))
            sns.heatmap(df[subjects].corr(), annot=True, cmap="coolwarm",
                        vmin=-1, vmax=1, ax=ax)
            ax.set_title("Subject Score Correlation")
            fig.tight_layout()
            path = output_dir / "correlation_heatmap.png"
            fig.savefig(path, dpi=150)
            plt.close(fig)
            created.append(path)

    if "performance" in df.columns:
        fig, ax = plt.subplots(figsize=(7, 5))
        order = df["performance"].value_counts().index
        sns.countplot(data=df, x="performance", order=order, ax=ax)
        ax.set_title("Student Performance Categories")
        ax.set_xlabel("Performance")
        ax.set_ylabel("Number of students")
        fig.tight_layout()
        path = output_dir / "performance_categories.png"
        fig.savefig(path, dpi=150)
        plt.close(fig)
        created.append(path)

    return created
