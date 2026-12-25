# Nihongo: sistema de revisión interactiva

Piloto: lección 1 de *Genki* (`genki/`). Documentos de referencia en `docs/`.

## Ideas (24-11-2026)

1. **Revisión de textos.** El autor escribe sus frases en `genki/eN.tex` (LuaLaTeX, `luatexja`, Hiragino). Claude las revisa: gramática, partículas, kana/kanji, puntuación (。、).
2. **Variantes.** Tras la revisión, Claude propone variantes de las frases o construcciones estudiadas (cambiar sujeto, negación, pregunta con か, etc.), para practicar el mismo patrón.
3. **Tarjetas de vocabulario.** Se muestra la palabra en español o inglés y el autor escribe la traducción al japonés.
4. **Contar aciertos y errores** por palabra, para ver cómo va asimilando el vocabulario.

## Criterios del autor

- Japonés escrito todo seguido, sin espacios (aunque *Genki* los use al principio).
- Va por delante de *Genki* en kanji: usarlos cuando los conozca; no forzar hiragana.
- Mezcla a propósito kanji y kana para la misma palabra (2年生 / よんねんせい) para correlacionar las dos lecturas: no señalarlo como incoherencia.
- Vocabulario de Duolingo: si a una frase que pasa el autor le falta algo obvio (p. ej. una partícula), Claude lo añade al mazo e informa, sin preguntar.
- El rōmaji que pasa el autor es aproximado, un atajo para escribir rápido: palabras partidas o vocales cortas en rōmaji no cuentan como errores. Lo que importa es escribir bien en kana y kanji; los errores que se señalan son de gramática, y la escritura en kana se trata como punto de aprendizaje.
- Ejemplos con kanji: en los `.tex`, siempre con furigana; en el chat, lectura en hiragana entre paréntesis detrás del kanji: 泳(およ)ぎます.
- En los ejercicios, Claude señala los errores y no toca el archivo; el autor decide en cada caso si los corrige él o se los deja corregir a Claude.

## Decisión (24-11-2026): sistema mixto

- **Claude:** revisión de textos y variantes (requiere criterio).
- **Programa propio:** tarjetas de vocabulario. Script en Python para el terminal; aciertos y errores guardados en archivo; repaso espaciado (Leitner); acepta kana o kanji y muestra ambas formas al fallar.
- **Puente:** Claude prepara el vocabulario por lección (archivo sencillo: español/inglés, kana, kanji) y lee el registro de resultados para orientar frases y variantes hacia las palabras que más falla.
- **Anki descartado:** el autor lo usó y le costaba interaccionar con él; además sus datos quedan encerrados en la aplicación.

## Fuentes del vocabulario (mixto)

- Listas del autor escritas directamente en japonés: Claude añade la traducción (español o inglés, indistinto).
- Fotos del libro (*Genki*, 3.ª edición) o instrucciones del autor.

## Tarjetas: implementado (24-11-2026; dos modos desde el 23-12-2026)

- `tarjetas/tarjetas.py`; mazos en `tarjetas/mazos/<nombre>.tsv` (id, es, en, kana, kanji, nota; alternativas con `/`; la primera de `es` y de `en` es la que se muestra). Columna opcional `romaji` para cuando el automático no vale (は = wa).
- **Modo `nihongo`** (por defecto): propone `read (leer)`, inglés y español (`--idioma es|en` para uno solo); acepta hiragana, katakana o kanji. Hiragana y katakana valen lo mismo; al acertar muestra las otras formas (el kanji, o el katakana si se respondió en hiragana).
- **Modo `gaijin`** (`-m gaijin`): propone `読みます (yomimasu)`, kanji si lo hay y rōmaji siempre entre paréntesis; acepta español o inglés, sin distinguir mayúsculas ni tildes y sin exigir el «to» de los verbos ingleses.
- Resultados en `tarjetas/datos/`: `<mazo>_estado.json` (caja de Leitner, aciertos, fallos; **separado por modo**) y `<mazo>_log.tsv` (cada intento, con su modo). Claude los lee para orientar la revisión.
- Cajas 1–5, intervalos 0/1/3/7/14 días. Acierto: sube de caja solo si le tocaba; fallo: vuelve a la caja 1. Las falladas se repiten al final de la sesión, sin contar para las cajas.
- Columna opcional `tipo` (verbo, nombre, adjetivo, interrogativo, partícula…). Las de tipo `partícula` y `terminación` (ました…) se guardan como referencia pero no salen en sesiones ni estadísticas (23-12-2026). Las de tipo `expresión` (また明日…) sí se preguntan; llevan el rōmaji a mano, separado por palabras (*mata ashita*).
- **Búsqueda** (`-b TEXTO`, con o sin mazo): tabla de las tarjetas que contienen el texto en cualquier columna (traducciones, kana, kanji, rōmaji, tipo, nota). P. ej. `-b partícula`, `-b which`, `-b interrogativo`, `-b 好き`.
- Ayuda: `python3 tarjetas.py -h` (o sin argumentos); dentro de la sesión, `:h`.
- Mazo `numeros` (1–20, decenas hasta 100, centenas hasta 1000; 37 tarjetas).
- Mazo `duo` (23-12-2026): vocabulario de las clases de Duolingo. El autor pasa las palabras conforme estudia y Claude las incorpora con la traducción al español y al inglés. Un solo mazo por ahora.

