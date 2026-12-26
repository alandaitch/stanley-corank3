# Revisión de diferencias positivas y última caída

25 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [la nota](DIFERENCIAS.md) a mano y con un programa propio.
No leí el código ni los registros del autor.
No hay prueba general.

## 1. Primeras diferencias

Para hallar $h$ usé la definición mediante los números $f_i$ de independientes de tamaño $i$.
Cada independiente corresponde al complemento de un conjunto generador del dual $N$.
Por tanto
$$
 h(y)=\sum_i f_i y^i(1-y)^{r-i}
     =\sum_{S\text{ genera }N} y^{n-|S|}(1-y)^{|S|-3}.
$$
Después de multiplicar por $(1-y)^3$, todos los subconjuntos aportarían uno en conjunto.
Una clase de masa $a$ aporta $y^{n-a}$ al sumar sobre sus subconjuntos.
Lo mismo vale para una recta.
Una parte no vacía de rango uno yace en las $d_p$ rectas de su punto.
Una parte de rango dos yace en una única recta.
El vacío solo afecta el grado $n$.
Así se recupera el numerador del §2 de la nota, incluso si $N$ tiene istmos.

Para cada masa $a$, el término $y^{n-a}/(1-y)^2$ aporta $(a-z)_+$ a la diferencia.
Esto verifica (1) con $z=n-d-1$.

**Otra prueba de (2).** Si $a_p\ge z$, las rectas incidentes aportan una pérdida conjunta
$$
 \sum_{L\ni p}(w_L-z)=n-a_p+d_p(a_p-z).
$$
Esa suma cancela el término $n-z$ y la corrección de $p$.
Cada $j\ne p$ aparece en $d_j-1$ rectas que evitan $p$.
Distribuyamos su corrección en ellas.
Para una recta de ese conjunto queda la identidad
$$
 (w_L-z)_+-\sum_{j\in L}(a_j-z)_+
 =\left(\sum_{j\in L}\min(a_j,z)-z\right)_+.
$$
Si algún peso alcanza $z$, ambos argumentos de parte positiva son no negativos.
Si ninguno lo alcanza, la corrección es cero.
Esto prueba (2) también en el borde $a_p=z$.

Como cada recta tiene al menos dos puntos positivos, la última cuenta es positiva exactamente cuando $w_L>z$.
Así, una vez que aparece una diferencia negativa, todas las posteriores son negativas.
Para $z$ superior al máximo peso se usa la concavidad de $F$ desde $F(n-1)=1$.
En el máximo peso ambas descripciones coinciden.
Si el máximo es uno, basta la concavidad.
La parte positiva completa coincide con $F_+$.

**Intento fallido.** Omitir todas las correcciones en la diferencia completa falla.
Con tres puntos de masas $3,2,2$ se obtiene $h=(1,3,4,3,1)$.
La última diferencia vale $-2$, mientras que $F(2)=-3$.

## 2. Tablero

En el tramo de crecimiento, el grado $d$ tiene todos sus $d+1$ monomios.
En los grados restantes el límite $i<g_d$ se conserva al bajar una coordenada.
Cada columna empieza en altura cero.
Así hay un ideal de orden plano y no hay huecos en su función de Hilbert.

Hasta el último grado de la meseta máxima basta extender cada columna por potencias de $Z$.
Toda celda de un grado anterior admite la multiplicación por $Z$.
Los divisores inmediatos de un grado están presentes en el anterior.
Si no hay caída, todas las celdas llegan al grado $r$.

Para el criterio sin caídas basta evaluar la última diferencia.
Con pesos unitarios se obtiene la primera condición del §3.
Con $a_p\ge2$ toda recta que evita $p$ debe tener masa a lo sumo dos.
Para cada otro punto $j$ tomemos un punto fuera de la recta $pj$.
La recta de ese punto con $j$ evita $p$.
Luego $j$ es unitario y toda recta con tres o más puntos contiene a $p$.
La recíproca sigue en (2).

**Sombras.** Si $S\subseteq B$, también $T(S)\subseteq B$ por cierre.
Para todo grado $d>q$ cada celda tiene exponente de $Z$ positivo.
Dividir por $Z$ conserva ambas coordenadas.
Dividir por $X$ o por $Y$ baja una de ellas si es posible.
Esto verifica la regla exacta del §3.
Al llegar a $q$, el tablero completo determina los grados restantes.

## 3. Una caída final

Cada dominó recupera la celda de menor grado desde la de mayor grado.
La disjunción de los dominós permite efectuar todos los descartes elegidos simultáneamente.
Cuando $q<r-1$, la igualdad $T(B)=B$ conserva la meseta.
La suma de pisos en (3) descuenta media unidad por cada columna impar.
Hay a lo sumo $e$ columnas, lo que da (4).

Para (5) sumé $h_r$ y $\Delta_r$.
Cada masa $u$ aporta, con su multiplicidad y su signo,
$$
 \binom{u-1}2+(u-2)_+=\binom u2-[u\ge2].
$$
La identidad vale también para $u=1$.
Al contar pares de elementos, una pareja interna de una clase aparece en sus $d_p$ rectas.
Dos elementos de clases distintas aparecen una vez.
Así se cancelan todas las partes cuadráticas y queda (5).

