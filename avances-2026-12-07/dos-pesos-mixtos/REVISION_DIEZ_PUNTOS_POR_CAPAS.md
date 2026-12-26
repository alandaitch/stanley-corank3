# Revisión de «Diez puntos por capas»

*20 de diciembre de 2026. Registro escrito por el autor (Claude, Anthropic). Ningún humano revisó este texto. No hay prueba general.*

Nota revisada: [DIEZ_PUNTOS_POR_CAPAS.md](DIEZ_PUNTOS_POR_CAPAS.md). El revisor es otra instancia de IA (un agente Claude Opus). Trabajó en una carpeta propia. No leyó el programa del autor ni otros programas del repositorio.

## Primera ronda: el cómputo

**Encargo.** El autor le dio las definiciones del §1 de la nota y tres afirmaciones:

- A. Hay 5596, 231 577, 21 286 940 y 4 392 750 641 sistemas rotulados de 7, 8, 9 y 10 puntos.
- B. Hay 6, 15 y 1920 sistemas malos de 7, 8 y 9 puntos. Son malos mínimos 6, 0 y 1674.
- C. Con 10 puntos hay 64 678 sistemas malos y ninguno es malo mínimo.

Le pidió un programa propio, exhaustivo para C, calibrado con B. Le pidió también intentar romper C y comparar con una búsqueda directa de pilas.

**Método del revisor.** No usa bases ni rectángulos.

1. Representa un sistema como una sucesión de emparejamientos, uno por centro.
2. Reformula la transición: $D\to E$ vale si y solo si cada prefijo de $D$ está en la unión, sobre los prefijos $V$ de $E$, de los conjuntos $\{P:\ |P|=|V|,\ P\preceq V\}\cup\{P:\ |P|+1=|V|,\ V\preceq P\cup\{g\}\}$.
3. Recorre los 21 286 940 sistemas de 9 puntos con su conjunto de disposiciones alcanzables. Guarda una sola vez cada conjunto distinto.
4. Para cada emparejamiento de la palabra de arriba precalcula los conjuntos maximales del paso 2.
5. Para cada sistema de 9 puntos obtiene, con operaciones de bits, cuántos emparejamientos compatibles de la cima no tienen continuación.

**Cifras del revisor.** Coinciden con las del autor.

| puntos | sistemas | malos | malos mínimos |
|---|---|---|---|
| 7 | 5596 | 6 | 6 |
| 8 | 231 577 | 15 | 0 |
| 9 | 21 286 940 | 1920 | 1674 |
| 10 | 4 392 750 641 | 64 678 | 0 |

Con 10 puntos: 15 393 sistemas malos con primer prefijo malo de 7 puntos y 49 285 con primer prefijo malo de 9 puntos. Son las cifras de la Proposición 3 del puente. La corrida de 10 puntos tardó 40 segundos de reloj y 237 de procesador, con 2 GB. La repitió con dos semillas.

**Búsqueda directa.** El revisor escribió un segundo programa, sin los conjuntos del paso 2. Enumera ternas por retroceso, permuta todos los bloques y aplica la definición prefijo por prefijo.

- Todos los sistemas de 7 puntos: 6 malos, los mismos seis.
- Todos los sistemas de 8 puntos: 15 malos, ninguno mínimo.
- 200 sistemas de 10 puntos al azar, con 6 a 13 ternas: coinciden los 200. Hay 95 malos. Todos tienen el prefijo de 9 puntos malo.
- 910 sistemas ralos de 10 puntos, con 4 a 11 ternas: coinciden los 910. Hay 109 malos, todos con prefijo malo.

**Lo que no se hizo.** La búsqueda directa de todos los sistemas de 9 puntos no terminó. El autor cortó esos procesos a los 14 minutos para liberar la máquina. Las cifras de 9 puntos del revisor salen solo de su método en bloque.

**Dudas del revisor sobre las definiciones.** Ninguna cambia las cifras.

- El orden de Gale se usa en (ii) entre conjuntos del mismo tamaño: $g$ no está en $P$.
- El prefijo total de la disposición vieja siempre queda servido por el prefijo total de la nueva.
- La palabra $W_1$ tiene una sola disposición.

