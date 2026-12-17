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
- En los ejercicios, Claude señala los errores y no toca el archivo; el autor decide en cada caso si los corrige él o se los deja corregir a Claude.

## Decisión (24-11-2026): sistema mixto

- **Claude:** revisión de textos y variantes (requiere criterio).
- **Programa propio:** tarjetas de vocabulario. Script en Python para el terminal; aciertos y errores guardados en archivo; repaso espaciado (Leitner); acepta kana o kanji y muestra ambas formas al fallar.
- **Puente:** Claude prepara el vocabulario por lección (archivo sencillo: español/inglés, kana, kanji) y lee el registro de resultados para orientar frases y variantes hacia las palabras que más falla.
- **Anki descartado:** el autor lo usó y le costaba interaccionar con él; además sus datos quedan encerrados en la aplicación.

## Fuentes del vocabulario (mixto)

- Listas del autor escritas directamente en japonés: Claude añade la traducción (español o inglés, indistinto).
- Fotos del libro (*Genki*, 3.ª edición) o instrucciones del autor.

## Tarjetas: implementado (24-11-2026)

- `tarjetas/tarjetas.py`; mazos en `tarjetas/mazos/<nombre>.tsv` (id, pregunta, kana, kanji, nota; alternativas con `/`).
- Resultados en `tarjetas/datos/`: `<mazo>_estado.json` (caja de Leitner, aciertos, fallos) y `<mazo>_log.tsv` (cada intento). Claude los lee para orientar la revisión.
- Cajas 1–5, intervalos 0/1/3/7/14 días. Acierto: sube de caja solo si le tocaba; fallo: vuelve a la caja 1. Las falladas se repiten al final de la sesión, sin contar para las cajas.
- Piloto: mazo `numeros` (1–20, decenas hasta 100, centenas hasta 1000; 37 tarjetas).

## Ideas para más adelante

- Dirección inversa (japonés → español).
- Números compuestos al azar (p. ej., 347), generados por el programa.
