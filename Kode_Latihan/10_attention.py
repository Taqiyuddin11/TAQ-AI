"""Scaled dot-product attention minimal dengan NumPy."""
import numpy as np


def attention(q, k, v):
    scores = q @ k.T / np.sqrt(k.shape[-1])
    scores -= scores.max(axis=-1, keepdims=True)
    weights = np.exp(scores)
    weights /= weights.sum(axis=-1, keepdims=True)
    return weights @ v, weights


if __name__ == "__main__":
    q = np.array([[1., 0.]])
    k = np.array([[1., 0.], [0., 1.]])
    v = np.array([[10., 0.], [0., 10.]])
    result, weights = attention(q, k, v)
    print("Bobot:", np.round(weights, 3))
    print("Keluaran:", np.round(result, 3))
