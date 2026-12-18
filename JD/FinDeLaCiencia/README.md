# Un mundo feliz

*Inteligencia artificial, oligarquías tecnológicas y el fin de la ciencia*<br>
Juan José Gómez Cadenas · Ensayo en preparación

## Plan vigente y selección para el agente

- [Índice público](libro/indice-comentado.tex) · [PDF](libro/indice-publico.pdf).
  Sinopsis para el agente. En TeXShop se compila con [indice-publico.tex](libro/indice-publico.tex).
  El maestro incluye el texto con `\include{indice-comentado}`.
- [Índice privado](plan/indice.tex) · [PDF](plan/indice.pdf).
  Cuaderno de trabajo. Anotar aquí las ideas acordadas, las objeciones, las
  fuentes y las cuestiones pendientes de cada capítulo. No enviar.

El prólogo
[Aladino y las máquinas maravillosas](libro/src/feliz2.tex) precede a tres partes
(capítulos 1 a 9, 10 a 18 y 19 a 21) y al epílogo *¡A las barricadas!*.
La tercera parte se titula *Recetas para la revolución*.
La parábola *Un mundo feliz* abre la segunda parte.

El manuscrito sirve también de selección para el agente. Reúne portada, prólogo, índice comentado,
capítulos 1, 2 y 10 identificados por partes y, al final, la biografía del autor. Se conserva la
propuesta anterior con su índice y el CV, por si el agente la solicita.

| Documento | Fuente | PDF |
| --- | --- | --- |
| Propuesta anterior, CV e índice anterior | [ElFinDeLaCiencia-propuesta.tex](libro/ElFinDeLaCiencia-propuesta.tex) | [Propuesta](libro/ElFinDeLaCiencia-propuesta.pdf) |
| Manuscrito y selección para el agente | [MundoFeliz.tex](libro/MundoFeliz.tex) | [Libro](libro/MundoFeliz.pdf) |

## Para retomar el trabajo

Leer [AGENTS.md](AGENTS.md) y consultar `git status --short`. La versión de JJ
puede ser más reciente que el último commit. Comprobar qué documento está
revisando antes de editarlo. Durante las revisiones basta con comprobar que compila.

**Maestro único.** Abrir `libro/MundoFeliz.tex` en TeXShop. Los textos están en `libro/src/`.

| Texto | Fuente en el libro |
| --- | --- |
| Prólogo. Aladino y las máquinas maravillosas | [feliz2.tex](libro/src/feliz2.tex) |
| I · 1. La tragedia de los *commons* | [la-tragedia-de-los-commons.tex](libro/src/la-tragedia-de-los-commons.tex) |
| I · 2. La génesis de una oligarquía | [la-genesis-de-una-oligarquia.tex](libro/src/la-genesis-de-una-oligarquia.tex) |
| II · 10. Un mundo feliz | [otro-mundo-feliz.tex](libro/src/otro-mundo-feliz.tex) |

El salto de 2 a 10 es deliberado. El maestro fija el contador de capítulos
en 9 antes de la parábola. Al completar la primera parte, retirar ese ajuste del
manuscrito. Los artículos evolucionan por separado.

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
`libro/src/` y situar su `\input{src/nombre}` en el maestro.

Desde `JD/FinDeLaCiencia/`, con Make, latexmk y pdfLaTeX disponibles, se pueden
usar los siguientes comandos. Pandoc solo hace falta para generar Word.

| Comando | Resultado |
| --- | --- |
| `make propuesta` | Propuesta anterior en PDF |
| `make libro` | Manuscrito en PDF |
| `make editorial` | Manuscrito y propuesta anterior por separado |
| `make articulos/OtroMundoFeliz.pdf` | Compilación de un artículo en revisión |
| `make docx/OtroMundoFeliz.docx` | Word de ese artículo |
| `make articulos` / `make docx` | Todos los artículos en PDF o en Word |
| `make plan` | Índice privado en PDF |
| `make indices` | Ambos índices en PDF, por separado |
| `make all` | Todos los anteriores, incluido Word |
| `make clean` | Elimina los auxiliares de Make en build/libro, build/articulos, build/docx y build/plan |

Make actualiza los resultados pendientes. Para forzar la recompilación de los dos
documentos editoriales, usar `make -B editorial`. No se envía ningún documento.

## Contexto y materiales

El ensayo estudia la posibilidad de que la IA produzca grandes avances mientras
la concentración de los medios de investigación reduce la libertad de elegir
qué investigar. Hay dos cuestiones distintas. ¿Podrían las máquinas mantener
el progreso científico por sí solas? Si pudieran, ¿qué perderíamos al renunciar
a comprender el mundo? La parábola explora esas preguntas.

- [Fuentes y referencias](notas/fuentes-y-referencias.md). Documentación por capítulos.
- [Materiales narrativos](notas/materiales-narrativos.md). Escenas, alternativas de ficción y propuestas para el cierre.
- [Agotamiento del conocimiento](notas/conversaciones/agotamiento-del-conocimiento.tex). Conversación íntegra entre JJ y GPT.
- [Geopolítica](notas/organizacion-geopolitica.md). Tablas y supuestos de la ficción.
- [Tecno-superstición](notas/tecno-supersticion.md) y [Nuevos Humanistas](notas/conversaciones/nuevos-humanistas.md).
  Hipótesis débil y fuerte, carga de la prueba y valor de la ciencia humana.
- [JJ y GPT](notas/conversaciones/jj-y-gpt.tex) y [conversaciones](notas/conversaciones/GPT-JJ-conversacione.tex).
  Experimento de escritura y discusión sobre autoría. Conservar las transcripciones.
- [Antiguo borrador III](borradores/ElFinDeLaCienciaIII-borrador.tex). Material sobre
  financiación, dependencia y respuesta política. La numeración pertenece al plan inicial.
- [Versión inicial](archivo/ElFinDeLaCiencia.tex). Antecedente del proyecto.
  Los nuevos borradores del asistente se guardan en `borradores/` salvo indicación de JJ.
