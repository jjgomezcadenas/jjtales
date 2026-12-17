#!/usr/bin/env python3
"""Tarjetas de vocabulario japonés con repaso espaciado (cajas de Leitner).

Uso:
    python3 tarjetas.py numeros            # sesión de repaso (20 tarjetas)
    python3 tarjetas.py numeros -n 10      # sesión de 10 tarjetas
    python3 tarjetas.py numeros --stats    # estadísticas del mazo
    python3 tarjetas.py --list             # mazos disponibles

Durante la sesión:
    escribe la respuesta en japonés (kana o kanji) y pulsa Intro
    Intro sin escribir nada = «no lo sé» (cuenta como fallo)
    :q = terminar la sesión (lo hecho hasta ahí queda guardado)

Mazos en mazos/<nombre>.tsv; resultados en datos/<nombre>_estado.json
(caja de cada tarjeta) y datos/<nombre>_log.tsv (cada intento).
"""

import argparse
import csv
import datetime as dt
import json
import random
import sys
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAZOS = BASE / "mazos"
DATOS = BASE / "datos"

# Días que deben pasar antes de volver a preguntar una tarjeta de cada caja.
INTERVALOS = {1: 0, 2: 1, 3: 3, 4: 7, 5: 14}
CAJA_MAX = max(INTERVALOS)


def normaliza(s):
    """Quita espacios y puntuación y unifica anchura (NFKC)."""
    s = unicodedata.normalize("NFKC", s)
    return "".join(c for c in s if not c.isspace() and c not in "。、.,!?！？")


def lee_mazo(nombre):
    ruta = MAZOS / f"{nombre}.tsv"
    if not ruta.exists():
        sys.exit(f"No existe el mazo {ruta}")
    lineas = [l for l in ruta.read_text(encoding="utf-8").splitlines()
              if l.strip() and not l.startswith("#")]
    tarjetas = []
    for fila in csv.DictReader(lineas, delimiter="\t"):
        kana = [k.strip() for k in (fila.get("kana") or "").split("/") if k.strip()]
        kanji = [k.strip() for k in (fila.get("kanji") or "").split("/") if k.strip()]
        tarjetas.append({
            "id": fila["id"].strip(),
            "pregunta": fila["pregunta"].strip(),
            "kana": kana,
            "kanji": kanji,
            "nota": (fila.get("nota") or "").strip(),
            "validas": {normaliza(x) for x in kana + kanji},
        })
    return tarjetas


def lee_estado(nombre):
    ruta = DATOS / f"{nombre}_estado.json"
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8"))
    return {}


def guarda_estado(nombre, estado):
    DATOS.mkdir(exist_ok=True)
    ruta = DATOS / f"{nombre}_estado.json"
    ruta.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")


def registra(nombre, tarjeta, respuesta, ok):
    DATOS.mkdir(exist_ok=True)
    ruta = DATOS / f"{nombre}_log.tsv"
    nuevo = not ruta.exists()
    with ruta.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        if nuevo:
            w.writerow(["fecha", "id", "pregunta", "respuesta", "ok"])
        w.writerow([dt.datetime.now().isoformat(timespec="seconds"),
                    tarjeta["id"], tarjeta["pregunta"], respuesta, int(ok)])


def info(estado, tid):
    return estado.setdefault(tid, {"caja": 1, "ultima": None, "aciertos": 0, "fallos": 0})


def toca(e, hoy):
    if e["ultima"] is None:
        return True
    dias = (hoy - dt.date.fromisoformat(e["ultima"])).days
    return dias >= INTERVALOS[e["caja"]]


def elige(tarjetas, estado, n):
    hoy = dt.date.today()
    pendientes = [t for t in tarjetas if toca(info(estado, t["id"]), hoy)]
    random.shuffle(pendientes)
    pendientes.sort(key=lambda t: estado[t["id"]]["caja"])   # primero las cajas bajas
    sel = pendientes[:n]
    if len(sel) < n:   # si quedan huecos, repasar también las no pendientes
        resto = [t for t in tarjetas if t not in sel]
        random.shuffle(resto)
        resto.sort(key=lambda t: estado[t["id"]]["caja"])
        sel += resto[: n - len(sel)]
    random.shuffle(sel)
    return sel


