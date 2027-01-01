import numpy as np
import matplotlib.pyplot as plt

iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq)
signal = envelope - np.mean(envelope)

W = 8000*5


# 画像の高さを算出
H = len(signal) // W

image = signal[:W*H].reshape(H, W)

plt.figure(figsize=(12, 8))
plt.imshow(image, cmap='gray', aspect='auto')
plt.colorbar()
plt.show()