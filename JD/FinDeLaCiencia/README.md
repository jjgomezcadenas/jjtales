# El fin de la ciencia · Juan José Gómez Cadenas

## Escribir en TeXShop

Abrir cada artículo directamente en `articulos/`. Para el libro, abrir
`libro/ElFinDeLaCiencia.tex`. Cada capítulo de `libro/src/` apunta al maestro
con la directiva `% !TEX root`. Compilar con pdfLaTeX y repetir hasta que
el índice y las referencias estén actualizados.

El libro parte de los cuerpos de las dos primeras entregas. Desde esa primera
copia, las dos ediciones evolucionan por separado. JJ decide cuándo trasladar
texto a mano. Para añadir un capítulo, elegir un nombre temático e insertar
su `\include{src/nombre}` en el lugar deseado del maestro. Para añadir un
artículo basta con guardar su documento autónomo en `articulos/`.

## Generar documentos desde este directorio

Con Make, latexmk, pdfLaTeX y Pandoc instalados, ejecutar según convenga.

| Comando | Resultado |
| --- | --- |
| `make libro` | PDF del libro junto al maestro |
| `make articulos` | PDF junto a cada artículo |
| `make docx` | Documentos Word de los artículos en docx/ |
| `make docx/ElFinDeLaCienciaII.docx` | Solo el Word de la segunda entrega |
| `make plan` | PDF del esquema en plan/ |
| `make all` | Todos los anteriores |
| `make clean` | Elimina solo los temporales de Make |

Make actualiza los documentos pendientes. TeXShop puede dejar auxiliares
junto a los originales. Git los ignora.

## Material de trabajo

- `plan/` contiene el esquema abierto de la serie y del posible libro.
- `notas/conversaciones/` conserva los diálogos con GPT.
- `borradores/` incluye el antiguo borrador III con material para V y VII.
- `archivo/` conserva la versión inicial titulada «¡A las barricadas!».
- `AGENTS.md` recoge las instrucciones de colaboración.