## Recap de Duolingo (desde el 23-12-2026)

- Carpeta `duo/`. Una sesión por archivo, `duo-<día>-<mes>-s<n>.tex` (p. ej. `duo-23-dec-s1.tex`), compilable sola; `duo-recap.tex` las reúne (la más reciente primero; `docmute` ignora el preámbulo de cada sesión). Preámbulo común en `duo/estilo.tex`: `\rb{漢字}{かんじ}` para furigana, `\frase{…}` para cada frase.
- Cada sesión: 1. Frases: el japonés con furigana y debajo el rōmaji correcto, la traducción y, si lo hay, un comentario gramatical relevante. No se reproduce lo anotado ni se señala lo que faltaba. 2. Vocabulario (tabla generada con `python3 duo/vocab.py <sesión>` a partir de la columna `sesion` del mazo `duo`; no se edita a mano). 3. Gramática. 4. Escritura en kana (lo que el rōmaji no enseña). Variantes (no van al `.tex`): Claude propone frases en español con los patrones y el vocabulario de la sesión; se proponen de una en una; el autor contesta en el chat en kana/kanji (no rōmaji); se corrigen y se registran en el Sensei. A «¿repites?» el autor contesta はい (repite) o いいえ (siguiente), sin cambiar de teclado.
- Protocolo: el autor pasa frases y palabras sueltas (distintas: las palabras solo van al mazo y a la tabla); antes de escribir el `.tex`, Claude presenta el borrador por partes en el chat y se comenta; luego escribe; el autor compila.

## Sensei: repasos en el chat con registro de dominio (desde el 23-12-2026)

- Decisión: los repasos interactivos los lleva Claude (el Sensei) en el chat; los programas en Python quedan para práctica autónoma y estadísticas. Todo lo que sale se mide con cajas de Leitner.
- Elementos: palabras (`duo:<n>`, del mazo `duo`; su estado se guarda en los mismos archivos que usa `tarjetas.py`, una sola medida por palabra), frases tipo (`s1-f01`…) y variantes (`s1-v1`…), estas dos en `sensei/items.tsv` (es, ja, rōmaji, patrones).
- Resultados: **bien** (sube de caja si le tocaba), **casi** (acertado al repetir tras la corrección; la caja no se mueve), **mal** (caja 1). Cada intento se anota con su tipo de error (partícula, orden, conversor, falta-palabra…) en `sensei/datos/log.tsv`; estado en `sensei/datos/estado.json`.
- Claude registra con `python3 sensei/sensei.py registra <id> <bien|casi|mal> --respuesta … --error …`; `toca` lista lo pendiente; `stats` da cajas y errores más frecuentes.
- Pistas al proponer una frase: sí, y útiles (vocabulario nuevo y las piezas de la construcción) la primera vez que sale una construcción o tras un fallo en ella; cuando ya está dominada, sin pistas. Claude lleva la cuenta con el registro del Sensei. (El «prompt sugerido» de Claude Code, que adelantaba respuestas, lo desactivó el autor en `/config`.)
- «Repaso»: Claude elige lo que toca, mezcla palabras, frases y variantes, de una en una (はい/いいえ para repetir), registra cada intento y al final resume resultados y patrones fallados.
- Las variantes no van al `.tex` de la sesión: se guardan con su resultado.

## Continuidad entre conversaciones (23-12-2026)

- `CLAUDE.md` (se carga solo en `nihongo/`): qué leer al empezar y cómo mantener el estado.
- `ESTADO.md`: dónde estamos, preguntas abiertas, siguiente paso, histórico de sesiones. Claude lo actualiza tras cada paso importante, no solo al final.

## Ideas para más adelante

- Números compuestos al azar (p. ej., 347), generados por el programa.
