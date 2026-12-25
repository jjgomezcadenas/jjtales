# Estado actual

*Actualizado: 25-12-2026.*

## Dónde estamos

- Sesión de Duolingo **duo-23-dec-s1** cerrada: `duo/duo-23-dec-s1.tex` escrito (frases, vocabulario,
  gramática, escritura en kana). Se añadió después la frase 23 (まいばん11時ごろ…): el autor tiene que
  recompilar.
- Mazo `duo`: 83 tarjetas. Ids 1–71 de la sesión 23-dec-s1; 72–83 de «recetas» (frases prácticas, 25-12):
  話します, 少し, 日本語, 毎朝, 新聞, ニュース, 本, 息子, 英語, 面白い, スペイン語, ありがとう.
- «Recetas» (25-12): frases prácticas con hablar/leer/decir en `sensei/items.tsv` (r-01, r-v1…r-v14), ronda
  cerrada el 25-12. Construcciones: Xを少し話します, 毎朝…を読みます, 「X」は日本語で何と言いますか, 英語の本 / 英語で本,
  「…」と言います. Gramática vista: で (medio / lugar de la acción) frente a に; kanji con 言.
- Sensei montado (`sensei/`): 24 frases tipo, 7 variantes de s1 y 15 de recetas en `items.tsv`. Variantes de s1
  registradas (2 bien, 4 casi, 1 mal). Frases tipo sin intentos todavía.
- Errores más frecuentes hasta ahora: conversor de kanji (余儀, 筋), falta una palabra (これは, 時),
  partícula (を), orden de las expresiones de tiempo.

## Preguntas abiertas

- ¿Añadir `% !TEX program = lualatex` a `genki/e1.tex`? (El editor del autor compilaba con pdflatex.)

## Otros trabajos

- `docs/haiku.tex`: primer haiku del autor (冬来たる / ひとひらごとに / 雪の顔), con rōmaji, traducción y
  análisis. Idea: cada copo esconde un rostro de los que se han ido (Navidad). Vía moderna: dos kigo de invierno. Antes fue 冬近し.
- AGTOL: poema *Tractatus* (inglés) en `AGTOL/Kingdom/kingdom_tractatus.tex`, compilado; falta el español.
  Conversación para las notas del libro en `AGTOL/Kingdom/revision_gramatical.md`.
- `docs/tarjeta-navidad.tex`: tarjeta A5 con la foto (recortada de `docs/navidad2026.pdf`), el haiku sin
  furigana, la traducción y «Rostros queridos, lejanos, perdidos, que nos acompañan siempre.»

## Git

- Último commit: `9f220bc` (23-12-2026), subido a `origin/rv2`. Commit y push solo cuando el autor lo pida;
  proponerlo al cerrar cada sesión.

## Siguiente paso

- O bien un **repaso** con el Sensei (pendientes: todas las palabras, las frases y las variantes en caja 1),
  o bien una nueva sesión de Duolingo (**s2**: ids del mazo desde 84).

## Histórico de sesiones

| Fecha | Sesión | Qué se hizo |
|---|---|---|
| 23-12-2026 | duo-23-dec-s1 | 23 frases, 71 palabras, 12 puntos de gramática; 7 variantes (2 bien, 4 casi, 1 mal). Se montaron los dos modos de `tarjetas.py`, la búsqueda, el recap en LaTeX y el Sensei. |
| 25-12-2026 | recetas | Frases prácticas con hablar/leer/decir: 15 frases (r-01, r-v1…r-v14), 12 palabras nuevas (72–83). Errores: partícula, falta 何 en 何と言いますか (dos veces), スペイン mal escrito (dos veces), conversor (問います), orden 語何, 息子 vs 息子さん. |
