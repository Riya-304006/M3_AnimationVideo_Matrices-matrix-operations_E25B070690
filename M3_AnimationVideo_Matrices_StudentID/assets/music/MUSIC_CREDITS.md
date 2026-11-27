# Background music credit

**Track:** "Canteen Calm" (original), about 6:18, instrumental, no vocals.
**Made with:** `tools/make_music.py`, synthesised from sine-wave tones in Python/numpy (soft pad chords, an
electric-piano style arpeggio, bass and a sparse bell melody; C major, 84 BPM, I–vi–IV–V progression).
**Sources:** no samples, loops or third-party recordings were used, so the track is free of copyright claims (royalty-free).
**AI disclosure:** the generator script was written with AI assistance (Claude Code).

Files:
- `background_music.m4a`: committed to the repository (AAC 192 kbps)
- `background_music.wav`: lossless version, re-create with `python tools/make_music.py`

The track is kept **separate** from the video so its volume can be set independently under the narration.
`tools/mix_final.sh` sets it to 0.22 and also ducks it automatically while you speak.
