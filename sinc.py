import numpy as np
import matplotlib.pyplot as plt

# x values
x = np.linspace(-50, 50, 10000)

y = np.sinc(x)

# the plot
plt.figure(1)
plt.plot(x,y)
plt.title("Sinc Experiment")
plt.xlabel("x")
plt.ylabel("Amplitude")
plt.grid()
plt.show()


#fft

# FFT OF SINC

# Calculate FFT
Y = np.fft.fft(y)

# Frequency axis
dx = x[1] - x[0]
f = np.fft.fftfreq(len(y), d=dx)

# Shift zero frequency to the center
Y_shifted = np.fft.fftshift(Y)
f_shifted = np.fft.fftshift(f)

# Plot magnitude
plt.figure(2)
plt.plot(f_shifted, np.abs(Y_shifted) / len(y))
plt.title("FFT of Sinc Function")
plt.xlabel("Frequency")
plt.ylabel("Magnitude")
plt.grid()
plt.show()