# Voiceover (current, from 2026-12-18)

ElevenLabs cloned voices (Haitham's newer clones, he calls them "Haytham Al-Belushi Arabic/English"):
- Arabic: voice_id gcMpCizR7bjuduqCcVc5 (Omani accent)
- English: voice_id ANuJaVVGddDIiTxfL1Eh
Do not use the older clones AK6YcEo7rq9HaZOciPCy (Arabic) or wi84AjS8pM1eoESXcISC (English).
Model eleven_v4, generations_count 1, one call per narration chunk; word timings from creative_get_flow_run_status.
Arabic clone reads about 1.9 words per second (about 1.65 measured on 2026-12-18; budget about 95-100 words for a Short).

Arabic pronunciation and wording rules (Haitham, 2026-12-18):
- Narration text sent to ElevenLabs: FULL tashkeel on every word, including sukun on hamza (e.g. مَأْجُور) and shadda, so the clone reads exactly what is written.
- Everything written for viewers (on-screen text, subtitles, titles, descriptions, tags): NO diacritics at all (no shadda, no harakat, no tanween marks).
- Avoid MSA words that mean something else in Gulf/Omani speech. Example: مأجور (hired) sounds like "may God reward you" in Gulf dialect; use مستأجَر / للإيجار / مرتزقة إلكترونيون instead.

## Channel name: "Byte Decoded" (Haitham, 20 Dec 2026, mandatory, TESTED)
Haitham heard "bait", "bit" and "by decode". Tested with both clones and the phoneme recogniser on 20 Dec 2026:
- Arabic text بَايْتْ دِيكُودِدْ -> "beɪt diːkoːdəd" (sounds like Arabic "bait") WRONG
- English text "Bite Decoded" -> "baɪd dɪkoːdɪ" (t becomes d, -ed swallowed) WRONG
- "Bite Dee-coded" inside Arabic -> "bʌɾɪ..." WRONG
- Latin "Byte Decoded" inside the ARABIC narration (Omani clone) -> "baɪt dɪkoːdɪd" CORRECT
- "Byte Decoded" in the ENGLISH narration -> "baɪt diːkoːdəd" CORRECT
RULE: always write the name in Latin letters exactly as "Byte Decoded" in the text sent to ElevenLabs,
in Arabic and English narration alike. Never write it in Arabic letters and never as "Bite".
Check: the phoneme recogniser must show "b aɪ t" then "d iː/ɪ k oː d ə/ɪ d" (final d present).
If not, regenerate only that sentence and check again. Report "Byte Decoded: checked, says BYTE DECODED"
in the approval message.
Other English terms inside Arabic narration: keep them in Latin letters too (e.g. "ransomware", "AI"),
then check them with the phoneme recogniser; only switch to Arabic letters if the Latin version comes out wrong.

## Sign-off (mandatory, 20 Dec 2026)
Every video ends with a spoken sign-off: the channel name (said BYTE Decoded) + like, share, subscribe, in the video's language. Wording, timing and on-screen buttons: see kit/CONTENT_RULES.md. Check it in the pronunciation check.

## Pronunciation check before every approval (Haitham, 2026-12-19, mandatory)
Haitham wants every Arabic word checked before he sees the video. Do this every time, for every narration paragraph:
1. Word check: faster-whisper large-v3 (language ar, word_timestamps) on each paragraph WAV. Every word must match the script.
   This only proves the WORD is right, not its vowels: on 2026-12-19 it reported كشفتها correctly while the clone said it wrongly.
2. Vowel check (catches wrong harakat): phoneme recogniser facebook/wav2vec2-xlsr-53-espeak-cv-ft
   (pip install transformers torch; script kit/phon.py). Write the expected romanisation of each word and compare it
   with the phonemes, vowel by vowel. Example caught on 2026-12-19: كَشَفَتْهَا expected "kashafat-ha", the clone said
   "kashaf-ta-ha" (the -at- vowel was dropped).
3. Fix only the paragraphs with errors: rephrase so the hard word is avoided (do not just resend the same text),
   generate one take, and run steps 1-2 again on the new take. Keep the clean take.
4. In the approval message, list every word that was checked and any that are still uncertain, with timestamps.
Words the clone gets wrong (avoid or rephrase):
- Past-tense verb + attached object pronoun with sukun before the pronoun, e.g. كَشَفَتْهَا: use كَشَفَتْ ... هٰذِهِ الْحِيلَةَ instead.
Words to watch (flagged as uncertain once, 2026-12-19): مُزَيَّفَةٌ, يَقْرَأُ, رَسَائِلَكَ.

# Old Piper notes (no longer used)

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

# Pronunciation check (Haitham, 2026-12-19: pronunciation must be perfect in Arabic and English)
After every ElevenLabs chunk, verify it before building on it:
- pip install --break-system-packages faster-whisper (use the 'medium' model, int8, cpu_threads=2; decode audio with ffmpeg to 16 kHz float and pass the array, since faster-whisper's own decoder fails here).
- Transcribe each chunk (language 'ar' or 'en') and compare word by word with the script (strip tashkeel first).
- Recognizer slips are common (ص/س, ظ/ذ, اصطناعي -> استناعي, numbers as digits). Re-check any doubtful word by transcribing a 4-6 s slice around it (word timings give the position). A word wrong in both the full pass and the slice is treated as mispronounced.
- Fix by re-generating only that sentence (cheap: one sentence is ~50-80 credits), usually with simpler wording, and splice it in at the sentence boundary.
- Words the Arabic clone got wrong on 2026-12-19: اِسْتَدْعِ (said "istaj'i"; use شَغِّلْ) and وَالْحَذْفِ after a list (dh swallowed; use وَحَذْفِ الْمَلَفَّاتِ). Doubtful: حَقْنُ الْأَوَامِرِ (m heard as n).
- Run the check while nothing else heavy runs: medium-model ASR plus 4 render chunks ran out of memory.
- Do not narrate the check in the video; tell Haitham the result in the approval message.

## Arabic subtitles: base direction (fixed 1 Jan 2027)
The Ar style in kit/ar.ass must use Encoding -1 (last field), not 178. With 178, libass lays out
Arabic words left to right, so each subtitle line showed its words in reverse order (tested with a
coloured-word pixel check on 1 Jan 2027). Encoding -1 makes libass detect RTL and order words correctly.
