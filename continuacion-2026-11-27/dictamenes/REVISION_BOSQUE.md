# Revisión del bosque y del haz ponderados

Revisé el enunciado y las construcciones de las rectas colgantes.
Las incidencias exigidas determinan los grupos de contracción descritos.
El núcleo inicial tiene rango tres. Cada adjunción conserva ese rango.

En el primer injerto, la primera capa agregada tiene todas sus partes unitarias.
Su escalera contiene el triángulo de grado hasta W−2.
La pared previa tiene grado hasta W−3 y cabe entera.

Consideremos una adjunción posterior.
En el primer paso inverso, todos los grupos son puntos antiguos individuales.
Ordenamos primero el antiguo centro. Después refinamos sucesivamente sus grupos exteriores.
Si c era un corte antiguo, c+a es un corte nuevo.
Aquí a es el peso del antiguo centro.
El corte sigue siendo interno porque queda al menos el último grupo.

Dentro de la rama, sólo un grupo aumenta por el peso del centro anterior.
Los cortes previos conservan su valor o aumentan exactamente ese peso.
Ambos casos satisfacen la ventana requerida.
Las esquinas de la escalera superior quedan dominadas en todas las etapas.
El pegado conserva divisores, grados maximales y los coeficientes ponderados.

En el haz, comprobé también las transiciones entre ramas.
La nueva parte inicial agrupa el ancla con la rama restante.
Omitimos el nuevo centro. Su peso traslada cada nuevo corte hasta uno anterior.
La etapa final tiene eliminación colineal y produce directamente un prisma puro.
Esto justifica la construcción aun cuando el ancla también tiene peso arbitrario.

## Cómputo independiente

El código reconstruye cada núcleo pequeño buscando exhaustivamente un ideal por sus maximales.
Así comienza con un certificado distinto del usado por el autor.
Agrega dos ramas por núcleo, con anclas elegidas entre todos los puntos anteriores.
Comprueba cada ventana de cortes y enumera los monomios resultantes.
Al final calcula independencias del dual mediante los soportes de los complementos.
Verifica el vector h, la divisibilidad y cada grado maximal.

Se verificaron 55 bosques, con 110 ramas y 216 puntos adjuntos.
En total se enumeraron 27.526 monomios.
El programa y su registro se llaman revision_bosque.py y revision_bosque.log.
La validación es de otra instancia de IA.