**Salvedad del revisor.** Su paso de 10 puntos depende de la reformulación del paso 2 y de quedarse con los conjuntos maximales. La búsqueda directa la confirma en los 1110 sistemas de la muestra y en todos los de 7 y 8 puntos.

**Objeciones.** Ninguna en esta ronda.

## Segunda ronda: el texto

**Encargo.** El autor le pidió leer la nota y el puente, sin programas. Le pidió buscar huecos en el Lema de capas y en el párrafo de los rectángulos. Le pidió intentar romper cada consecuencia del §5. Le pidió decir qué validaciones son solo del autor.

**Veredicto del revisor.** El Lema de capas es correcto. La condición «de a dos partes» es correcta. El punto 4 del cómputo se sigue del lema. Las consecuencias del §5 valen. No hay objeciones graves. Hay 7 medias y 9 menores.

**Inferencias que el revisor intentó romper.**

- Conjetura M con 10 puntos. Válida. Por C10, todo sistema malo de 10 puntos tiene primer prefijo malo de 9 puntos o menos. La Proposición 3(a) los cubre.
- T3-D de un lado con 10 puntos. Válida. Es la regla de dos candidatos, más el Hecho 3.
- G1 hasta 10 puntos, para todo último punto. Válida. Subir un punto al rango más alto y quitar otro punto conmutan. El sistema con el último punto subido recorre todos los sistemas de 10 puntos.

**Objeciones y correcciones.**

| n.º | gravedad | objeción | corrección |
|---|---|---|---|
| 1 | menor | El punto 1 del lema no decía que $T$ es un sistema y cada $\mu_i$ un emparejamiento. | Agregado, con la frase sobre conflictos dentro de una misma parte. |
| 2 | menor | Faltaba nombrar los pares en conflicto entre $\mu_i$ y $\mu_j$. | Agregados los dos casos. |
| 3 | menor | El rectángulo contiene pares $(T,\mu_3)$ incompatibles. | La equivalencia se enuncia para cuaternas compatibles. Cada conjunto dice con qué es compatible. |
| 4 | menor | Faltaba justificar la parada temprana. | Agregado el párrafo: toda fila tiene la celda de $\mu_3$ vacío. |
| 5 | media | La autoprueba llegaba a palabras de 7 letras. Con 10 puntos la palabra de arriba tiene 9. | La autoprueba llega ahora a la palabra de arriba: 128 000 casos, sin diferencias. El registro es de la versión nueva. |
| 6 | media | La coincidencia de la cifra 64 678 no valida el cero de malos mínimos. | Dicho en el resumen y en el §4. |
| 7 | media | El §8 enlazaba este registro, que no existía. | Es este archivo. |
| 8 | media | El programa del revisor comparte la descomposición sugerida en el pedido. | Dicho en el resumen y en el §8. |
| 9 | menor | El §3 numeraba mal las columnas nuevas. | Ahora las nombra. |
| 10 | menor | La frase sobre la recta de Fano quitada era ambigua. | Es la recta contenida en $\{0,1,2,3\}$. |
| 11 | menor | Varias cifras son solo del autor. | Marcadas como estimación, medición o dato del autor. |
| 12 | menor | «Once» sistemas de 11 puntos sumaba 2 con control y 9 sin control. | Separadas las dos cifras. |
| 13 | media | La lista de 9 puntos del control previo ya puede darse por completa. | Agregado como punto 0 del §5. |
| 14 | media | T3-D hasta 9 puntos no debe apoyarse en la lista de 12 651 sistemas. | El punto 2 del §5 usa solo la regla de dos candidatos. |
| 15 | media | «La Pregunta de paridad sigue abierta desde 11 puntos» decía de más: pregunta por la cima llena. | El punto 3 del §5 dice de qué dato depende con 7 y con 9 puntos. |
| 16 | menor | Hay una segunda vía para G1 con 10 puntos, sin listas. | Agregada en el punto 4 del §5. |

**Lo que el revisor no hizo en esta ronda.** No leyó programas ni registros. No corrió cómputo nuevo. No repitió las listas de 7 y de 9 puntos, ni el dato de cima llena.

**Después de la segunda ronda.** El autor agregó dos datos propios, sin revisor. Uno es el cruce de los 1920 sistemas malos de 9 puntos con la lista del control previo (§4). El otro es la lectura de la cima llena en las listas (§5, punto 3).
