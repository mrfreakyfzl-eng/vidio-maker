"""MDX-Net vocal separation (Kim Vocal 2, ONNX). usage: mdx.py model.onnx in.wav vocals.wav"""
import sys, numpy as np, torch, soundfile as sf, onnxruntime as ort
model, src, dst = sys.argv[1:4]
n_fft, hop, dim_f, dim_t = 7680, 1024, 3072, 256
n_bins = n_fft // 2 + 1
chunk = hop * (dim_t - 1)
trim = n_fft // 2
gen = chunk - 2 * trim
win = torch.hann_window(n_fft, periodic=True)
sess = ort.InferenceSession(model, providers=['CPUExecutionProvider'])
x, sr = sf.read(src, always_2d=True); assert sr == 44100, sr
x = x.T.astype(np.float32)
if x.shape[0] == 1: x = np.repeat(x, 2, 0)
n = x.shape[1]
pad = gen - n % gen
mix = np.concatenate([np.zeros((2, trim), np.float32), x, np.zeros((2, pad + trim), np.float32)], 1)
out = []
for i in range(0, n + pad, gen):
    w = torch.tensor(mix[:, i:i + chunk])
    s = torch.stft(w, n_fft, hop, window=win, center=True, return_complex=True)  # [2, bins, t]
    s = torch.view_as_real(s).permute(0, 3, 1, 2).reshape(1, 4, n_bins, dim_t)[:, :, :dim_f]
    y = torch.tensor(sess.run(None, {'input': s.numpy()})[0])
    y = torch.cat([y, torch.zeros(1, 4, n_bins - dim_f, dim_t)], 2).reshape(2, 2, n_bins, dim_t).permute(0, 2, 3, 1)
    y = torch.istft(torch.view_as_complex(y.contiguous()), n_fft, hop, window=win, center=True, length=chunk)
    out.append(y[:, trim:trim + gen].numpy())
v = np.concatenate(out, 1)[:, :n] * 1.009
sf.write(dst, v.T, sr)
print('ok', v.shape[1] / sr, 's')
