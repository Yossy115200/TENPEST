import numpy as np
import matplotlib.pyplot as plt
iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq)

plt.plot(iq)
plt.show()