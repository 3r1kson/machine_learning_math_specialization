import numpy as np

σ = np.tanh
w1 = 1.3
b1 = -0.1
def a1(a0) :
    return σ(w1 * a0 + b1)

sigma = np.tanh
W = np.array([[-2, 4, -1],[6, 0, -3]])
b = np.array([0.1, -2.5])

x = np.array([0.3, 0.4, 0.1])

z = W @ x + b
a = sigma(z)

print(a)
