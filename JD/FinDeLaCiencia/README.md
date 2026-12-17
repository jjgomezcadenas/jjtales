# Un mundo feliz

*Inteligencia artificial, oligarquías tecnológicas y el fin de la ciencia*<br>
Juan José Gómez Cadenas · Ensayo en preparación

## Documentos para el agente editorial

La propuesta se acompaña de los tres capítulos del manuscrito. Son dos documentos
independientes en `libro/`. El nombre del directorio del proyecto y el de algunos
ficheros conservan el título de trabajo *El fin de la ciencia*.

| Documento | Fuente | PDF |
| --- | --- | --- |
| Propuesta, CV e índice provisional | [ElFinDeLaCiencia-propuesta.tex](libro/ElFinDeLaCiencia-propuesta.tex) | [Propuesta](libro/ElFinDeLaCiencia-propuesta.pdf) |
| Manuscrito con portada e índice | [MundoFeliz.tex](libro/MundoFeliz.tex) | [Libro](libro/MundoFeliz.pdf) |

## Para retomar el trabajo

Leer [AGENTS.md](AGENTS.md) y consultar `git status --short`. La versión de JJ
puede ser más reciente que el último commit. Comprobar qué documento está
revisando antes de editarlo. Durante las revisiones basta con comprobar que compila.

**Estado a 17 de diciembre de 2026.** La propuesta recoge dieciséis capítulos
provisionales. El maestro incluye los tres siguientes, por este orden.

| Capítulo | Fuente en el libro |
| --- | --- |
| I. Otro mundo feliz | [otro-mundo-feliz.tex](libro/src/otro-mundo-feliz.tex) |
| II. La tragedia de los *commons* | [la-tragedia-de-los-commons.tex](libro/src/la-tragedia-de-los-commons.tex) |
| III. La génesis de una oligarquía | [la-genesis-de-una-oligarquia.tex](libro/src/la-genesis-de-una-oligarquia.tex) |

**Decisiones pendientes de JJ.** La propuesta llama al primer capítulo *Un mundo
feliz*. El manuscrito conserva *Otro mundo feliz* y una versión anterior de la
parábola, fechada en 2127. El artículo ha evolucionado por separado e incorpora
a los Nuevos Humanistas. Antes de preparar un envío, consultar a JJ si desea
cambiar el título o la versión del capítulo I. No trasladar texto automáticamente.
El antiguo PDF `libro/ElFinDeLaCiencia.pdf` corresponde al maestro anterior.
El PDF vigente es `libro/MundoFeliz.pdf`.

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

En TeXShop, abrir el maestro, la propuesta o el artículo y compilar con pdfLaTeX.
Repetir hasta que el índice y las referencias estén al día. Los capítulos llevan
`% !TEX root = ../MundoFeliz.tex`. Para añadir uno, elegir un nombre temático en
`libro/src/` y situar su `\include{src/nombre}` en el maestro.

Desde `JD/FinDeLaCiencia/`, con Make, latexmk y pdfLaTeX disponibles, se pueden
usar los siguientes comandos. Pandoc solo hace falta para generar Word.

| Comando | Resultado |
| --- | --- |
| `make propuesta` | Propuesta editorial en PDF |
| `make libro` | Manuscrito en PDF |
| `make editorial` | Los dos PDF anteriores, por separado |
| `make articulos/OtroMundoFeliz.pdf` | Compilación de un artículo en revisión |
| `make docx/OtroMundoFeliz.docx` | Word de ese artículo |
| `make articulos` / `make docx` | Todos los artículos en PDF o en Word |
| `make plan` | Esquema histórico en PDF |
| `make all` | Todos los anteriores, incluido Word |
| `make clean` | Elimina los auxiliares de Make en build/libro, build/articulos, build/docx y build/plan |

Make actualiza los resultados pendientes. Para forzar la recompilación de ambos
documentos editoriales, usar `make -B editorial`. No se envía ningún documento.

## Contexto y materiales

El ensayo estudia la posibilidad de que la IA produzca grandes avances mientras
la concentración de los medios de investigación reduce la libertad de elegir
qué investigar. Hay dos cuestiones distintas. ¿Podrían las máquinas mantener
el progreso científico por sí solas? Si pudieran, ¿qué perderíamos al renunciar
a comprender el mundo? La parábola explora esas preguntas.

- [Plan original](plan/ElFinDeLaCiencia-esquema.tex). Siete entregas, con documentación
  y desarrollos aprovechables. Su numeración es anterior al índice editorial.
- [Geopolítica](notas/organizacion-geopolitica.md). Tablas y supuestos de la ficción.
- [Tecno-superstición](notas/tecno-supersticion.md) y [Nuevos Humanistas](notas/conversaciones/nuevos-humanistas.md).
  Hipótesis débil y fuerte, carga de la prueba y valor de la ciencia humana.
- [JJ y GPT](notas/conversaciones/jj-y-gpt.tex) y [conversaciones](notas/conversaciones/GPT-JJ-conversacione.tex).
  Experimento de escritura y discusión sobre autoría. Conservar las transcripciones.
- [Antiguo borrador III](borradores/ElFinDeLaCienciaIII-borrador.tex). Material sobre
  financiación, dependencia y respuesta política. La numeración pertenece al plan inicial.
- [Versión inicial](archivo/ElFinDeLaCiencia.tex). Antecedente del proyecto.
  Los nuevos borradores del asistente se guardan en `borradores/` salvo indicación de JJ.
