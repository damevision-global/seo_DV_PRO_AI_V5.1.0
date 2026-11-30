#!/usr/bin/env python3
"""Genera shotlist, prompts, guion de voz, subtítulos y timeline del T1E01."""
import csv
import json
import os

from planos import CHARS, LOC, SCENES, SHORTS, STYLE, VOICES

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "salida")
EP = "E01"

PLANO_EN = {
    "Plano general": "wide shot", "Plano medio": "medium shot", "Primer plano": "close-up",
    "Plano detalle": "extreme close-up detail shot", "Plano americano": "medium-long shot",
    "Plano cenital": "top-down shot",
}
CAM_EN = {
    "Fija": "static camera", "Acercamiento lento": "slow push-in", "Cámara en mano": "handheld camera",
    "Paneo": "pan", "Paneo lento": "slow pan", "Travelling": "tracking shot", "Cenital": "top-down static camera",
    "Grúa descendente": "crane down", "Grúa ascendente": "crane up", "Cambio de foco": "rack focus",
    "Alejamiento lento": "slow pull-back", "Travelling a través de la ventana": "camera glides through the window",
}


def tc(s, srt=False):
    ms = int(round((s - int(s)) * 1000))
    s = int(s)
    h, m, sec = s // 3600, (s % 3600) // 60, s % 60
    return f"{h:02}:{m:02}:{sec:02},{ms:03}" if srt else f"{h:02}:{m:02}:{sec:02}"


def build():
    os.makedirs(os.path.join(OUT, "voz"), exist_ok=True)
    rows, timeline, lines = [], [], []
    t, n = 0.0, 0
    scene_ranges = {}
    for sid, title, loc, shots in SCENES:
        s_start = t
        for dur, plano, cam, chars, action, dialogue, fmt in shots:
            n += 1
            pid = f"{EP}_P{n:03}"
            if fmt == "G":
                prompt = "(sin IA: gráfico de montaje)"
            else:
                parts = [STYLE, LOC[loc]]
                parts += [CHARS[c] for c in chars.split()]
                parts += [action, f"{PLANO_EN.get(plano, plano)}, {CAM_EN.get(cam, cam)}"]
                prompt = ". ".join(p for p in parts if p) + "."
            spoken = " / ".join(f"{who}: {txt}" for who, txt in dialogue)
            rows.append({
                "id": pid, "escena": f"{sid} {title}", "inicio": tc(t), "fin": tc(t + dur),
                "dur_s": dur, "plano": plano, "camara": cam, "formato": fmt,
                "personajes": chars, "accion": action, "dialogo": spoken, "prompt": prompt,
            })
            timeline.append({"id": pid, "start": t, "dur": dur, "fmt": fmt, "scene": sid})
            # reparto del diálogo dentro del plano (deja 0,5 s al inicio)
            if dialogue:
                total = sum(len(x[1]) for x in dialogue)
                cur = t + 0.5
                usable = dur - 1.0
                for k, (who, txt) in enumerate(dialogue, 1):
                    d = usable * len(txt) / total
                    lines.append({"id": f"{pid}_{k}", "plano": pid, "hablante": who,
                                  "inicio": cur, "fin": cur + d, "texto": txt})
                    cur += d
            t += dur
        scene_ranges[sid] = (s_start, t)

    with open(os.path.join(OUT, "shotlist.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    with open(os.path.join(OUT, "prompts_dreamina.md"), "w", encoding="utf-8") as f:
        f.write("# Prompts Dreamina Seedance · T1E01\n\n")
        f.write("Genera cada clip en 16:9 con la imagen de referencia de los personajes. "
                "Guarda el archivo como `clips/<ID>.mp4`.\n\n")
        cur = None
        for r in rows:
            if r["escena"] != cur:
                cur = r["escena"]
                f.write(f"\n## {cur}\n\n")
            f.write(f"**{r['id']}** · {r['inicio']} · {r['dur_s']} s · {r['plano']} · [{r['formato']}]\n")
            if r["dialogo"]:
                f.write(f"> {r['dialogo']}\n")
            f.write(f"```\n{r['prompt']}\n```\n\n")

    with open(os.path.join(OUT, "voz", "guion_voz.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["archivo", "hablante", "direccion_voz", "inicio", "texto"])
        for ln in lines:
            w.writerow([f"voz/{ln['id']}.mp3", ln["hablante"], VOICES[ln["hablante"]],
                        tc(ln["inicio"]), ln["texto"]])

    by_speaker = {}
    for ln in lines:
        by_speaker.setdefault(ln["hablante"], []).append(ln)
    for who, lns in by_speaker.items():
        name = "Vera_narracion" if who == "VO-V" else who
        with open(os.path.join(OUT, "voz", f"{name}.txt"), "w", encoding="utf-8") as f:
            f.write(f"# {who} — {VOICES[who]}\n# Exporta cada línea como voz/<ID>.mp3\n\n")
            for ln in lns:
                f.write(f"[{ln['id']}] {ln['texto']}\n")

    with open(os.path.join(OUT, "subtitulos_es.srt"), "w", encoding="utf-8") as f:
        for i, ln in enumerate(lines, 1):
            f.write(f"{i}\n{tc(ln['inicio'], True)} --> {tc(ln['fin'], True)}\n{ln['texto']}\n\n")

    shorts = [{"name": nme, "start": scene_ranges[a][0], "end": scene_ranges[b][1]}
              for nme, a, b in SHORTS]
    with open(os.path.join(OUT, "timeline.json"), "w", encoding="utf-8") as f:
        json.dump({"shots": timeline, "lines": lines, "shorts": shorts}, f, ensure_ascii=False, indent=1)

    ai = sum(1 for r in rows if r["formato"] != "G")
    print(f"Planos: {len(rows)} ({ai} con IA) · Duración: {tc(t)} · Líneas de voz: {len(lines)}")


if __name__ == "__main__":
    build()
