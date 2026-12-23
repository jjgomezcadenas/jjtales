#!/usr/bin/env python3
"""Tarjetas de vocabulario japonés con repaso espaciado (cajas de Leitner).

Dos modos:
    nihongo  el programa propone la palabra en inglés y español, «read (leer)»,
             y se responde en japonés (hiragana, katakana o kanji)
    gaijin   el programa propone la palabra en japonés con el rōmaji entre
             paréntesis, «読みます (yomimasu)», y se responde en español o inglés

Uso:
    python3 tarjetas.py duo                # sesión en modo nihongo (20 tarjetas)
    python3 tarjetas.py duo -m gaijin      # sesión en modo gaijin
    python3 tarjetas.py duo -n 10          # sesión de 10 tarjetas
    python3 tarjetas.py duo --idioma es    # modo nihongo: proponer solo en español (es, en, ambos)
    python3 tarjetas.py duo --stats        # estadísticas del mazo (los dos modos)
    python3 tarjetas.py duo -b partícula   # tabla de las tarjetas que contienen el texto
    python3 tarjetas.py -b which           # lo mismo, en todos los mazos
    python3 tarjetas.py --list             # mazos disponibles
    python3 tarjetas.py -h                 # esta ayuda

Durante la sesión:
    escribe la respuesta y pulsa Intro
    Intro sin escribir nada = «no lo sé» (cuenta como fallo)
    :q = terminar la sesión (lo hecho hasta ahí queda guardado)
    :h = recordar estos comandos (no cuenta como respuesta)

Mazos en mazos/<nombre>.tsv; resultados en datos/<nombre>_estado.json
(caja de cada tarjeta, separada por modo) y datos/<nombre>_log.tsv (cada intento).

Columna opcional «tipo» (verbo, nombre, partícula…): las de tipo «partícula»
se guardan en el mazo como referencia, pero no salen en las sesiones ni en las
estadísticas. La búsqueda (-b) mira todas las columnas, también el tipo y la nota.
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

MODOS = ("nihongo", "gaijin")

# Tipos que se guardan como referencia pero no se preguntan.
NO_SE_PREGUNTAN = {"partícula", "terminación"}

# Días que deben pasar antes de volver a preguntar una tarjeta de cada caja.
INTERVALOS = {1: 0, 2: 1, 3: 3, 4: 7, 5: 14}
CAJA_MAX = max(INTERVALOS)


# ---------------------------------------------------------------- kana y rōmaji

def a_hiragana(s):
    """Pasa el katakana a hiragana (ー se queda como está)."""
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in s)


def _tabla_romaji():
    mono = {}
    filas = {
        "": "あいうえお", "k": "かきくけこ", "s": "さしすせそ", "t": "たちつてと",
        "n": "なにぬねの", "h": "はひふへほ", "m": "まみむめも", "r": "らりるれろ",
        "g": "がぎぐげご", "z": "ざじずぜぞ", "d": "だぢづでど", "b": "ばびぶべぼ",
        "p": "ぱぴぷぺぽ",
    }
    for cons, kanas in filas.items():
        for k, v in zip(kanas, "aiueo"):
            mono[k] = cons + v
    mono.update({"し": "shi", "ち": "chi", "つ": "tsu", "ふ": "fu", "じ": "ji",
                 "ぢ": "ji", "づ": "zu", "や": "ya", "ゆ": "yu", "よ": "yo",
                 "わ": "wa", "を": "o", "ゔ": "vu",
                 "ぁ": "a", "ぃ": "i", "ぅ": "u", "ぇ": "e", "ぉ": "o",
                 "ゃ": "ya", "ゅ": "yu", "ょ": "yo"})
    di = {}
    for k, c in {"き": "ky", "ぎ": "gy", "に": "ny", "ひ": "hy", "び": "by",
                 "ぴ": "py", "み": "my", "り": "ry",
                 "し": "sh", "ち": "ch", "じ": "j", "ぢ": "j"}.items():
        for p, v in zip("ゃゅょ", "auo"):   # kya, sha, cho, ju…
            di[k + p] = c + v
        if c in ("sh", "ch", "j"):          # シェ, チェ, ジェ
            di[k + "ぇ"] = c + "e"
    for p, v in zip("ぁぃぇぉ", "aieo"):   # sonidos del katakana
        di["ふ" + p] = "f" + v
        di["ゔ" + p] = "v" + v
    di.update({"てぃ": "ti", "でぃ": "di", "とぅ": "tu", "どぅ": "du",
               "うぃ": "wi", "うぇ": "we", "うぉ": "wo"})
    return mono, di


MONO, DIGRAFOS = _tabla_romaji()


def romaji(s):
    """Rōmaji (Hepburn, vocales largas tal como se escriben) de una palabra en kana."""
    s = a_hiragana(unicodedata.normalize("NFKC", s))
    out, i, doblar = [], 0, False
    while i < len(s):
        c = s[i]
        if s[i:i + 2] in DIGRAFOS:
            r = DIGRAFOS[s[i:i + 2]]
            i += 1
        elif c == "っ":
            doblar = True
            i += 1
            continue
        elif c == "ー":
            r = out[-1][-1] if out and out[-1][-1] in "aiueo" else "-"
        elif c == "ん":
            r = "n'" if s[i + 1:i + 2] and s[i + 1] in "あいうえおやゆよ" else "n"
        else:
            r = MONO.get(c, c)
        i += 1
        if doblar:
            if r[0].isalpha():
                r = ("t" if r.startswith("ch") else r[0]) + r
            doblar = False
        out.append(r)
    return "".join(out)


# ---------------------------------------------------------------- comparación

def normaliza(s):
    """Quita espacios y puntuación y unifica anchura (NFKC)."""
    s = unicodedata.normalize("NFKC", s)
    return "".join(c for c in s if not c.isspace() and c not in "。、.,!?！？")


def clave_ja(s):
    """Para comparar respuestas en japonés: hiragana y katakana valen lo mismo."""
    return a_hiragana(normaliza(s))


def clave_occ(s):
    """Para comparar respuestas en español o inglés: sin mayúsculas, tildes,
    puntuación ni el «to» inicial de los verbos ingleses."""
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = "".join(c if c.isalnum() or c.isspace() else " " for c in s)
    palabras = s.split()
    if len(palabras) > 1 and palabras[0] == "to":
        palabras = palabras[1:]
    return " ".join(palabras)


# ---------------------------------------------------------------- mazos y datos

def lee_mazo(nombre):
    ruta = MAZOS / f"{nombre}.tsv"
    if not ruta.exists():
        sys.exit(f"No existe el mazo {ruta}")
    lineas = [l for l in ruta.read_text(encoding="utf-8").splitlines()
              if l.strip() and not l.startswith("#")]
    tarjetas = []
    for fila in csv.DictReader(lineas, delimiter="\t"):
        def campo(c):
            return [x.strip() for x in (fila.get(c) or "").split("/") if x.strip()]
        t = {"id": fila["id"].strip(), "es": campo("es"), "en": campo("en"),
             "kana": campo("kana"), "kanji": campo("kanji"),
             "nota": (fila.get("nota") or "").strip(),
             # columna opcional: rōmaji a mano cuando el automático no vale (は = wa)
             "romaji": (fila.get("romaji") or "").strip(),
             "tipo": (fila.get("tipo") or "").strip(),
             "sesion": (fila.get("sesion") or "").strip()}
        t["validas"] = {
            "nihongo": {clave_ja(x) for x in t["kana"] + t["kanji"]},
            "gaijin": {clave_occ(x) for x in t["es"] + t["en"]},
        }
        tarjetas.append(t)
    return tarjetas


def se_preguntan(tarjetas):
    return [t for t in tarjetas if t["tipo"] not in NO_SE_PREGUNTAN]


def lee_estado(nombre):
    ruta = DATOS / f"{nombre}_estado.json"
    estado = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}
    for m in MODOS:
        estado.setdefault(m, {})
    return estado


def guarda_estado(nombre, estado):
    DATOS.mkdir(exist_ok=True)
    ruta = DATOS / f"{nombre}_estado.json"
    ruta.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")


def registra(nombre, modo, tarjeta, pregunta, respuesta, ok):
    DATOS.mkdir(exist_ok=True)
    ruta = DATOS / f"{nombre}_log.tsv"
    nuevo = not ruta.exists()
    with ruta.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        if nuevo:
            w.writerow(["fecha", "modo", "id", "pregunta", "respuesta", "ok"])
        w.writerow([dt.datetime.now().isoformat(timespec="seconds"), modo,
                    tarjeta["id"], pregunta, respuesta, int(ok)])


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


# ---------------------------------------------------------------- textos

def occidental(t, idioma="ambos"):
    """«read (leer)»: inglés y español; o solo uno de los dos."""
    es, en = t["es"][:1], t["en"][:1]
    if idioma == "es" and es:
        return es[0]
    if idioma == "en" and en:
        return en[0]
    if es and en and es[0] != en[0]:
        return f"{en[0]} ({es[0]})"
    return (en or es or ["?"])[0]


def japones(t):
    """«読みます (yomimasu)»: kanji si lo hay, si no kana; rōmaji entre paréntesis."""
    palabra = (t["kanji"] or t["kana"])[0]
    lecturas = dict.fromkeys(romaji(k) for k in t["kana"])   # まんが/マンガ: un solo «manga»
    return f"{palabra} ({t['romaji'] or ' / '.join(lecturas)})"


def pregunta(t, modo, idioma="ambos"):
    return occidental(t, idioma) if modo == "nihongo" else japones(t)


def solucion(t, modo):
    if modo == "nihongo":
        partes = ["・".join(t["kana"])]
        if t["kanji"]:
            partes.append("・".join(t["kanji"]))
        s = "  ".join(partes)
    else:
        s = " · ".join(t["en"] + [x for x in t["es"] if x not in t["en"]])
    return s + (f"   ({t['nota']})" if t["nota"] else "")


def tambien(t, modo, r):
    """Las otras formas válidas, además de la que se ha escrito."""
    if modo == "nihongo":   # p. ej. el kanji, o el katakana si se respondió en hiragana
        otras = [x for x in t["kana"] + t["kanji"] if normaliza(x) != normaliza(r)]
        return "・".join(otras)
    otras = [x for x in t["en"] + t["es"] if clave_occ(x) != clave_occ(r)]
    return " · ".join(dict.fromkeys(otras))


# ---------------------------------------------------------------- sesión

def sesion(nombre, n, modo, idioma):
    tarjetas = se_preguntan(lee_mazo(nombre))
    if not tarjetas:
        sys.exit(f"El mazo «{nombre}» está vacío.")
    todo = lee_estado(nombre)
    estado = todo[modo]
    clave = clave_ja if modo == "nihongo" else clave_occ
    cola = elige(tarjetas, estado, n)
    # Solo sube de caja la tarjeta a la que le tocaba; repasar antes de tiempo no cuenta.
    tocaba = {t["id"] for t in cola if toca(info(estado, t["id"]), dt.date.today())}
    hoy = dt.date.today().isoformat()
    aciertos = fallos = 0
    falladas = []
    en = "japonés" if modo == "nihongo" else "español o inglés"
    print(f"Mazo «{nombre}», modo {modo}: {len(cola)} tarjetas. "
          f"Responde en {en}; :q para salir, :h ayuda.\n")
    repaso = False
    i = 0
    while i < len(cola):
        t = cola[i]
        i += 1
        p = pregunta(t, modo, idioma)
        try:
            r = input(f"{'(repaso) ' if repaso else ''}{p} → ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if r.strip() == ":q":
            break
        if r.strip() == ":h":
            print(AYUDA_SESION)
            i -= 1          # vuelve a preguntar la misma tarjeta
            continue
        ok = bool(r.strip()) and clave(r) in t["validas"][modo]
        registra(nombre, modo, t, p, r.strip(), ok)
        otras = tambien(t, modo, r)
        bien = "  ✓" + (f"  (también: {otras})" if otras else "")
        mal = f"  ✗  {solucion(t, modo)}"
        if repaso:   # la segunda vuelta no cambia la caja
            print(bien if ok else mal)
        else:
            e = info(estado, t["id"])
            e["ultima"] = hoy
            if ok:
                aciertos += 1
                e["aciertos"] += 1
                if t["id"] in tocaba:
                    e["caja"] = min(e["caja"] + 1, CAJA_MAX)
                print(bien)
            else:
                fallos += 1
                e["fallos"] += 1
                e["caja"] = 1
                falladas.append(t)
                print(mal)
            guarda_estado(nombre, todo)
        if i == len(cola) and falladas and not repaso:
            print("\nOtra vuelta a las falladas (no cuenta para las cajas):\n")
            repaso = True
            cola, i = falladas[:], 0
            random.shuffle(cola)
    total = aciertos + fallos
    if total:
        print(f"\nSesión: {aciertos}/{total} aciertos ({100 * aciertos // total} %).")
    estadisticas(nombre, modos=(modo,), breve=True)


def estadisticas(nombre, modos=MODOS, breve=False):
    tarjetas = se_preguntan(lee_mazo(nombre))
    todo = lee_estado(nombre)
    print(f"Mazo «{nombre}»: {len(tarjetas)} tarjetas.")
    for modo in modos:
        estado = todo[modo]
        cajas = {c: 0 for c in INTERVALOS}
        vistas = 0
        for t in tarjetas:
            e = estado.get(t["id"])
            if e and e["ultima"]:
                vistas += 1
                cajas[e["caja"]] += 1
        print(f"\nModo {modo}: {vistas} vistas alguna vez.")
        print("Cajas (1 = por aprender … 5 = dominada): "
              + "  ".join(f"{c}:{k}" for c, k in cajas.items()))
        if breve:
            continue
        malas = sorted(
            (t for t in tarjetas if estado.get(t["id"], {}).get("fallos")),
            key=lambda t: (-estado[t["id"]]["fallos"], estado[t["id"]]["aciertos"]))
        if malas:
            print("Las que más fallas:")
            for t in malas[:10]:
                e = estado[t["id"]]
                print(f"  {pregunta(t, modo):<24} {e['fallos']} fallos, "
                      f"{e['aciertos']} aciertos  → {solucion(t, modo)}")


# ---------------------------------------------------------------- búsqueda

def ancho(s):
    """Columnas que ocupa el texto en el terminal (los caracteres japoneses, dos)."""
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def rellena(s, n):
    return s + " " * (n - ancho(s))


def busca(nombres, texto):
    """Tabla de las tarjetas que contienen el texto en cualquier columna."""
    q = clave_occ(texto)
    filas = []
    for nombre in nombres:
        for t in lee_mazo(nombre):
            lect = t["romaji"] or " / ".join(dict.fromkeys(romaji(k) for k in t["kana"]))
            campos = t["es"] + t["en"] + t["kana"] + t["kanji"] + [t["nota"], t["tipo"], t["sesion"], lect]
            if any(q and q in clave_occ(c) for c in campos) or \
                    any(clave_ja(texto) and clave_ja(texto) in clave_ja(c)
                        for c in t["kana"] + t["kanji"] + [t["nota"]]):
                ja = "・".join(t["kanji"] + t["kana"])
                filas.append([ja, lect, ", ".join(t["en"]), ", ".join(t["es"]),
                              t["tipo"] + ("" if t["tipo"] not in NO_SE_PREGUNTAN
                                           else " (no se pregunta)"),
                              t["nota"]] + ([nombre] if len(nombres) > 1 else []))
    if not filas:
        print(f"Nada con «{texto}».")
        return
    cab = ["japonés", "rōmaji", "inglés", "español", "tipo", "nota"]
    cab += ["mazo"] if len(nombres) > 1 else []
    # la nota, que es larga, va al final y sin recortar
    anchos = [max(ancho(f[i]) for f in [cab] + filas) for i in range(len(cab))]
    orden = [i for i in range(len(cab)) if cab[i] != "nota"] + [cab.index("nota")]
    for f in [cab, ["─" * anchos[i] for i in range(len(cab))]] + filas:
        print("  ".join(rellena(f[i], anchos[i]) for i in orden).rstrip())


class Ayuda(argparse.RawDescriptionHelpFormatter):
    """Ayuda en español y con el texto de arriba tal cual."""
    def add_usage(self, usage, actions, groups, prefix=None):
        return super().add_usage(usage, actions, groups, prefix="uso: ")


AYUDA_SESION = ("  Intro sin escribir nada = «no lo sé» (fallo)   "
                ":q = terminar (lo hecho queda guardado)   :h = esta ayuda")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=Ayuda, add_help=False)
    p._positionals.title = "argumentos"
    p._optionals.title = "opciones"
    p.add_argument("-h", "--help", action="help", help="muestra esta ayuda y termina")
    p.add_argument("mazo", nargs="?", help="nombre del mazo (archivo en mazos/ sin .tsv)")
    p.add_argument("-m", "--modo", choices=MODOS, default="nihongo",
                   help="nihongo: responder en japonés (por defecto); "
                        "gaijin: responder en español o inglés")
    p.add_argument("--idioma", choices=("ambos", "es", "en"), default="ambos",
                   help="modo nihongo: idioma en que se propone la palabra (ambos)")
    p.add_argument("-n", type=int, default=20, help="tarjetas por sesión (20)")
    p.add_argument("--stats", action="store_true", help="estadísticas del mazo")
    p.add_argument("--list", action="store_true", help="mazos disponibles")
    p.add_argument("-b", "--buscar", metavar="TEXTO",
                   help="tabla de las tarjetas que contienen TEXTO (sin mazo: en todos)")
    a = p.parse_args()
    if a.buscar:
        nombres = [a.mazo] if a.mazo else sorted(x.stem for x in MAZOS.glob("*.tsv"))
        busca(nombres, a.buscar)
        return
    if not a.mazo and not a.list:
        p.print_help()
        print()
    if a.list or not a.mazo:
        print("Mazos:", ", ".join(sorted(x.stem for x in MAZOS.glob("*.tsv"))))
        return
    if a.stats:
        estadisticas(a.mazo)
    else:
        sesion(a.mazo, a.n, a.modo, a.idioma)


if __name__ == "__main__":
    main()
