# Un mundo feliz

*Inteligencia artificial, oligarquías tecnológicas y el fin de la ciencia*<br>
Juan José Gómez Cadenas · Ensayo en preparación

## Los dos documentos de trabajo

- [MundoFeliz.tex](libro/MundoFeliz.tex) · [PDF del libro](libro/MundoFeliz.pdf).
  Muestra para el agente con portada, índice de capítulos con sinopsis, prólogo,
  capítulos 1, 2 y 21 y biografía. El índice se edita en el propio maestro.
- [PlanMundoFeliz.tex](libro/PlanMundoFeliz.tex) · [PDF privado](libro/PlanMundoFeliz.pdf).
  Los capítulos escritos tienen resumen y notas de revisión. Los que están en
  preparación reúnen las ideas discutidas, materiales y fuentes. Los pendientes
  solo llevan el título y la sinopsis pública. No enviar al agente.

La [propuesta anterior](archivo/ElFinDeLaCiencia-propuesta.tex)
([PDF](archivo/ElFinDeLaCiencia-propuesta.pdf)) se conserva en archivo.

| Parte | Capítulos previstos | Incluidos en el maestro |
| --- | --- | --- |
| I. La tragedia de los *commons* | 1–8 | 1 y 2 |
| II. El fuego de Prometeo | 9–20 | Ninguno todavía |
| III. Un mundo feliz | 21–31 | 21 |
| IV. Otro mundo | 32–37 | Ninguno todavía |

La parábola *Un mundo feliz* abre la tercera parte. Su fichero conserva el
nombre `otro-mundo-feliz.tex`. El capítulo 37, *Hay otros mundos*, cerrará el
libro y todavía no tiene fichero. El epílogo *¡A las barricadas!* queda
comentado en ambos maestros.

## Para retomar el trabajo

Leer [AGENTS.md](AGENTS.md) y consultar `git status --short`. La versión de JJ
puede ser más reciente que el último commit. Comprobar qué documento está
revisando antes de editarlo. Durante las revisiones basta con comprobar que compila.

| Texto | Fuente en el libro |
| --- | --- |
| Prólogo. Aladino y las máquinas maravillosas | [feliz2.tex](libro/src/feliz2.tex) |
| I · 1. La tragedia de los *commons* | [la-tragedia-de-los-commons.tex](libro/src/la-tragedia-de-los-commons.tex) |
| I · 2. La génesis de una oligarquía | [la-genesis-de-una-oligarquia.tex](libro/src/la-genesis-de-una-oligarquia.tex) |
| III · 21. Un mundo feliz | [otro-mundo-feliz.tex](libro/src/otro-mundo-feliz.tex) |

El salto de 2 a 21 es deliberado. La muestra omite la portadilla de la segunda
parte. Antes de la parábola se ajustan los contadores de parte y capítulo.
Retirar los ajustes al incorporar los textos correspondientes. Los artículos evolucionan por separado.

### Revisión del índice del 21 de diciembre de 2026

El capítulo 16 se titula *Luz a lo lejos*. La distinción entre los desconocidos
conocidos y los desconocidos desconocidos se desarrolla en ese capítulo y se
retoma en el 22, *Deus ex machina*.

### Revisión del 18 de diciembre de 2026

- **Prólogo.** JJ lo da por cerrado salvo correcciones. Conserva «¿Por qué
  feliz?» y la discusión sobre la tecnooligarquía y la libertad de decisión.
- **Capítulo 1.** JJ mantiene deliberadamente «y realizar el descubrimiento»
  en el pasaje sobre la doble beta sin neutrinos.
- **Capítulo 2.** Se mantiene el cierre sobre el control del acceso a la Web.
  La apelación al lector y el negocio de Tom Sawyer forman parte de la voz
  del narrador. Se descartó añadir un regreso autobiográfico por simetría
  con el capítulo 1.
- **Capítulo 21.** JJ quiere mantener la ambigüedad del narrador. Se conservan
  «lo más grave» y «También es grave». JJ deja tal como está el pasaje de
  los Nuevos Humanistas, incluidas las dos formulaciones sobre la capacidad creadora.

**Único pendiente de esta revisión.** JJ se ocupa de documentar la estimación
del coste computacional atribuido a OpenAI en el capítulo 1. Distinguir el
equivalente a tarifas comerciales del gasto interno.

## Artículos para Jot Down

| Título actual | Fuente autónoma |
| --- | --- |
| Un mundo feliz | [OtroMundoFeliz.tex](articulos/OtroMundoFeliz.tex) |
| El fin de la ciencia I. La tragedia de los *commons* | [ElFinDeLaCienciaI.tex](articulos/ElFinDeLaCienciaI.tex) |
| El fin de la ciencia II. La génesis de una oligarquía | [ElFinDeLaCienciaII.tex](articulos/ElFinDeLaCienciaII.tex) |

Los artículos conservan sus preámbulos y numeración. JJ decide y realiza a mano
cualquier traslado entre las dos ediciones. Los PDF están junto a sus fuentes.
Los Word de `docx/` pueden ir por detrás del texto durante las revisiones.
Regenerar el correspondiente al cerrar cada artículo.

## Compilación

