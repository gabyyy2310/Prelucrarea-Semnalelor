import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sc

data = np.genfromtxt("Train.csv", delimiter = ',', skip_header = 1)
x = data[:72, -1] #3 zile au 72 de ore => aceea e perioada pe care o dorim

#b)
ws = [5, 9, 13, 17]
fig, axs = plt.subplots(1, figsize = (8, 8))
axs.plot(x, label = 'Semnal initial')
for w in ws:
    y = np.convolve(x, np.ones(w), 'valid') / w
    axs.plot(np.arange(len(y)) + (w - 1) / 2, y, label = f'w = {w}')
axs.legend()
plt.savefig("Ex6_b.pdf")
plt.show()

#c)
fs = 1 / 3600
f_nyq = fs / 2
fc = 1 / (6 * 3600)
#am ales perioada de 6 ore pt a pastra variatiile semnificative / zi
Wn = fc / f_nyq
print("Frecventa de taiere:", fc)
print("Frecventa normalizata:", Wn)

#d)
N = 5
rp = 5
b1, a1 = sc.butter(N, Wn, btype = 'low')
b2, a2 = sc.cheby1(N, rp, Wn, btype = 'low')

#e)
x1 = sc.filtfilt(b1, a1, x)
x2 = sc.filtfilt(b2, a2, x)

fig, axs = plt.subplots(1, figsize = (8, 8))
axs.plot(x, color = 'purple', label = 'Semnal initial')
axs.plot(x1, color = 'orange', label = 'Butterworth')
axs.plot(x2, color = 'red', label = 'Chebyshev')
axs.set_title('Compararea filtrelor Butterworth si Chebyshev')
axs.legend()
plt.savefig("Ex6_e.pdf")
plt.show()

#Alegem filtrul Chebyshev deoarece ne intereseaza in principal eliminarea componentelor de frecventa inalta
#si obtinerea unei tendinte generale a traficului

#f)
Ns = [3, 5, 20]
rps = [0.1, 1, 3, 5]

fig, axs = plt.subplots(1, figsize = (8, 8))
axs.plot(x, label = 'Semnal initial')
for N in Ns:
    b1, a1 = sc.butter(N, Wn, btype = 'low')
    x1 = sc.filtfilt(b1, a1, x)
    axs.plot(x1, label = f'N = {N}')
axs.set_title('Butterworth')
axs.legend()
plt.tight_layout()
plt.savefig("Ex6_f_Butterworth.pdf")
plt.show()

fig, axs = plt.subplots(3, figsize = (10, 10))
for i in range(len(Ns)):
    N = Ns[i]
    axs[i].plot(x, label = 'Semnal initial')
    for rp in rps:
        b2, a2 = sc.cheby1(N, rp, Wn, btype = 'low')
        x2 = sc.filtfilt(b2, a2, x)
        axs[i].plot(x2, label = f'rp = {rp}')
    axs[i].set_title(f'Chebyshev - N = {N}')
    axs[i].legend()
plt.savefig("Ex6_f_Chebyshev.pdf")
plt.show()

#La Butterworth, modificarea ordinului N nu produce diferente prea mari in semnalul filtrat.
#La Cebisev: N mare d avalori negative, deci nu e foarte bine
#Pentru N mic, e mai ok sa avem rp mai mic








