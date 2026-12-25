import numpy as np

# Dataset XOR
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

y = np.array([
    [0],
    [1],
    [1],
    [0]
])

# Fungsi aktivasi
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def tanh_derivative(x):
    return 1 - np.tanh(x) ** 2


# Inisialisasi parameter
np.random.seed(42)

input_size = 2
hidden_size = 4
output_size = 1

W1 = np.random.randn(input_size, hidden_size) * 0.5
b1 = np.zeros((1, hidden_size))

W2 = np.random.randn(hidden_size, output_size) * 0.5
b2 = np.zeros((1, output_size))


# Training
learning_rate = 0.5
epochs = 10000

for epoch in range(epochs):

    # Forward propagation
    z1 = X @ W1 + b1
    a1 = np.tanh(z1)

    z2 = a1 @ W2 + b2
    a2 = sigmoid(z2)

    # Menghitung loss (Binary Cross Entropy)
    epsilon = 1e-8
    loss = -np.mean(
        y * np.log(a2 + epsilon) +
        (1 - y) * np.log(1 - a2 + epsilon)
    )

    # Backpropagation
    dz2 = (a2 - y) / len(X)

    dW2 = a1.T @ dz2
    db2 = np.sum(dz2, axis=0, keepdims=True)

    dz1 = (dz2 @ W2.T) * tanh_derivative(z1)

    dW1 = X.T @ dz1
    db1 = np.sum(dz1, axis=0, keepdims=True)

    # Update weight dan bias
    W2 -= learning_rate * dW2
    b2 -= learning_rate * db2

    W1 -= learning_rate * dW1
    b1 -= learning_rate * db1

    if epoch % 1000 == 0:
        print(f"Epoch {epoch}, Loss: {loss:.6f}")


# Pengujian model
print("\n=== HASIL PREDIKSI XOR ===")

z1 = X @ W1 + b1
a1 = np.tanh(z1)

z2 = a1 @ W2 + b2
predictions = sigmoid(z2)

for i in range(len(X)):
    result = int(predictions[i, 0] >= 0.5)

    print(
        f"Input: {X[i]} | "
        f"Prediksi: {predictions[i, 0]:.4f} | "
        f"Output: {result} | "
        f"Target: {y[i, 0]}"
    )