import matplotlib.pyplot as plt
import numpy as np

alpha = 1.0
beta = 0.7
delta = 0.1
force = 1.0

Z = np.linspace(0.01, 10.0, 3000)

S = alpha + .75 * beta * Z**2 - 0.5 * delta**2
inSqrt = (force / Z) ** 2 - delta**2 * (alpha + 0.75 * beta * Z**2 - 0.25 * delta**2)

w_left = np.sqrt(S - np.sqrt(inSqrt))
w_right = np.sqrt(S + np.sqrt(inSqrt))

plt.plot(w_left, Z, label='Left branch')
plt.plot(w_right, Z, label='Right branch')

plt.xlim(0, 10.5)
plt.ylim(0, 15)
plt.xlabel('Frequency (w)')
plt.ylabel('Amplitude (z)')
plt.legend()
plt.show()