En TeXShop, abrir el libro, el plan o el artículo y compilar con pdfLaTeX.
Repetir hasta que el índice y las referencias estén al día. Los capítulos llevan
`% !TEX root = ../MundoFeliz.tex`. Para añadir uno, elegir un nombre temático en
`libro/src/` y situar su `\input{src/nombre}` en el maestro.

Desde `JD/FinDeLaCiencia/`, con Make, latexmk y pdfLaTeX disponibles, se pueden
usar los siguientes comandos. Pandoc solo hace falta para generar Word.

| Comando | Resultado |
| --- | --- |
| `make libro` | Libro con índice público y biografía |
| `make plan` | Plan privado |
| `make libro plan` | Ambos documentos |
| `make articulos/OtroMundoFeliz.pdf` | Compilación de un artículo en revisión |
| `make docx/OtroMundoFeliz.docx` | Word de ese artículo |
| `make articulos` / `make docx` | Todos los artículos en PDF o en Word |
| `make all` | Todos los anteriores, incluido Word |
| `make clean` | Elimina los auxiliares de Make en build/libro, build/articulos, build/docx y build/plan |

Make actualiza los resultados pendientes. Para forzar la recompilación de los dos
documentos, usar `make -B libro plan`. No se envía ningún documento.

## Contexto y materiales

Los seis artículos del capítulo 18 están en [papers](papers/), enlazados desde el plan privado.

El ensayo estudia la posibilidad de que la IA produzca grandes avances mientras
la concentración de los medios de investigación reduce la libertad de elegir
qué investigar. Hay dos cuestiones distintas. ¿Podrían las máquinas mantener
el progreso científico por sí solas? Si pudieran, ¿qué perderíamos al renunciar
a comprender el mundo? La parábola explora esas preguntas.

- [Fuentes y referencias](notas/fuentes-y-referencias.md). Documentación por capítulos.
- [Gofman y Jin, *Artificial Intelligence, Education, and Entrepreneurship*](papers/Gofman-Jin-Artificial-Intelligence-Education-and-Entrepreneurship-2022.pdf).
  Versión de los autores de 2022 del [artículo publicado en 2024](https://doi.org/10.1111/jofi.13302).
  Material para el capítulo 20 sobre contratación de profesores por la industria
  y efectos en sus estudiantes.
- [Materiales narrativos](notas/materiales-narrativos.md). Escenas, alternativas de ficción y propuestas para el cierre.
- [Agotamiento del conocimiento](notas/conversaciones/agotamiento-del-conocimiento.tex). Conversación íntegra entre JJ y GPT.
- [Escribir es comprender](notas/conversaciones/2026-12-29-escribir-es-comprender.md) · 29 de diciembre de 2026. Capítulo 22. Escritura, debate y autoría.
- [Cómo se fabricó la inocentada de Yanini](notas/conversaciones/2026-12-29-yanini.md) · 29 de diciembre de 2026. Posible artículo independiente o material para el libro.
- [Silver y colaboradores, AlphaZero (2017)](papers/Silver-et-al-AlphaZero-2017.pdf). Posible capítulo o apéndice sobre el ajedrez, anotado en el capítulo 22 del plan privado. Incluye diez partidas contra Stockfish.
- [AlphaZero y los desconocidos desconocidos](notas/conversaciones/2026-12-29-alphazero.md) · 29 de diciembre de 2026. Capítulos 16 y 22. ¿Qué puede representar un modelo si le faltan los conceptos en el lenguaje de entrenamiento?
- [Claude Conjectures](notas/conversaciones/2026-12-22-claude-conjectures.md) · 22 de diciembre de 2026. Quién propone las preguntas, quién paga y qué regiones del espacio de fases quedan sin explorar.
- [Voyager](notas/conversaciones/2026-12-22-voyager.md) · 22 de diciembre de 2026. La ventaja de llegar antes y la paradoja del poder del ciudadano frente al oligopolio.
- [Las matemáticas después de la IA](notas/conversaciones/2026-12-22-matematicas.md) · 22 de diciembre de 2026. Capítulos 23 y 24, *Selva oscura* y *El fin de las matemáticas (?)*.
- [La nube y el precio del regalo](notas/conversaciones/2026-12-22-la-nube.md) · 22 de diciembre de 2026. Capítulo 8, *Un paseo con Mefistófeles*. Inversión, costes ecológicos, usos alternativos y trabajo humano.
- [Geopolítica](notas/organizacion-geopolitica.md). Tablas y supuestos de la ficción.
- [Tecno-superstición](notas/tecno-supersticion.md) y [Nuevos Humanistas](notas/conversaciones/nuevos-humanistas.md).
  Hipótesis débil y fuerte, carga de la prueba y valor de la ciencia humana.
- [JJ y GPT](notas/conversaciones/jj-y-gpt.tex) y [conversaciones](notas/conversaciones/GPT-JJ-conversacione.tex).
  Experimento de escritura y discusión sobre autoría. Conservar las transcripciones.
- [Antiguo borrador III](borradores/ElFinDeLaCienciaIII-borrador.tex). Material sobre
  financiación, dependencia y respuesta política. La numeración pertenece al plan inicial.
- [Versión inicial](archivo/ElFinDeLaCiencia.tex). Antecedente del proyecto.
  Los nuevos borradores del asistente se guardan en `borradores/` salvo indicación de JJ.
