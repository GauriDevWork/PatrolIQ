from sklearn.decomposition import PCA
import umap

def run_pca(X, n_components=2):
    pca = PCA(n_components=n_components)
    pcs = pca.fit_transform(X)
    return pca, pcs

def run_umap(X, n_components=2, random_state=42):
    reducer = umap.UMAP(n_components=n_components, random_state=random_state)
    embedding = reducer.fit_transform(X)
    return reducer, embedding
