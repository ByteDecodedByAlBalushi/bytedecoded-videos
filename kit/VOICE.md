# Voiceover setup (tested 2026-12-18)

pip install --break-system-packages piper-tts
B=https://huggingface.co/rhasspy/piper-voices/resolve/main
curl -L -o ar_JO-kareem-medium.onnx      $B/ar/ar_JO/kareem/medium/ar_JO-kareem-medium.onnx
curl -L -o ar_JO-kareem-medium.onnx.json $B/ar/ar_JO/kareem/medium/ar_JO-kareem-medium.onnx.json
curl -L -o en_US-ryan-medium.onnx        $B/en/en_US/ryan/medium/en_US-ryan-medium.onnx
curl -L -o en_US-ryan-medium.onnx.json   $B/en/en_US/ryan/medium/en_US-ryan-medium.onnx.json
python3 -m piper -m ar_JO-kareem-medium.onnx -f line01.wav < line01.txt

Rules
- Arabic narration: write it FULLY DIACRITIZED (tashkeel on every word, see voice-sample-ar.txt).
  Without tashkeel the Arabic voice mispronounces words.
- Write numbers as words in the narration; keep digits on screen.
- Brand and product names: spell them phonetically in the narration if needed
  (Byte Decoded = "بَايْت دِيكُودِد"), keep the real spelling on screen.
- One file per line; measure each with ffprobe and time the scenes to the voice.
- Mix: loudnorm the voice to -16 LUFS, music about 10 dB under it.
- The Arabic voice speaks slowly (about 2.5 words per second): budget the script length accordingly.
