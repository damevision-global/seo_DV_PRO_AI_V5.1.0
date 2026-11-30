# T1E01 · La Cámara de los Sueños — kit de producción

1. `python3 build.py` → genera `salida/` (shotlist, prompts, voz, subtítulos, timeline).
2. **Clips:** genera en Dreamina cada prompt de `salida/prompts_dreamina.md` y guárdalo como `clips/E01_P###.mp4`.
3. **Voz:** cada línea de `salida/voz/guion_voz.csv` → `voz/E01_P###_N.mp3` (ElevenLabs / CapCut TTS).
4. **Música (opcional):** `musica.mp3`.
5. `python3 montar.py` → `render/` con el máster 16:9 de YouTube, el vertical 9:16 y 7 Shorts.

Los clips o voces que falten salen en negro o en silencio: puedes montar por partes e ir sustituyendo.
