import numpy as np
import matplotlib.pyplot as plt

N = 10
p = np.random.randint(-10, 10, N + 1)
q = np.random.randint(-10, 10, N + 1)

prod_conv = np.convolve(p, q)

P = np.fft.fft(p, n = 2 * N + 1)
Q = np.fft.fft(q, n = 2 * N + 1)

prod_fft = np.fft.ifft(P * Q)
prod_fft = np.round(prod_fft.real).astype(int)

print("p =", p)
print("q = ", q)
print("Produs direct: ", prod_conv)
print("Produs cu FFT: ", prod_fft)
