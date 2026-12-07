# Protocolo de los agentes en segundo plano: progreso reanudable

Todo agente que trabaja en segundo plano en este proyecto (apuntes, diapositivas, revisión, respuestas, ejercicios)
sigue este protocolo, para poder detenerlo cuando se agotan los tokens y continuarlo después exactamente desde donde
quedó, sin repetir trabajo.

## Archivo de progreso

- Ruta: la que indica la consigna del agente, en la carpeta personal de notas de agentes, fuera del repositorio, con
  el nombre `<AAAA-MM-DD>-<paso>-<capNN>.md`. Nunca en el scratchpad ni en una ruta del proyecto.
- **Al empezar:** leerlo. Si existe, continuar desde el primer paso que no esté marcado como hecho; nunca rehacer un
  paso hecho. Revisar además el estado real de los archivos de salida (pueden tener trabajo posterior a la última
  anotación) antes de seguir.
- **Antes del primer paso:** escribir el objetivo, las restricciones de la consigna y los pasos como lista de
  verificación (`- [ ]`).
- **Después de cada paso, antes de empezar el siguiente:** marcarlo hecho (`- [x]`) y anotar lo que encontró o cambió:
  rutas, comandos y su resultado, decisiones, dudas abiertas. El archivo solo debe alcanzar para continuar.
- **Siempre** termina con una línea `Next:` que nombra la acción siguiente exacta, y con `Done` al terminar.

## Pasos cortos y salida guardada a medida que avanza

- Ningún paso dura más de unos 10 minutos de trabajo. Las tareas largas se dividen en pasos por unidad: una sección
  del libro, un grupo de 10 problemas, un ejemplo, una figura.
- La salida se escribe en disco a medida que avanza, no al final: el archivo de apuntes o el mazo crece sección por
  sección, y el módulo de soluciones, problema por problema. Después de cada unidad escrita se anota en el progreso
  hasta dónde llega (por ejemplo «apuntes: secciones 2.1–2.4 escritas; sigue 2.5»).
- Los cálculos auxiliares (scripts de verificación, recortes de prueba) se guardan en la carpeta de borrador propia y
  se anotan sus rutas en el progreso, para reusarlos al reanudar.

## Reanudar

Quien orquesta detiene al agente (TaskStop) y lanza uno nuevo con la misma consigna más la línea
«continuar desde `<archivo de progreso>`». El nuevo agente lee el archivo, comprueba los archivos de salida y sigue
desde la línea `Next:`.