**Mejora propuesta durante la revisión.** Propuse emparejar en ambas direcciones según la paridad del grado.
Comprobé en la nota la reducción a una escalera.
En un grupo de filas iguales conviene quitar las puntas de las dos últimas.
Si una fila aventaja por dos a la siguiente, admite una retirada horizontal.
Cada retirada conserva el orden de longitudes y quita una celda de cada color.
En la escalera, emparejar diagonales consecutivas desde la mayor satura el color minoritario.
Si queda una diagonal inicial de tamaño uno, tiene el mismo color que los demás sobrantes.
El desequilibrio es $|\sum_d(-1)^d g_d|$.
Así queda (6), que incluye toda la capacidad vertical de (3).

Con pesos uno y dos, (1) en $z=3$ da la primera condición de (7).
La estimación por pares da
$$
 6(f-1-R)\ge(n-3)(n-K)-4R.
$$
Usar $R\le b(s-2)$ y la segunda desigualdad de (7) prueba (4).
En el ejemplo del §5, cada recta larga aporta $b-1$ al exceso sobre tres.
Entre dos dobles hay $\binom b2$ rectas de masa cuatro.
Las demás rectas no añaden exceso.
Además $s-2=n-K$ y $3b^2+3\ge4b$ para $b\ge3$.

## 4. Programa propio

[Fuente](revision_diferencias/revisar_diferencias.cpp) y [registro](revision_diferencias/diferencias.log).

Recorrí todas las geometrías simples rotuladas de rango tres en estos intervalos.
Elegí familias de rectas propias con al menos tres puntos e intersecciones de tamaño a lo sumo uno.
Cada par sin cubrir aporta una recta de dos puntos.
Así se obtiene exactamente una vez cada geometría.
Para cada una recorrí todos los vectores ordenados de pesos positivos dentro del límite indicado.

| Puntos | Masa máxima total | Geometrías | Vectores de pesos | Casos |
|---|---|---|---|---|
| 3 | 13 | 1 | 286 | 286 |
| 4 | 13 | 5 | 715 | 3 575 |
| 5 | 13 | 31 | 1 287 | 39 897 |
| 6 | 13 | 352 | 1 716 | 604 032 |
| 7 | 8 | 8 389 | 8 | 67 112 |

Conté los subconjuntos de copias rotuladas agrupándolos por tamaño y por soporte.
Los soportes generadores tienen al menos tres puntos y no están contenidos en una recta.
Sus complementos dieron los $f_i$ y, mediante el polinomio del §1, todos los $h_d$.
Este cálculo previo no usa (1) ni (2).

Hubo 714 902 casos y 6 855 595 grados.
Comprobé (1), su parte positiva, el orden de los signos y 3 976 780 instancias de (2).
Comprobé también (5), los divisores inmediatos del tablero y las extensiones mediante $Z$.
El caso de rango cero se incluyó como control adicional.

- En 8 538 casos sin caídas los pesos fueron unitarios.
- En otros 4 290 casos sin caídas hubo una clase de peso mayor que uno.
- Los 702 074 restantes tuvieron alguna caída.

Para cada criterio de caída final construí el conjunto de celdas del último grado.
Calculé las sombras por división en cada una de las tres variables hasta el grado cero.
En (6) usé columnas en lugar de filas, por transposición.

| Casos con una caída estricta en el último grado | Cantidad |
|---|---|
| Total con $\Delta_{r-1}\ge0$ y $\Delta_r<0$ | 109 992 |
| Cubiertos por (4) | 94 007 |
| Cubiertos por (3) | 104 394 |
| Cubiertos por (6) | 106 815 |

Para $r-q\ge2$ y $|B|\le12$ probé además cada subconjunto de tamaño $h_r$.
Conté una vez cada vector $h$ distinto en ese dominio.
De 883 vectores, 717 admitieron algún subconjunto adecuado y 166 ninguno.
La falta de tal subconjunto solo descarta el tablero fijo.
Con las tres masas iguales a dos, el ejemplo del §4 de la nota confirma ese límite.

En la tabla inicial ningún caso cumple simultáneamente ambas desigualdades de (7).
Agregué las geometrías del ejemplo del §5 con $3\le b\le12$.
En ellas formé las rectas, calculé las diferencias con (1) y verifiqué la capacidad vertical.
No hubo discrepancias.
Estos cálculos no intervienen en la prueba a mano.

### Reproducción

Desde la carpeta de esta revisión se puede ejecutar el siguiente bloque.

~~~sh
cd revision_diferencias
clang++ -std=c++17 -O3 revisar_diferencias.cpp -o revisar_diferencias
./revisar_diferencias
~~~

## 5. Segunda vuelta

**Dictamen favorable.** Revisé la precisión del §1 y la sección de control.
Agregué una segunda serie para reproducir la tabla del §6 de la nota.
Recorrí de tres a cinco puntos, con pesos entre uno y tres, excluyendo el rango cero.
Esta serie se superpone con la primera.
Coincidieron todas las entradas de la tabla.
También confirmé los 214 casos donde (6) funciona y (3) no alcanza.
Para las rectas mixtas largas mantuve el alcance $3\le b\le12$ de mi programa.
La verificación algebraica del §3 de esta revisión vale para todo $b\ge3$.
