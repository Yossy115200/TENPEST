# CAN YOU SEE THIS?

English instructions follow the Japanese instructions below.  
日本語の案内に続いて、英語の案内があります。

## 日本語

画面に表示されたURLを、IQデータから復元してください。
そのURLを開いてください。

### 与えられる情報

- 受信サンプルレート：12,000,000 samples/s
- ファイル：`capture.iq`
- 形式：ヘッダーなし、little-endianのfloat32を I, Q, I, Q, … の順に格納
- 複素サンプル数：3,650,000（収録時間：約0.304秒）
- 詳細とSHA-256：`capture.json`
- AM復調で画像を得られます。

Pythonでの読み込み例：

```python
import numpy as np
iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq)
```

画面内のURLが改行されている場合は、上から順に、空白や改行を挟まずにつないでください。
大文字と小文字、`_`、`-`、`/`を区別してください。

## English

Recover the URL displayed on the screen from the IQ data.
Open the recovered URL.

### Provided information

- Receiver sample rate: 12,000,000 samples/s
- File: `capture.iq`
- Format: headerless, little-endian float32 values interleaved as I, Q, I, Q, …
- Number of complex samples: 3,650,000 (approximately 0.304 seconds)
- Metadata and SHA-256 checksum: `capture.json`
- The image can be recovered using AM demodulation.

Example loading code in Python:

```python
import numpy as np
iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq)
```

If the URL spans multiple lines on the screen, join the lines from top to bottom without spaces or line breaks.
Preserve letter case and distinguish `_`, `-`, and `/`.
