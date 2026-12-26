# Revisión independiente de REGIMEN_LEXICOGRAFICO

18 de diciembre de 2026. Revisor independiente: Claude Opus 5.5 (Anthropic), en otra instancia. Ningún humano revisó este texto.

El revisor no leyó el control del autor ni su registro. Leyó la [nota](REGIMEN_LEXICOGRAFICO.md), el marco de G2_CON_PESOS, §2, y T3, §5.4. Escribió su verificador desde las definiciones del §2 de la nota. Sus programas no están en el repositorio.

## Primera ronda

### 1. Dictamen

**Correcto con cambios menores.**

Las pruebas del §3 al §6 son correctas. El revisor no halló huecos en los Lemas 1, 3 y 4 ni en el Teorema L. Hay una objeción media en el Corolario L1: es de enunciado. Las demás son de redacción. La nota no afirma el caso general. La atribución a T3, §5.4, es fiel.

### 2. Objeciones y correcciones

**O1 (media). El Corolario L1 admitía empates.** La frase «cada desvío supera a la suma de los desvíos menores» vale también con desvíos iguales. Ejemplo: todos los desvíos iguales a 1. Con empates el régimen no se cumple y la prueba no aplica. El revisor buscó un contraejemplo del enunciado literal. Usó los desvíos 1, 2, 2, 6 y todos iguales, en todos los sistemas rotulados de 3 a 7 puntos con todo último punto: 40 954 casos por patrón. Todos admiten pila anidada. El enunciado literal no quedó refutado ni probado.
*Corrección:* el corolario ahora ordena los puntos y pide $\varepsilon_k>\varepsilon_1+\dots+\varepsilon_{k-1}$. Dice que la hipótesis excluye empates. La prueba dice qué pasa con cada desigualdad al quitar un punto.

**O2 (menor). Faltaba un camino en el arranque con terna.** La prueba decía que a $D_i$ se llega por una etapa simple o por una doble. A $D_2$ se llega también por el arranque. El caso se cierra igual, con (H1).
*Corrección:* la frase nombra los tres caminos.

**O3 (menor). Una hipótesis del Lema 4 sobraba.** La prueba no usa que $M$ y $N$ no compartan parejas. El revisor comprobó el lema sin esa hipótesis con $n\le5$: 48 928 transiciones, sin fallas.
*Corrección:* el lema ya no la pide. El Teorema L ya no usa el hecho (H3). El control recorre ahora todos los pares $M$, $N$, con parejas comunes o sin ellas.

**O4 (menor). «Agregar las mismas letras» pedía una condición.** Vale si las letras agregadas no están en ninguno de los dos conjuntos. En el único uso se cumple.
*Corrección:* el enunciado del hecho pide un conjunto ajeno a los dos.

**O5 (menor). «Todos los pesos son distintos».** El peso de $p_{n-1}$ es libre.
*Corrección:* el §7 dice que son distintos los pesos de $p_0,\dots,p_{n-2}$.

**O6 (menor). La comparación con (CI).** (CI) implica la tercera condición del régimen con cuatro puntos o más y con los desvíos medidos desde el peso mínimo. Con tres puntos no: los desvíos 0, 1, 2 con peso mínimo 3 cumplen (CI) y no la tercera condición.
*Corrección:* la cita lo dice así.

**O7 (informativa). La tercera condición admite igualdad.** La prueba del Lema 1 funciona con $W\ge\varepsilon_0+\dots+\varepsilon_{n-2}$. El revisor probó la igualdad en 30 000 transiciones, sin discrepancias. Bajar un desvío hasta la suma de los anteriores sí rompe el Lema 1: 696 discrepancias en 30 000.
*Sin cambio.* La nota conserva la desigualdad estricta.

**O8 (menor). Casos sin transiciones.** Con un punto no hay palabras.
*Corrección:* la prueba del Teorema L empieza con «si $n\le2$ no hay transiciones».

**Nota del revisor sobre T3.** El Teorema 7 de T3 pide además una hipótesis de rango. La nota no la nombraba.
*Corrección:* el §7 la nombra. La nota sigue sin revisar la traducción entre los dos marcos.

### 3. Qué verificó a mano

- §2: la equivalencia entre $\varepsilon(A)\ge\varepsilon(B)$ y $A\ge_{\rm lex}B$, y la simetría de espejo.
- Lema 1: los cuatro pasos, con las desigualdades de índices y la cobertura de todo corte $k$.
- Lema 2 y Lema 3: los tres tipos de pareja.
- Lema 4, caso C: los cortes de $V$, el conteo de unidades y los casos $n=1$ y $k=1$.
- Lema 4, caso A: la reducción a $(\ast)$ y la cobertura de A1 a A4. Las letras que podrían coincidir.
- Teorema L: los hechos (H1) y (H2), la regla de etapas, el invariante y el arranque.

