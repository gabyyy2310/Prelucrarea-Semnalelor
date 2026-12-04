import numpy as np
import matplotlib.pyplot as plt

B = 1
x = lambda t: np.sinc(B * t) ** 2
vals = np.linspace(-3, 3, 1000)

fig, axs = plt.subplots(1, figsize = (8, 8))
axs.plot(vals, x(vals))
plt.savefig("Ex1_grafic_x.pdf")
plt.show()

freqs = [1, 1.5, 2, 4]
fig, axs = plt.subplots(2, 2, figsize = (10, 8))
axs = axs.flatten()
for i in range(len(freqs)):
    fs = freqs[i]
    Ts = 1 / fs
    n = int(3 * fs)
    t = np.linspace(-n * Ts, n * Ts, 2 * n + 1)
    x_reconstruit = np.zeros(len(vals))
    for k in range(len(t)):
        x_reconstruit += x(t[k]) * np.sinc((vals - t[k]) / Ts)
    
    axs[i].plot(vals, x(vals), label = 'Original')
    axs[i].stem(t, x(t), linefmt = 'orange', markerfmt = 'o', basefmt = ' ', label = 'Esantionat')
    axs[i].plot(vals, x_reconstruit, '--', color = 'green', label = 'Reconstruit')
    axs[i].set_title(f"fs = {fs} Hz")
plt.show()
