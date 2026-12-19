import sys, torch, numpy as np
from scipy.io import wavfile
from transformers import Wav2Vec2Processor, Wav2Vec2ForCTC
M='facebook/wav2vec2-xlsr-53-espeak-cv-ft'
p=Wav2Vec2Processor.from_pretrained(M); m=Wav2Vec2ForCTC.from_pretrained(M).eval()
for f in sys.argv[1:]:
  sr,a=wavfile.read(f); a=a.astype(np.float32)/32768
  x=p(a,sampling_rate=16000,return_tensors='pt').input_values
  with torch.no_grad(): lg=m(x).logits
  ids=lg.argmax(-1)[0].tolist()
  # timestamps per token (20ms frames)
  out=[];prev=None
  for i,t in enumerate(ids):
    if t!=prev and t!=p.tokenizer.pad_token_id: out.append((round(i*0.02,2),p.tokenizer.convert_ids_to_tokens(t)))
    prev=t
  print(f, ' '.join(tok for _,tok in out),flush=True)
  print('  T:', ' '.join(f'{s}:{tok}' for s,tok in out),flush=True)
