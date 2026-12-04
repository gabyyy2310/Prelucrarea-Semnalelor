import numpy as np
import matplotlib.pyplot as plt

def Dreptunghiulara(Nw):
    return np.ones(Nw)

def Hanning(Nw):
    n = np.arange(Nw)
    return 0.5 * (1 - np.cos(2 * np.pi * n / Nw))

f = 100
fs = 1000
Nw = 200

x = lambda t: np.sin(2 * np.pi * f * t)
vals = np.linspace(0, Nw / fs, Nw, endpoint = False)

x1 = x(vals) * Dreptunghiulara(Nw)
x2 = x(vals) * Hanning(Nw)

fig, axs = plt.subplots(2, figsize = (8, 8))
axs[0].plot(vals, x1, color = 'red')
axs[0].set_title('Fereastra dreptunghiulara')
axs[1].plot(vals, x2, color = 'purple')
axs[1].set_title('Fereastra Hanning')
plt.savefig("Ex5_ferestre.pdf")
plt.show()

