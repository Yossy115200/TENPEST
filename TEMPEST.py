import numpy as np
import matplotlib.pyplot as plt
iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq).astype(np.float32)

# H, W =730 ,5000
# img_2d = envelope.reshape(H, W)

# fig,ax = plt.subplots(figsize=(10,6))
# im = ax.imshow(img_2d, cmap="viridis", aspect="auto")

# fig.colorbar(im, ax=ax, label="Amplitude")

# fig.savefig("tempest_envelope.png", dpi=150)

# plt.show()
# plt.close(fig)

seg = envelope[:min(len(envelope), 600000)]
seg = seg - seg.mean()
corr = np.correlate(seg,seg,mode="full")[len(seg) - 1 :]
# corr[0:200]=0
search_min, search_max = 2000, min(100000, len(corr) -1)
sub=corr[search_min:search_max]
top_lags = np.argsort(sub)[::-1][:100] + search_min

print("Top lags:", top_lags)

H = 200
for idx, W in enumerate(top_lags):
    n_rows = len(envelope) // W
    #h_use = min(H, n_rows)
    h_use = n_rows
    img_2d = envelope[:h_use * W].reshape(h_use, W)

    fig, ax = plt.subplots(figsize=(10, 6))
    im = ax.imshow(img_2d, cmap="viridis", aspect="auto")
    fig.colorbar(im, ax=ax, label="Amplitude")
    fig.savefig(f"tempest_envelope_{idx}.png", dpi=150)
    plt.close(fig)