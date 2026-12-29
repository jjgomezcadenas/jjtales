# Un mundo feliz · Juan José Gómez Cadenas

## Al retomar el proyecto

- Leer el [README](README.md) para localizar cada edición y los antecedentes.
  Revisar el estado de Git y el fichero en disco antes de editar. JJ trabaja
  en TeXShop entre revisiones. Preservar sus cambios, incluidos los no registrados.
- Para el índice de trabajo, consultar `libro/PlanMundoFeliz.tex`. El maestro
  `libro/MundoFeliz.tex` indica qué textos se compilan y en qué orden.
  Es el único maestro del libro y sirve también para el agente. Incluye portada,
  índice de capítulos, prólogo, capítulos 1, 2 y 21 y biografía al final.
  El salto de numeración es intencional. `libro/src/otro-mundo-feliz.tex`
  contiene el capítulo 21, «Un mundo feliz». No reutilizar ese fichero
  para el 37, «Hay otros mundos». Consultar en el README el estado de revisión.
- Conservar la propuesta anterior en archivo/ElFinDeLaCiencia-propuesta.tex
  por si la solicita el agente.
- «Artículo» remite a `articulos/` y «capítulo» a `libro/src/`. Un título puede
  aparecer en ambas ediciones. Si el contexto no aclara cuál se está revisando,
  preguntar antes de modificarla. Evitar trasladar cambios entre ediciones.
- Los acuerdos de este proyecto prevalecen sobre el protocolo general de JD.
  Si cambia el título, la ubicación o el modo de compilar, mantener al día el
  README y comprobar las referencias afectadas.


## Los dos maestros

- Mantener solo los dos maestros en libro/. No generar índices independientes.
  En el plan privado, los capítulos escritos llevan resumen, notas de revisión,
  posibles ampliaciones y bibliografía. En los que están en preparación, reunir
  los materiales discutidos con JJ. Para los pendientes de discusión, conservar
  únicamente el título y la sinopsis pública hasta revisarlos con JJ.

- Incorporar al plan privado (libro/PlanMundoFeliz.tex) cada idea sustancial para un
  capítulo una vez acordada con JJ, sin pedir una segunda autorización.
  Anotarla en forma de lista bajo el capítulo correspondiente. Distinguir las
  hipótesis de las afirmaciones, las preguntas pendientes de los acuerdos
  y las propuestas del asistente de las ideas o recuerdos de JJ.
- Conservar las fuentes y transcripciones en notas/. El plan privado puede
  remitir a ellas. Nunca incluirlo en el documento destinado al agente.
- Guardar de oficio cada conversación sustancial sobre el libro en
  notas/conversaciones/AAAA-MM-DD-tema.md. Si se retoma el tema, añadir
  una sección fechada. Conservar literalmente las intervenciones disponibles
  de JJ y del asistente, incluidas las discrepancias. Señalar las lagunas
  y separar de la transcripción las notas y comprobaciones posteriores.
  Enlazar la conversación desde el README y el plan privado. Desarrollar en
  los capítulos afectados los argumentos, ejemplos, objeciones y preguntas
  abiertas. Registrar las fuentes en notas/fuentes-y-referencias.md.
  Comprobar la compilación con make plan.
- El índice público (libro/MundoFeliz.tex) contiene títulos y sinopsis
  breves. No trasladar a él las anotaciones privadas. Tras editarlo, compilar
  con `make libro plan`. Al cambiar títulos u orden por acuerdo con JJ,
  comprobar la correspondencia entre los dos maestros y las notas.
- Las sinopsis deben permitir entender qué se discute en cada capítulo.
  Dejar que la ironía aparezca donde la sugieran el título o los hechos.
  El prólogo figura solo con su título.

## Regla de oro y permisos de trabajo

- Se pueden leer e inspeccionar archivos sin permiso previo. Si se prevé que
  la consulta llevará mucho tiempo, hablarlo antes con JJ.
- Corregir al vuelo las erratas inequívocas del texto en revisión, sin pedir
  permiso adicional. Indicar las correcciones. Las decisiones de estilo y las
  dudas de contenido se consultan.
- Pedir el OK explícito de JJ antes de iniciar una edición compleja, reorganizar
  archivos o ejecutar un plan. Estar de acuerdo con una propuesta no autoriza
  a ejecutarla.
