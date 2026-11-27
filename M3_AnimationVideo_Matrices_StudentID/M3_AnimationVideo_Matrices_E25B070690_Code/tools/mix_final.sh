#!/bin/bash
# Combine the silent animation + YOUR narration + the background music into the final submission video.
#
#   tools/mix_final.sh path/to/narration.wav [STUDENT_ID] [music_volume]
#
#  - narration: any audio file ffmpeg can read (wav, m4a, mp3). It should start at 0:00 of the video
#    (trim the silence before your first word, or add silence, in any audio editor).
#  - music_volume: default 0.22. The music is also "ducked" (turned down further) automatically
#    while you are speaking, so your voice is always clear.
# Output: M3_AnimationVideo_Matrices_<ID>_Video.mp4 (repository root)
# Run it from anywhere, e.g.  M3_AnimationVideo_Matrices_E25B070690_Code/tools/mix_final.sh narration.wav E25B070690
set -e
cd "$(dirname "$0")/../.."  # repository root
NARR="$1"; ID="${2:-StudentID}"; VOL="${3:-0.22}"
[ -f "$NARR" ] || { echo "usage: tools/mix_final.sh narration.wav [STUDENT_ID] [music_volume]"; exit 1; }
OUT="M3_AnimationVideo_Matrices_${ID}_Video.mp4"
MUSIC=assets/music/background_music.wav; [ -f "$MUSIC" ] || MUSIC=assets/music/background_music.m4a
ffmpeg -y -loglevel error \
  -i renders/M3_Matrix_Operations_silent.mp4 -i "$NARR" -i "$MUSIC" \
  -filter_complex "[1:a]aformat=sample_rates=44100:channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11,asplit=2[voice][key];\
[2:a]volume=${VOL}[music];\
[music][key]sidechaincompress=threshold=0.02:ratio=6:attack=30:release=600[ducked];\
[voice][ducked]amix=inputs=2:duration=longest:normalize=0[mix]" \
  -map 0:v -map "[mix]" -c:v copy -c:a aac -b:a 192k -t "$(ffprobe -v error -show_entries format=duration -of csv=p=0 renders/M3_Matrix_Operations_silent.mp4)" \
  -movflags +faststart "$OUT"
echo "Final video: $OUT"
ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,width,height -of compact "$OUT"
