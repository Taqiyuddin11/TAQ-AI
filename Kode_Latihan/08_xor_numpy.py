"""MLP NumPy untuk XOR. Jalankan: python Kode_Latihan/08_xor_numpy.py"""
import numpy as np

X = np.array([[0., 0.], [0., 1.], [1., 0.], [1., 1.]])
y = np.array([[0.], [1.], [1.], [0.]])


def sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -40, 40)))


def main():
    rng = np.random.default_rng(42)
    w1 = rng.normal(0, 0.5, (2, 4)); b1 = np.zeros((1, 4))
    w2 = rng.normal(0, 0.5, (4, 1)); b2 = np.zeros((1, 1))
    for epoch in range(10_001):
        z1 = X @ w1 + b1; h = np.tanh(z1)
        pred = sigmoid(h @ w2 + b2)
        eps = 1e-8
        loss = -np.mean(y * np.log(pred + eps) + (1-y) * np.log(1-pred + eps))
        d2 = (pred-y) / len(X)
        dw2 = h.T @ d2; db2 = d2.sum(axis=0, keepdims=True)
        d1 = (d2 @ w2.T) * (1-h*h)
        dw1 = X.T @ d1; db1 = d1.sum(axis=0, keepdims=True)
        w2 -= 0.5*dw2; b2 -= 0.5*db2; w1 -= 0.5*dw1; b1 -= 0.5*db1
        if epoch in (0, 1000, 5000, 10000):
            print(f"Epoch {epoch:5d} | loss {loss:.6f}")
    h = np.tanh(X @ w1 + b1); pred = sigmoid(h @ w2 + b2)
    print("Prediksi:", (pred.ravel() >= 0.5).astype(int).tolist())
    print("Target:   ", y.ravel().astype(int).tolist())


if __name__ == "__main__":
    main()
