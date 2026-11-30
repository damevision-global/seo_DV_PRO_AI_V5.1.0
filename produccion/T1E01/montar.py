#!/usr/bin/env python3
"""Monta el episodio completo a partir de los clips y las voces.

Estructura esperada (junto a este script):
  clips/E01_P001.mp4 ...      clips de Dreamina (16:9). Si falta uno -> pantalla negra.
  voz/E01_P003_1.mp3 ...      líneas de voz (ver salida/voz/guion_voz.csv). Opcionales.
  musica.mp3                  música de fondo opcional (se pone al 12 % y en bucle).

Salida en render/:
  T1E01_youtube_16x9.mp4      máster para YouTube (+ subir salida/subtitulos_es.srt)
  T1E01_vertical_9x16.mp4     versión vertical con subtítulos quemados
  shorts/*.mp4                Shorts cortados del vertical

Uso:  python3 build.py && python3 montar.py [--preview]
"""
import json
import os
import shutil
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
PREVIEW = "--preview" in sys.argv
W, H, FPS = (640, 360, 24) if PREVIEW else (1920, 1080, 30)
VW, VH = (360, 640) if PREVIEW else (1080, 1920)
ENC = ["-c:v", "libx264", "-preset", "ultrafast" if PREVIEW else "medium",
       "-crf", "28" if PREVIEW else "18", "-pix_fmt", "yuv420p"]


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def p(*parts):
    return os.path.join(BASE, *parts)


def main():
    tl = json.load(open(p("salida", "timeline.json"), encoding="utf-8"))
    tmp, out = p("render", "_tmp"), p("render")
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(p("render", "shorts"), exist_ok=True)
    os.makedirs(tmp)

    # 1) normalizar cada plano a resolución/fps/duración exactos
    listf = os.path.join(tmp, "list.txt")
    missing = 0
    with open(listf, "w") as lf:
        for s in tl["shots"]:
            seg = os.path.join(tmp, f"{s['id']}.mp4")
            src = p("clips", f"{s['id']}.mp4")
            vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
                  f"tpad=stop_mode=clone:stop_duration={s['dur']}")
            if os.path.exists(src):
                run(["ffmpeg", "-y", "-i", src, "-vf", vf, "-t", str(s["dur"]), "-an", *ENC, seg])
            else:
                missing += 1
                run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}",
                     "-t", str(s["dur"]), *ENC, seg])
            lf.write(f"file '{seg}'\n")
    video = os.path.join(tmp, "video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listf, "-c", "copy", video])
    total = tl["shots"][-1]["start"] + tl["shots"][-1]["dur"]

    # 2) pista de audio: voces en su tiempo + música
    inputs, filters, labels = [], [], []
    for ln in tl["lines"]:
        f = p("voz", f"{ln['id']}.mp3")
        if os.path.exists(f):
            i = len(inputs) // 2
            inputs += ["-i", f]
            d = int(ln["inicio"] * 1000)
            filters.append(f"[{i}:a]aresample=48000,adelay={d}|{d}[a{i}]")
            labels.append(f"[a{i}]")
    if os.path.exists(p("musica.mp3")):
        i = len(inputs) // 2
        inputs += ["-stream_loop", "-1", "-i", p("musica.mp3")]
        filters.append(f"[{i}:a]aresample=48000,volume=0.12,atrim=0:{total}[a{i}]")
        labels.append(f"[a{i}]")
    audio = os.path.join(tmp, "audio.m4a")
    if labels:
        filters.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,"
                       f"apad=whole_dur={total}[mix]")
        run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[mix]",
             "-t", str(total), "-c:a", "aac", "-b:a", "192k", audio])
    else:
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
             "-t", str(total), "-c:a", "aac", audio])

    # 3) máster 16:9
    master = os.path.join(out, "T1E01_youtube_16x9.mp4")
    run(["ffmpeg", "-y", "-i", video, "-i", audio, "-c:v", "copy", "-c:a", "copy",
         "-movflags", "+faststart", master])

    # 4) vertical 9:16 (recorte central + subtítulos quemados)
    srt = p("salida", "subtitulos_es.srt").replace(":", r"\:")
    fs = 9 if PREVIEW else 14
    vf = (f"crop=ih*9/16:ih,scale={VW}:{VH},"
          f"subtitles='{srt}':force_style='FontSize={fs},Alignment=2,MarginV=60,Outline=2,Bold=1'")
    vertical = os.path.join(out, "T1E01_vertical_9x16.mp4")
    run(["ffmpeg", "-y", "-i", master, "-vf", vf, *ENC, "-c:a", "copy",
         "-movflags", "+faststart", vertical])

    # 5) Shorts
    for sh in tl["shorts"]:
        run(["ffmpeg", "-y", "-ss", str(sh["start"]), "-i", vertical, "-t", str(sh["end"] - sh["start"]),
             *ENC, "-c:a", "aac", p("render", "shorts", f"{sh['name']}.mp4")])

    shutil.rmtree(tmp)
    print(f"OK · {master}\n   · {vertical}\n   · {len(tl['shorts'])} shorts en render/shorts/"
          f"\nClips que faltan (negro): {missing}/{len(tl['shots'])}")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(e.stderr.decode(errors="ignore")[-1500:])
