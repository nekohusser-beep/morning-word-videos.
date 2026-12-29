import glob, os, numpy as np, soundfile as sf
from scipy import signal
os.makedirs('takes_trim', exist_ok=True); os.makedirs('w16t', exist_ok=True)
for f in sorted(glob.glob('takes/*.flac')):
    a, sr = sf.read(f, dtype='float32')
    if a.ndim > 1: a = a.mean(axis=1)
    if sr != 24000: a = signal.resample_poly(a, 24000, sr); sr = 24000
    e = np.abs(signal.lfilter(*signal.butter(2, 30 / (sr / 2), 'low'), np.abs(a)))
    th = 0.06 * e.max(); idx = np.where(e > th)[0]
    i0 = max(0, idx[0] - int(0.05 * sr)); i1 = min(len(a), idx[-1] + int(0.16 * sr))
    a = a[i0:i1].copy()
    n = int(0.008 * sr); a[:n] *= np.linspace(0, 1, n); m = int(0.05 * sr); a[-m:] *= np.linspace(1, 0, m)
    act = a[np.abs(a) > 0.02 * np.abs(a).max()]; rms = np.sqrt((act ** 2).mean()); a = a * (0.10 / rms)
    a = np.clip(a, -0.98, 0.98)
    b = os.path.basename(f)[:-5]
    sf.write(f'takes_trim/{b}.wav', a, sr)
    sf.write(f'w16t/{b}.wav', signal.resample_poly(a, 2, 3), 16000)
    print(b, round(len(a) / sr, 2))
