# Dunkle Chronik — Folter Nr. 01 « Das Rad »

- `Folter_Nr01_Das_Rad.mp4` : la vidéo finale (1080×1920, 30 i/s, voix + musique + bruitages).
- `code/` : ce qui la fabrique.
  - `lib.py` (personnages, décors), `video.py` (les 23 plans calés sur les mots), `audio.py` (musique + bruitages + voix).
  - `render.js` + `page.html` : rendu des images avec Chromium (Playwright).
  - `words.json` : l'heure de chaque mot de la voix (reconnaissance vocale Parakeet / sherpa-onnx).

## Refaire la vidéo
```
python3 video.py words.json frames.jsonl
mkdir frames && node render.js frames.jsonl frames
python3 audio.py <dossier work de video8_code> frames_cues.json voix48k.wav mix.wav
ffmpeg -framerate 30 -i frames/%05d.jpg -i mix.wav -af loudnorm=I=-14:TP=-1.5 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest out.mp4
```
