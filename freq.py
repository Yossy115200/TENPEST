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

for i, idx in enumerate(top100_idx):
    f = freq[idx]
    amp = amplitude[idx]

    # 1周期あたりのサンプリング点数
    points_per_period = fs / f

    print(
        f"{i+1:3d}位: "
        f"周波数={f:12.3f} Hz, "
        f"周期={points_per_period:12.3f} samples, "
        f"振幅={amp:.6e}"
    )
# プロット
plt.figure(figsize=(14, 5))
plt.plot(freq / 1e6, amplitude_db)  

plt.grid()
plt.show()