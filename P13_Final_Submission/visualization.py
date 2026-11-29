import matplotlib.pyplot as plt
import numpy as np

def charts(df, stats, corr):
    fig, ax = plt.subplots(figsize=(8,4.5))
    ax.hist(df.price_lakh, bins=8, edgecolor='white')
    ax.set(xlabel='Price (INR lakh)', ylabel='Listings', title='Property price distribution')
    yield 'histogram', fig
    fig, ax = plt.subplots(figsize=(8,4.5))
    stats.avg_price_lakh.sort_values().plot.bar(ax=ax)
    ax.set(xlabel='Locality', ylabel='Average price (INR lakh)', title='Average price by locality')
    ax.tick_params(axis='x', rotation=20)
    yield 'locality', fig
    fig, ax = plt.subplots(figsize=(7,5))
    im = ax.imshow(corr, cmap='coolwarm', vmin=-1, vmax=1)
    labels = ['Price','Area','Bedrooms','Age']
    ax.set_xticks(range(4), labels); ax.set_yticks(range(4), labels)
    ax.set_title('Pearson correlation'); fig.colorbar(im, ax=ax)
    for i in range(4):
        for j in range(4):
            v = corr.iloc[i,j]
            ax.text(j,i,f'{v:.2f}' if np.isfinite(v) else 'N/A',ha='center',va='center')
    yield 'correlation', fig

def visualize(df, stats, corr, out):
    for name, fig in charts(df, stats, corr):
        fig.tight_layout(); fig.savefig(out / f'{name}.png', dpi=150); plt.close(fig)
