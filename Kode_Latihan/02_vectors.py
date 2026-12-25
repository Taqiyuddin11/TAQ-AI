"""Contoh vector dan cosine similarity tanpa dependency selain NumPy."""
import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    if a.shape != b.shape:
        raise ValueError("Vektor harus memiliki bentuk yang sama")
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    return 0.0 if denom == 0 else float(a @ b / denom)


if __name__ == "__main__":
    print(round(cosine_similarity(np.array([1., 2., 0.]), np.array([2., 1., 0.])), 3))