def solucion(t):
    partes = ["・".join(t["kana"])]
    if t["kanji"]:
        partes.append("・".join(t["kanji"]))
    s = "  ".join(partes)
    return s + (f"   ({t['nota']})" if t["nota"] else "")


def sesion(nombre, n):
    tarjetas = lee_mazo(nombre)
    estado = lee_estado(nombre)
    cola = elige(tarjetas, estado, n)
    # Solo sube de caja la tarjeta a la que le tocaba; repasar antes de tiempo no cuenta.
    tocaba = {t["id"] for t in cola if toca(info(estado, t["id"]), dt.date.today())}
    hoy = dt.date.today().isoformat()
    aciertos = fallos = 0
    falladas = []
    print(f"Mazo «{nombre}»: {len(cola)} tarjetas. Responde en japonés; :q para salir.\n")
    repaso = False
    i = 0
    while i < len(cola):
        t = cola[i]
        i += 1
        try:
            r = input(f"{'(repaso) ' if repaso else ''}{t['pregunta']} → ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if r.strip() == ":q":
            break
        ok = normaliza(r) in t["validas"]
        registra(nombre, t, r.strip(), ok)
        if repaso:   # la segunda vuelta no cambia la caja
            print("  ✓" if ok else f"  ✗  {solucion(t)}")
        else:
            e = info(estado, t["id"])
            e["ultima"] = hoy
            if ok:
                aciertos += 1
                e["aciertos"] += 1
                if t["id"] in tocaba:
                    e["caja"] = min(e["caja"] + 1, CAJA_MAX)
                otras = [x for x in t["kana"] + t["kanji"] if normaliza(x) != normaliza(r)]
                print("  ✓" + (f"  (también: {'・'.join(otras)})" if otras else ""))
            else:
                fallos += 1
                e["fallos"] += 1
                e["caja"] = 1
                falladas.append(t)
                print(f"  ✗  {solucion(t)}")
            guarda_estado(nombre, estado)
        if i == len(cola) and falladas and not repaso:
            print("\nOtra vuelta a las falladas (no cuenta para las cajas):\n")
            repaso = True
            cola, i = falladas[:], 0
            random.shuffle(cola)
    total = aciertos + fallos
    if total:
        print(f"\nSesión: {aciertos}/{total} aciertos ({100 * aciertos // total} %).")
    estadisticas(nombre, breve=True)


def estadisticas(nombre, breve=False):
    tarjetas = lee_mazo(nombre)
    estado = lee_estado(nombre)
    cajas = {c: 0 for c in INTERVALOS}
    vistas = 0
    for t in tarjetas:
        e = estado.get(t["id"])
        if e and e["ultima"]:
            vistas += 1
            cajas[e["caja"]] += 1
    print(f"Mazo «{nombre}»: {len(tarjetas)} tarjetas, {vistas} vistas alguna vez.")
    print("Cajas (1 = por aprender … 5 = dominada): "
          + "  ".join(f"{c}:{k}" for c, k in cajas.items()))
    if breve:
        return
    malas = sorted(
        (t for t in tarjetas if estado.get(t["id"], {}).get("fallos")),
        key=lambda t: (-estado[t["id"]]["fallos"], estado[t["id"]]["aciertos"]))
    if malas:
        print("\nLas que más fallas:")
        for t in malas[:10]:
            e = estado[t["id"]]
            print(f"  {t['pregunta']:<22} {e['fallos']} fallos, {e['aciertos']} aciertos"
                  f"  → {solucion(t)}")


def main():
    p = argparse.ArgumentParser(description="Tarjetas de vocabulario japonés.")
    p.add_argument("mazo", nargs="?", help="nombre del mazo (archivo en mazos/ sin .tsv)")
    p.add_argument("-n", type=int, default=20, help="tarjetas por sesión (20)")
    p.add_argument("--stats", action="store_true", help="estadísticas del mazo")
    p.add_argument("--list", action="store_true", help="mazos disponibles")
    a = p.parse_args()
    if a.list or not a.mazo:
        print("Mazos:", ", ".join(sorted(x.stem for x in MAZOS.glob("*.tsv"))))
        return
    if a.stats:
        estadisticas(a.mazo)
    else:
        sesion(a.mazo, a.n)


if __name__ == "__main__":
    main()
