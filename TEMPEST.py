import numpy as np
import matplotlib.pyplot as plt
iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq)

H, W =1460 ,2500
img_2d = iq.reshape(H, W)

fig,ax = plt.subplots(figsize=(10,6))
im = ax.imshow(img_2d, cmap="viridis", aspect="auto")

