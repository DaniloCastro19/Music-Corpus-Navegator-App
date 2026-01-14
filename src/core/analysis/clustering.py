from sklearn.manifold import TSNE
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
import numpy as np


def run_t_sne(
    embeddings: np.ndarray,
    n_components: int = 2,
    perplexity: float = 30.0,
    random_State: int = 42,
) -> np.ndarray:

    tsne = TSNE(
        n_components=n_components, perplexity=perplexity, random_state=random_State
    )

    x_tsne = tsne.fit_transform(embeddings)

    return x_tsne


def run_k_means(x: np.ndarray, n_clusters: int = 5, random_state: int = 42):

    kmeans = KMeans(n_clusters=n_clusters, random_state=random_state, n_init="auto")
    labels = kmeans.fit_predict(x)
    return labels