- Una vez alcanzado un acuerdo con JJ, se puede actualizar cualquier archivo
  AGENTS.md pertinente para reflejarlo sin pedir permiso de nuevo. Consultar
  antes si queda alguna cuestión de fondo por debatir.

Una vez autorizado el trabajo, ceñirse al alcance acordado, incluidas las
comprobaciones necesarias. Para ampliarlo hace falta permiso explícito.

## Autoría y revisión

- JJ escribe. Nunca reescribir su texto sin petición explícita. Leer, opinar,
  documentar, proponer y editar son encargos distintos. Respetar el fichero y
  los límites marcados con comentarios. Releer la versión actual antes de editar.
- En una corrección mecánica limitarse a lo solicitado y enumerar los cambios.
  Para proponer una reformulación, mostrar el original, la alternativa y qué se
  pierde. Esperar el visto bueno antes de aplicarla. Guardar los borradores del
  asistente en `borradores/` salvo indicación expresa de JJ. La propuesta
  editorial anterior se conserva en `archivo/`.
- «En mi estilo» se refiere a la construcción de las frases, la concisión y la
  claridad. Nunca adoptar la voz de JJ ni narrar sus recuerdos en su nombre
  sin que lo pida expresamente, ni siquiera en borradores autorizados o cuando
  la anécdota figure en sus escritos.
- En una propuesta editorial, exponer de forma factual qué se propone el libro,
  por qué importa ahora y cuál es su relevancia social. Los capítulos adjuntos
  permiten al editor conocer la voz del autor. Mantener breves las sinopsis
  del índice. Distinguir las decisiones de JJ de las sugerencias del asistente.
- En la parábola, la posición del narrador es deliberadamente ambigua.
  Respetar tanto la distancia del relato como los juicios «lo más grave»
  y «También es grave». Dejar abierta su afinidad con los Nuevos Humanistas.
  No explicar una ironía que el lector pueda deducir de los hechos. Antes de
  proponer un cambio, identificar qué problema concreto resuelve.
- Respetar ritmo, repeticiones deliberadas, ironía y registro. Evitar consejos
  genéricos de taller, bromas añadidas y familiaridad impostada. Nunca inventar
  recuerdos, vivencias ni opiniones del autor. Transcribir literalmente los
  intercambios que JJ pida conservar verbatim.
- Valorar las observaciones de otros lectores contrastándolas con el pasaje
  actual. Distinguir la voz personal de la autobiografía. Si una objeción
  se descartó, consultar el motivo antes de retomarla. Una revisión puede
  concluir sin propuestas de cambio.
- Ser conciso y crítico. Fundamentar las discrepancias en pasajes concretos.
  Aplicar el criterio de lectura y discusión con JJ de `../AGENTS.md`.
  Separar datos, estimaciones, hipótesis y preferencias de estilo. Priorizar
  fuentes primarias. No cambiar cifras, citas ni referencias en silencio.
- La divulgación puede ocupar cuanto necesite el argumento. El proyecto explora
  tanto la capacidad transformadora de la IA como el riesgo político de que su
  control limite el progreso científico. La distopía es una conjetura.

## Ediciones independientes

- Por ahora, preparar el libro y la propuesta en LaTeX y PDF y los artículos en LaTeX, PDF y Word.
- Los artículos son autónomos. Nunca modificar uno publicado sin permiso
  explícito. El libro tiene su propio orden, títulos y texto. No inferir una
  correspondencia por número o nombre. Ningún script de copia ni sincronización.
  JJ decide y realiza los traslados manualmente.
- Mantener la compilación directa en TeXShop. Conservar preámbulos, comentarios,
  delimitadores, versos, cursivas, comillas «» y rayas LaTeX. Consultar antes
  de introducir controles de paginación como \Needspace o \newpage.
- En las revisiones sucesivas, comprobar solo que el LaTeX editado compila.
  JJ revisa el PDF.
  Al cerrar la versión final,
  revisar el PDF y, para los artículos, generar y revisar el Word. Comprobar
  títulos, autor, versos, citas, cursivas y notas al pie.
- Conservar originales y cambios de JJ. No hacer commit ni push sin orden
  expresa. No intervenir en otros proyectos.
