#!/usr/bin/env python3
"""Tabla de vocabulario de una sesión de Duolingo, para el recap en LaTeX.

Lee el mazo tarjetas/mazos/duo.tsv, toma las tarjetas cuya columna «sesion»
coincide con la pedida y escribe duo/vocab/<sesion>.tex (una longtable con
furigana sobre los kanji), que el .tex de la sesión incluye con \\input.

Uso:
    python3 duo/vocab.py 23-dec-s1
"""

import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent / "tarjetas"))
import tarjetas as T  # noqa: E402

ES_KANJI = re.compile(r"[\u3400-\u9fff々]")


def escapa(s):
    return re.sub(r"([&%#_$])", r"\\\1", s)


def furigana(kanji, kana):
    """Pone \\ruby sobre cada tramo de kanji, sacando su lectura del kana.

    El kana que acompaña a los kanji (okurigana, prefijos como お o ご, el
    katakana de バス停) se usa como ancla: 泳ぎます + およぎます → \\ruby{泳}{およ}ぎます.
    Si no se puede alinear, pone la lectura entera sobre la palabra.
    """
    tramos = re.findall(r"[\u3400-\u9fff々]+|[^\u3400-\u9fff々]+", kanji)
    patron = "".join("(.+?)" if ES_KANJI.match(t) else
                     "(" + re.escape(T.a_hiragana(t)) + ")" for t in tramos)
    m = re.fullmatch(patron, T.a_hiragana(kana))
    if not m:
        return rf"\ruby{{{kanji}}}{{{kana}}}"
    out = []
    for t, lect in zip(tramos, m.groups()):
        out.append(rf"\ruby{{{t}}}{{{lect}}}" if ES_KANJI.match(t) else t)
    return "".join(out)


def palabra(t):
    if t["kanji"]:
        return furigana(t["kanji"][0], t["kana"][0])
    return "・".join(t["kana"])


def lectura(t):
    return t["romaji"] or " / ".join(dict.fromkeys(T.romaji(k) for k in t["kana"]))


def tabla(sesion):
    tarjetas = [t for t in T.lee_mazo("duo") if t["sesion"] == sesion]
    if not tarjetas:
        sys.exit(f"No hay tarjetas de la sesión {sesion} en el mazo duo.")
    filas = []
    for t in tarjetas:
        tipo = t["tipo"] + ("$^{*}$" if t["tipo"] in T.NO_SE_PREGUNTAN else "")
        filas.append("  " + " & ".join([
            palabra(t), r"\textit{" + escapa(lectura(t)) + "}",
            escapa(", ".join(t["en"])), escapa(", ".join(t["es"])),
            escapa(tipo).replace(r"\$", "$")]) + r" \\")
    cab = r"  Japonés & Rōmaji & Inglés & Español & Tipo \\"
    return "\n".join([
        f"% Generado por duo/vocab.py a partir de tarjetas/mazos/duo.tsv ({sesion}).",
        "% No editar a mano: corregir el mazo y volver a generar.",
        r"\begin{longtable}{@{}l>{\raggedright}p{2.6cm}>{\raggedright}p{3.2cm}"
        r">{\raggedright}p{3.2cm}l@{}}",
        r"\toprule", cab, r"\midrule\endfirsthead",
        r"\toprule", cab, r"\midrule\endhead",
        r"\bottomrule\endlastfoot",
        *filas,
        r"\end{longtable}",
        f"{len(tarjetas)} palabras. $^{{*}}$\\,Se guardan en el mazo como referencia,"
        " pero no se preguntan.",
        "",
    ])


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sesion = sys.argv[1]
    destino = BASE / "vocab" / f"{sesion}.tex"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(tabla(sesion), encoding="utf-8")
    print(f"Escrito {destino.relative_to(BASE.parent)}")


if __name__ == "__main__":
    main()
