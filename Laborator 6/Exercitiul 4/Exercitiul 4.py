import numpy as np
import matplotlib.pyplot as plt

n = 20
x = np.random.rand(n)
d = 2
y = np.roll(x, d)

X = np.fft.fft(x)
Y = np.fft.fft(y)
met1 = np.fft.ifft(np.conj(X) * Y)
met2 = np.fft.ifft(Y / X)

print("Deplasarea initiala:", d)
print("Prima metoda:", np.argmax(np.abs(met1)))
print("A doua metoda:", np.argmax(np.abs(met2)))
print("Prima metoda:", np.round(met1.real, 4))
print("A doua metoda:", np.round(met2.real, 4))

#In a doua metoda avem toate valorile nule, mai putin una de 1
#care e pe pozitia d
#In prima metoda valorile sunt in general nenule