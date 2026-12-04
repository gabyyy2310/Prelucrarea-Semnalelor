import numpy as np
import matplotlib.pyplot as plt

N = 100
x = np.random.rand(N)

x2 = np.convolve(x, x)
x4 = np.convolve(x2, x2)
x8 = np.convolve(x4, x4)

fig, axs = plt.subplots(2, 2, figsize = (10, 8))
axs = axs.flatten()
axs[0].plot(x, color = 'red')
axs[0].set_title('Semnalul initial')
axs[1].plot(x2, color = 'blue')
axs[1].set_title('Prima convolutie')
axs[2].plot(x4, color = 'purple')
axs[2].set_title('A doua convolutie')
axs[3].plot(x8, color = 'orange')
axs[3].set_title('A treia convolutie')
plt.savefig("Ex2.pdf")
plt.show()