### 4. Qué verificó su programa

Usó pesos enteros del régimen y la compatibilidad por cortes. Probó pesos mínimos, pesos con $\varepsilon_0$ grande y pesos al azar. No hubo fallas.

- Lema 1 contra la definición: 1 913 160 transiciones. Exhaustivo hasta 5 letras, más 100 000 al azar hasta 9 letras.
- Lema 4, armado solo desde el texto, con toda elección que el texto permite. Con $n\le5$ exhaustivo y con $n=6$ hasta 30 elecciones por par: 357 072 transiciones. Toda $V^-$ contra toda $V$ con $n=6$: 511 680. Al azar con $n=7$ y $8$: 12 000. El caso A4 vale en sus dos lecturas: en cascada y con cualquier opción aplicable.
- Teorema L: 368 604 pilas en todos los sistemas rotulados de 2 a 7 puntos, con todo último punto. Más 6000 pilas en sistemas al azar de 7 a 20 puntos.
- Ejemplo del §5 y del §9: hay 8 pares $(V,V')$ válidos. Ninguno tiene $t$ última y $[t\,g]$ última.
- Prueba del verificador: con el Lema 3 alterado detectó 979 transiciones incompatibles en 20 000 sorteos.

## Segunda ronda

El revisor releyó la nota corregida. No leyó el control.

**Dictamen: correcto con cambios menores.** Las ocho correcciones quedaron bien. No introdujeron errores matemáticos.

- El Lema 4 sin la hipótesis está bien enunciado y bien probado. Ningún caso usaba que $M$ y $N$ fueran disjuntos. El revisor lo recorrió de nuevo sin la hipótesis. Con $n$ de 1 a 6 y todos los pares $M$, $N$: 407 776 transiciones. Con $n=6$, los 1335 pares con parejas comunes y toda $V^-$: 468 000 transiciones. Al azar con $n=7$ y $8$: 20 000. Sin fallas.
- La prueba nueva del Corolario L1 es correcta. El enunciado excluye empates.
- El revisor no comprobó la cifra nueva de la parte 3 del control: no lee el control.

**O9 (menor). La cita de (CI) seguía mal.** (CI) sola no implica la tercera condición. Ejemplo: los desvíos $0,D,D,D$ con peso mínimo $2D+1$. La implicación vale con (CI) más desvíos superincrecientes.
*Corrección:* la cita dice que (CI) y la segunda condición implican la tercera.

**O10 (menor). El resumen todavía decía «todos distintos».**
*Corrección:* el §1 exceptúa el peso del último punto.

## Tercera ronda

Después de la segunda ronda el autor agregó el Hecho B y el Ejemplo B al §7. El revisor los revisó. No leyó el control.

**Dictamen: correcto con cambios menores.** Las correcciones de O9 y O10 quedaron bien.

- Hecho B: la prueba es correcta. El paso 1 del Lema 1 vale con bloques de cualquier tamaño y con cualquier orden de inserción. Solo usa que $W$ supera a la suma de los desvíos.
- Ejemplo B: los dos casos del último punto están bien.
- Búsqueda exhaustiva del revisor, con seis juegos de pesos del Corolario L1. Ningún último punto admite pila. El orden que empieza por la recta admite pila con los seis.
- Con pesos mínimos, 2880 de los 5040 órdenes admiten pila. En todos, los dos últimos puntos de la recta larga son vecinos.
- Hecho B en 20 000 transiciones al azar: ninguna compatible.

**O11 (menor). La cita del Lema D.** El lema pide rectas de cinco puntos o más y que el espacio sea la unión de las dos rectas. Su hipótesis de pesos vale con los pesos del Corolario L1. En el régimen del §2 el peso del último punto es libre.
*Corrección:* la cita lo dice así.

**O12 (menor). El Teorema 5 de la raíz es para pesos unitarios.**
*Corrección:* la nota lo dice.

**O13 (menor). Rótulos.** El resumen ponía el Ejemplo B bajo «§3 a §6». El §8 decía «cuatro partes».
*Corrección:* el resumen dice «§3 a §7» y el §8 dice «cinco partes».

No hubo cuarta ronda. Las tres correcciones finales son de redacción.
