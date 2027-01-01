import numpy as np
import matplotlib.pyplot as plt

iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq)

plt.figure(figsize=(10, 6))
plt.plot(np.arange(1000), envelope[:1000])

plt.grid()
plt.show()