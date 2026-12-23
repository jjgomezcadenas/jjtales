#!/usr/bin/env python3
"""Registro y cajas de Leitner para los repasos con el Sensei (Claude) en el chat.

Elementos:
    duo:<n>   palabra del mazo tarjetas/mazos/duo.tsv; su estado se guarda en los
              mismos archivos que usa tarjetas.py, así que cada palabra tiene una
              sola medida de dominio, se practique con el programa o en el chat
    s1-f01…   frase tipo de una sesión   } en sensei/items.tsv; estado en
    s1-v1…    variante                   } sensei/datos/

Modos (igual que tarjetas.py): nihongo = se responde en japonés (por defecto);
gaijin = se responde en español o inglés. Cada modo tiene su caja.

Resultados:
    bien   la caja sube (solo si le tocaba repasarse)
    casi   acertado al repetir tras la corrección: la caja no se mueve
    mal    la caja vuelve a la 1

Uso:
    python3 sensei.py registra s1-v3 mal --respuesta "何時に明日は余儀ますか" \\
            --error "conversor/orden" [--modo nihongo] [--fecha 2026-12-23]
    python3 sensei.py toca [-n 15] [--modo nihongo]   # lo que toca repasar hoy
    python3 sensei.py stats                           # cajas y errores más frecuentes
"""

import argparse
import collections
import csv
import datetime as dt
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATOS = BASE / "datos"
ITEMS = BASE / "items.tsv"
sys.path.insert(0, str(BASE.parent / "tarjetas"))
import tarjetas as T  # noqa: E402

MAZO = "duo"
RESULTADOS = ("bien", "casi", "mal")


# ---------------------------------------------------------------- datos

def lee_items():
    lineas = [l for l in ITEMS.read_text(encoding="utf-8").splitlines()
              if l.strip() and not l.startswith("#")]
    return {f["id"]: f for f in csv.DictReader(lineas, delimiter="\t")}


def lee_estado():
    ruta = DATOS / "estado.json"
    estado = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}
    for m in T.MODOS:
        estado.setdefault(m, {})
    return estado


def guarda_estado(estado):
    DATOS.mkdir(exist_ok=True)
    (DATOS / "estado.json").write_text(
        json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")


def anota_log(fila):
    DATOS.mkdir(exist_ok=True)
    ruta = DATOS / "log.tsv"
    nuevo = not ruta.exists()
    with ruta.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        if nuevo:
            w.writerow(["fecha", "id", "modo", "resultado", "respuesta", "error"])
        w.writerow(fila)


def aplica(e, resultado, fecha):
    """Mueve la caja según el resultado, con la regla de tarjetas.py."""
    tocaba = T.toca(e, fecha)
    e["ultima"] = fecha.isoformat()
    e.setdefault("casi", 0)
    if resultado == "bien":
        e["aciertos"] += 1
        if tocaba:
            e["caja"] = min(e["caja"] + 1, T.CAJA_MAX)
    elif resultado == "casi":
        e["casi"] += 1
    else:
        e["fallos"] += 1
        e["caja"] = 1


# ---------------------------------------------------------------- órdenes

def registra(a):
    fecha = dt.date.fromisoformat(a.fecha) if a.fecha else dt.date.today()
    if a.id.startswith("duo:"):
        tid = a.id.split(":", 1)[1]
        tarjetas = {t["id"]: t for t in T.lee_mazo(MAZO)}
        if tid not in tarjetas:
            sys.exit(f"No hay tarjeta {tid} en el mazo {MAZO}.")
        todo = T.lee_estado(MAZO)
        aplica(T.info(todo[a.modo], tid), a.resultado, fecha)
        T.guarda_estado(MAZO, todo)
        t = tarjetas[tid]
        ok = {"bien": "1", "casi": "casi", "mal": "0"}[a.resultado]
        # mismo log que tarjetas.py, para que la palabra tenga un solo historial
        T.registra(MAZO, a.modo, t, T.pregunta(t, a.modo) + " [sensei]",
                   a.respuesta, ok)
    else:
        if a.id not in lee_items():
            sys.exit(f"No hay elemento {a.id} en {ITEMS.name}.")
        estado = lee_estado()
        aplica(T.info(estado[a.modo], a.id), a.resultado, fecha)
        guarda_estado(estado)
    anota_log([fecha.isoformat(), a.id, a.modo, a.resultado, a.respuesta, a.error])
    print(f"{a.id} ({a.modo}): {a.resultado}")


def pendientes(modo):
    """(id, clase, caja, pregunta, solución) de todo lo que toca repasar hoy."""
    hoy = dt.date.today()
    filas = []
    todo = T.lee_estado(MAZO)
    for t in T.se_preguntan(T.lee_mazo(MAZO)):
        e = todo[modo].get(t["id"]) or {"caja": 1, "ultima": None}
        if T.toca(e, hoy):
            filas.append((f"duo:{t['id']}", "palabra", e["caja"],
                          T.pregunta(t, modo), T.solucion(t, modo)))
    estado = lee_estado()
    for i in lee_items().values():
        e = estado[modo].get(i["id"]) or {"caja": 1, "ultima": None}
        if T.toca(e, hoy):
            p, s = (i["es"], i["ja"]) if modo == "nihongo" else (i["ja"], i["es"])
            filas.append((i["id"], i["clase"], e["caja"], p, s))
    filas.sort(key=lambda f: f[2])
    return filas


def toca(a):
    filas = pendientes(a.modo)
    print(f"Pendientes hoy (modo {a.modo}): {len(filas)}")
    for f in filas[: a.n]:
        print("  " + "  ".join([f[0], f[1], f"caja {f[2]}", f[3], "→", f[4]]))


def stats(a):
    estado = lee_estado()
    items = lee_items()
    for modo in T.MODOS:
        cajas = collections.Counter()
        for iid in items:
            e = estado[modo].get(iid)
            if e and e["ultima"]:
                cajas[(items[iid]["clase"], e["caja"])] += 1
        if cajas:
            print(f"Modo {modo}:")
            for clase in ("frase", "variante"):
                print(f"  {clase:<9} " + "  ".join(
                    f"{c}:{cajas[(clase, c)]}" for c in T.INTERVALOS))
    T.estadisticas(MAZO, breve=True)
    ruta = DATOS / "log.tsv"
    if ruta.exists():
        errores = collections.Counter()
        with ruta.open(encoding="utf-8") as f:
            for fila in csv.DictReader(f, delimiter="\t"):
                for err in filter(None, (fila["error"] or "").split("/")):
                    errores[err.strip()] += 1
        if errores:
            print("\nErrores más frecuentes:")
            for err, k in errores.most_common(10):
                print(f"  {err:<20} {k}")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="orden", required=True)
    r = sub.add_parser("registra", help="anota un intento")
    r.add_argument("id")
    r.add_argument("resultado", choices=RESULTADOS)
    r.add_argument("--respuesta", default="")
    r.add_argument("--error", default="", help="tipos de error separados por /")
    r.add_argument("--modo", choices=T.MODOS, default="nihongo")
    r.add_argument("--fecha", help="AAAA-MM-DD (por defecto, hoy)")
    t = sub.add_parser("toca", help="lo que toca repasar hoy")
    t.add_argument("-n", type=int, default=15)
    t.add_argument("--modo", choices=T.MODOS, default="nihongo")
    sub.add_parser("stats", help="cajas y errores más frecuentes")
    a = p.parse_args()
    {"registra": registra, "toca": toca, "stats": stats}[a.orden](a)


if __name__ == "__main__":
    main()
