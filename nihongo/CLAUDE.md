# Nihongo: instrucciones para Claude (el Sensei)

## Al empezar cualquier conversación aquí

1. Leer `ESTADO.md`: dónde estamos, qué quedó a medias, preguntas abiertas, siguiente paso.
2. Leer `PLAN.md`: diseño del sistema y criterios del autor.
3. Si se va a repasar: `python3 sensei/sensei.py toca` y `python3 sensei/sensei.py stats`.

No volver a preguntar lo que ya está decidido en `PLAN.md` ni lo resuelto en `ESTADO.md`.

## Mantener el estado

- Actualizar `ESTADO.md` después de cada paso importante, no solo al final: sesión de Duolingo
  escrita o cerrada, repaso terminado, decisión nueva, pregunta abierta o resuelta. Una conversación
  puede cortarse en cualquier momento; lo que no esté en `ESTADO.md` se pierde.
- `ESTADO.md` es corto: estado actual + histórico de una línea por sesión. El detalle va en
  `PLAN.md` (diseño, criterios), en el mazo `tarjetas/mazos/duo.tsv` (palabras), en
  `sensei/items.tsv` (frases y variantes) y en `sensei/datos/` (resultados).
- Cada intento de repaso se registra en el momento con `sensei/sensei.py registra`, no al final.
- Decisiones nuevas del autor sobre el método: a `PLAN.md` (criterios o la sección que toque).

## Recordatorios rápidos (el detalle está en PLAN.md)

- Rōmaji del autor = atajo; no se corrige. Lo que cuenta es la gramática y la escritura en kana/kanji.
- Ejemplos con kanji: furigana en los `.tex`; en el chat, lectura en hiragana entre paréntesis: 泳(およ)ぎます.
- Variantes y preguntas de repaso: de una en una. «¿Repites?» → はい / いいえ.
- Si falta algo obvio en lo que pasa el autor, se añade e informa, sin preguntar.
- El autor compila los `.tex` (LuaLaTeX).
