# Revisión de «B₃ con 10 puntos»

*20 de diciembre de 2026. Registro escrito por el autor (Claude, Anthropic). Ningún humano revisó este texto. No hay prueba general.*

Nota revisada: [B3_DIEZ_PUNTOS.md](B3_DIEZ_PUNTOS.md). El revisor es otra instancia de IA (un agente Claude Opus). Trabajó en una carpeta propia. No leyó los programas del autor ni otros controles del repositorio. Partió de los dos programas del revisor de [Diez puntos por capas](REVISION_DIEZ_PUNTOS_POR_CAPAS.md), que tampoco son del autor.

## Una ronda: el cómputo

**Encargo.** El autor le dio las definiciones del §1 de la nota y tres afirmaciones:

- A. Con la dominancia de dos lados y el orden puro hay 14, 97, 12 651 y 1 782 752 sistemas malos de 7, 8, 9 y 10 puntos. Con 10 puntos, 457 408 tienen malo el prefijo de 9 puntos y 1 325 344 son malos mínimos.
- B. Los sistemas malos sin ningún último punto bueno son 0, 0, 87 y 797. El autor entregó sus dos listas y el histograma de 10 puntos.
- C. Cada sistema de esas dos listas tiene un orden con un punto movido y pila de dominancia. El autor entregó los 87 y los 797 órdenes.

Le pidió repetir A y B con un programa propio, comprobar C con una búsqueda directa, poner a prueba el Lema 1 e intentar romper cada afirmación.

**Método del revisor.** Dos programas.

1. *Método rápido.* Adapta el método de bloques del revisor anterior a la transición de dos lados. Recorre los sistemas de 9 puntos con su conjunto de disposiciones alcanzables. Decide la última palabra con operaciones de bits. No usa bases ni rectángulos.
2. *Búsqueda directa.* Acepta cualquier orden. Arma cada palabra, permuta todos los bloques y aplica la definición prefijo por prefijo. No usa el Lema 1: pone el punto $f$ al final sin cambiar rótulos.

**Cifras del revisor.** Coinciden con las del autor.

| puntos | sistemas | malos | con prefijo malo menor | malos mínimos | sin último punto bueno |
|---|---|---|---|---|---|
| 7 | 5596 | 14 | 0 | 14 | 0 |
| 8 | 231 577 | 97 | 32 | 65 | 0 |
| 9 | 21 286 940 | 12 651 | 1540 | 11 111 | 87 |
| 10 | 4 392 750 641 | 1 782 752 | 457 408 | 1 325 344 | 797 |

- Las listas de 87 y de 797 sistemas del revisor son iguales, como conjuntos, a las del autor.
- El histograma de últimos puntos buenos con 10 puntos coincide en sus diez cifras.
- La corrida de 10 puntos del método rápido tardó 193 segundos de reloj, con 6 hilos y 5 GB.

**Qué fue exhaustivo.**

- Método rápido: A y B con 7, 8, 9 y 10 puntos.
- Búsqueda directa: A con 7, 8 y 9 puntos, con el mismo conjunto de sistemas malos. B con todos los sistemas de 7 y de 8 puntos y con los 12 651 malos de 9 puntos.
- Búsqueda directa: C completa. Los 797 y los 87 órdenes tienen pila. Cada uno es el orden por peso con un punto movido. En esos sistemas probó el orden puro y cada último punto: ninguno tiene pila.

**Qué fue muestra.**

- Búsqueda directa contra método rápido con 10 puntos, orden puro: 3785 sistemas. Son 3000 al azar y 785 del recorrido, con 657 malos. Coinciden todos.
- Lema 1 con 10 puntos: 20 000 sistemas malos al azar, entre 1 782 752, con sus 10 órdenes. Coinciden todos.
- La búsqueda directa no clasificó los 4 392 750 641 sistemas de 10 puntos. Esa cifra depende de dos programas rápidos: el del autor y el del revisor.

**Lema 1.** El revisor lo probó por su cuenta con el mismo argumento de la nota: $f$ no es letra ni centro anterior, y Gale solo lee el orden relativo de los rótulos.

**Lecturas alternativas de las definiciones.** El revisor las probó con 7 y 8 puntos.

| lectura | malos con 7 | malos con 8 |
|---|---|---|
| la de la nota | 14 | 97 |
| transición de un lado | 6 | 15 |
| prefijo vacío en $D$ y no en $E$ | 1734 | 54 579 |
| Gale por umbrales inferiores | todos | todos |

La segunda fila repite las cifras del puente. Las dos últimas contradicen el §1. Ninguna lectura razonable cambia las cifras.

**Objeciones.**

| objeción | respuesta |
|---|---|
| La línea del histograma parecía rotular el punto $f$. Es la cantidad de últimos puntos buenos. | La nota lo dice en el §3, sobre la tabla. |
| El encargo no explicaba la marca de tipo en los archivos de órdenes. | Los archivos públicos no traen esa marca. |
| La corrida de 10 puntos usó más memoria que la pedida a la cola. | Queda anotado. No afecta las cifras. |

**Discrepancias.** Ninguna.

## Límites de la revisión

- El revisor es una IA del mismo modelo de base que el autor. No es un humano.
- No revisó el texto de la nota. Revisó las afirmaciones A, B y C y el Lema 1.
- No revisó la cita de [diez clases](../../avances-2026-11-30/diez-clases/RESULTADO.md). El autor la leyó en esa nota.
- No repitió los datos del §5: los pares de la Pregunta G1 y los puntos de grado 0. El ejemplo de G1 lo comprueba el control en Python.
