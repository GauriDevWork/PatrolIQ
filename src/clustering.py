import numpy as np
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import silhouette_score, davies_bouldin_score

def run_kmeans(X, k=5, random_state=42):
    km = KMeans(n_clusters=k, random_state=random_state)
    labels = km.fit_predict(X)
    return km, labels

def run_dbscan(X, eps=0.01, min_samples=5):
    db = DBSCAN(eps=eps, min_samples=min_samples)
    labels = db.fit_predict(X)
    return db, labels

def evaluate_clustering(X, labels):
    metrics = {}
    try:
        metrics['silhouette'] = silhouette_score(X, labels)
    except:
        metrics['silhouette'] = None
    try:
        metrics['davies_bouldin'] = davies_bouldin_score(X, labels)
    except:
        metrics['davies_bouldin'] = None
    return metrics
