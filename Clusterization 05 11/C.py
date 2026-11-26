
import numpy as np
from sklearn.datasets import make_blobs
import matplotlib.pyplot as plt

def neighbors(v, eps, X):
    return np.sum((X - v) ** 2, axis=1) <= eps ** 2

def dbscan(X, eps = 0.5, min_samples = 5):
    n = X.shape[0]
    labels = np.zeros(n).astype(int)
    labels.fill(-1)
    point_labels = np.zeros(n).astype(int)
    nears = [neighbors(X[i], eps, X) for i in range(n)]
    for i in range(n):
        if nears[i].sum() >= min_samples:
            point_labels[i] = 1
    for i in range(n):
        near = nears[i]
        if near.sum() < min_samples and (point_labels[near] == 1).any():
            point_labels[i] = 2
        elif near.sum() < min_samples:
            point_labels[i] = 0

    k = 0
    for i in range(n):
        if  not(labels[i] == -1 and point_labels[i] == 1):
            continue
        labels[i] = k
        stack = [i]
        while len(stack) > 0:
            v = stack.pop()
            for u in np.where(nears[v])[0]:
                if labels[u] == -1:
                    labels[u] = k
                    if point_labels[i] == 1:
                        stack.append(u)
        k += 1
    return labels