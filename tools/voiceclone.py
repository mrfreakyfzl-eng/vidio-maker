"""Local voice conversion with Chatterbox (Resemble AI, MIT): the words and timing of a source
line, in the voice of a reference recording. Output carries Resemble's inaudible Perth watermark.
usage: voiceclone.py <ref.wav> <in1> <out1> [<in2> <out2> ...]"""
import sys, warnings
warnings.filterwarnings('ignore')
import torch, torchaudio as ta
from chatterbox.vc import ChatterboxVC
torch.set_num_threads(max(1, torch.get_num_threads()))
ref, pairs = sys.argv[1], sys.argv[2:]
m = ChatterboxVC.from_pretrained('cuda' if torch.cuda.is_available() else 'cpu')
m.set_target_voice(ref)
for src, dst in zip(pairs[::2], pairs[1::2]):
    ta.save(dst, m.generate(audio=src), m.sr)
    print('ok', dst, flush=True)
