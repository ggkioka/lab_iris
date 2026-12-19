import matplotlib.pyplot as plt

def scatter_petals(df, outpath):
    fig, ax = plt.subplots(figsize=(6, 4))
    for species, group in df.groupby("Species"):
        ax.scatter(group["PetalLengthCm"], group["PetalWidthCm"], label=species)
    ax.set_xlabel("Petal length (cm)")
    ax.set_ylabel("Petal width (cm)")
    ax.set_title("Dimensions of petals in Iris DAtaset")
    ax.legend()
    fig.tight_layout()
    fig.savefig(outpath, dpi=300)
    plt.close(fig)

def bar_means(means, column, outpath):
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar(means.index, means[column])
    ax.set_ylabel(f"Mean {column} (cm)")
    ax.set_title(f"Mean {column} per species")
    fig.savefig(outpath, dpi=300)
    plt.close(fig)