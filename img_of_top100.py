import os
import numpy as np
import matplotlib.pyplot as plt

iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq)

fs = 12_000_000

# DC成分を除去
signal = envelope - np.mean(envelope)

# FFT
N = len(signal)
fft_result = np.fft.rfft(signal)

# 周波数軸
freq = np.fft.rfftfreq(N, d=1/fs)

# 振幅スペクトル
amplitude = np.abs(fft_result) / N

# dB表示
amplitude_db = 20 * np.log10(amplitude + 1e-12)

idx = np.argsort(amplitude_db)[::-1][:100]
# 上位100個を取得
top100_idx = idx

# 周波数と振幅を取得
top100_freq = freq[top100_idx]
top100_amp = amplitude[top100_idx]


# 画像化する信号
data = signal

# 候補となる画像幅を計算
widths = np.round(
    fs / freq[top100_idx]
).astype(int)

# 重複する幅を除去
widths = np.unique(widths)

os.makedirs("reconstructed_images", exist_ok=True)

for width in widths:

    height = len(data) // width

    img = data[:height * width].reshape(height, width)

    plt.imsave(
        f"reconstructed_images/width_{width}.png",
        img,
        cmap='gray'
    )

print(f"{len(widths)} images saved.")