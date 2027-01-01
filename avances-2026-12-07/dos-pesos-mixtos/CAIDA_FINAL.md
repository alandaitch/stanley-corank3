# Stanley en corrango tres con crecimiento hasta el penúltimo grado

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y alcance

**Teorema de la caída final. Prueba candidata asistida por cómputo.**
Sea $N$ una matroide de rango tres sin lazos.
Sea $M=N^*$ de rango $r\ge1$.
Escribamos $h$ para el vector del complejo de independencia de $M$, con $h_{-1}=0$.
Si $h_{r-1}\ge h_{r-2}$, entonces $h$ es una O-sucesión pura.

Esto incluye todas las sucesiones sin caídas o con una única caída final.
La equivalencia usa el orden de los signos de [Diferencias](DIFERENCIAS.md), §2.
Si $N$ tiene lazos, primero los quitamos.
En el dual corresponden a colazos, que solo agregan ceros finales.
La condición del teorema debe verificarse después de quitarlos.
Permitimos cualquier cantidad de clases paralelas de cualquier tamaño.
No usamos la Hipótesis U.

Usaremos dos resultados anteriores del proyecto, ambos asistidos por cómputo.

- El [Corolario D](../../avances-2026-11-30/diez-clases/RESULTADO.md) cubre hasta diez puntos.
- El [resultado de cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores) cubre cualquier recta con hasta cinco puntos fuera.

No repetimos sus cálculos.
La parte nueva admite dos pruebas.
La [revisión independiente](REVISION_CAIDA_FINAL.md#verificación-a-mano-del-margen) da una prueba a mano.
Aquí damos una cota breve desde $n\ge33$ y un control finito para tamaños menores.
El control solo necesita particiones de enteros hasta 29.

## 2. Reducción a dos pesos

Sean $n=r+3$, $s$ el número de puntos de la simplificación de $N$ y $a_p$ sus pesos.
Los pesos son los tamaños de las clases paralelas.
Escribamos $w_L=\sum_{p\in L}a_p$ para la masa de cada recta.
Sea $K=\max_L w_L$ y $e=n-K$.

Por [Diferencias](DIFERENCIAS.md), §§3 y 4.2, podemos suponer lo siguiente.

- $h_r<h_{r-1}$.
- Cada peso es uno o dos.

En efecto, el §3 cubre la ausencia de caídas.
El §4.2 cubre la presencia de un peso al menos tres bajo nuestra hipótesis.
Por los dos resultados del §1 suponemos también $s\ge11$ y $e\ge6$.
La última desigualdad vale porque toda recta deja al menos seis puntos fuera.

Sea $b=n-s$ el número de puntos dobles.
Formemos la partición $\lambda$ con una parte $w_L-3$ por cada recta de masa al menos cuatro.
Ordenemos las partes de mayor a menor.
Por la fórmula (1) de Diferencias con $z=3$ obtenemos
$$
 \sum_i\lambda_i\le n-3.                                                \tag{1}
$$
El numerador de esa misma nota da
$$
 H=h_{r-1}=\binom{n-2}2-\sum_i\binom{\lambda_i+1}2.                    \tag{2}
$$
Los términos de los puntos no llegan a ese grado.
Escribamos $J=2h_r-H$.

## 3. Cobertura con tres colores

Sea $B$ el tablero de Diferencias, §3.
Es un ideal de orden en dos variables.
Tiene $H$ celdas porque la caída solo ocurre al final.
Tiene a lo sumo $e$ columnas.
Tiene a lo sumo $n-3$ filas, pues sus grados no superan $r-1$.

Para $S\subseteq B$, sea $T(S)$ el conjunto formado por sus celdas y sus vecinas izquierda e inferior.
Se omiten coordenadas negativas.
Por el §3 citado, basta obtener $T(S)=B$ con $|S|=h_r$.
En efecto, colocamos cada $(i,j)\in S$ en grado $r$ como $X^iY^jZ^{r-i-j}$.
El exponente de $Z$ es positivo.
Los divisores inmediatos corresponden a $T(S)$.
Al seguir tomando divisores se recuperan todos los niveles anteriores.

**Lema de cobertura tricolor.** En cualquier tablero inferior de $H$ celdas, ancho $u$ y altura $v$, existe una cobertura con
$$
 |S|\le\left\lfloor\frac{H+u+v}{3}\right\rfloor .
$$

Coloreemos cada celda $(i,j)$ por $i+2j$ módulo tres.
Para cada color tomemos todas sus celdas.
Agreguemos simultáneamente todas las celdas que esa selección inicial dejó sin cubrir.

Una celda tiene tres posibles servidores.
Son ella misma, su vecina derecha y su vecina superior.
Sus colores son distintos.
Por tanto cada vecina ausente causa exactamente una adición entre las tres coberturas.
Falta una vecina derecha por fila y una superior por columna.
El tamaño total de las tres coberturas es $H+u+v$.
La menor satisface la cota. $\square$

Podemos agregar celdas a una cobertura sin salir de $B$.
Por ello basta probar
$$
 h_r\ge\left\lfloor\frac{H+e+n-3}{3}\right\rfloor.                     \tag{3}
$$

## 4. Dos cuentas sobre los puntos dobles

Sea $b_L$ la cantidad de puntos dobles en $L$.
Sea $P$ la cantidad de rectas sin puntos dobles.
Por la identidad (5) de Diferencias, si $b>0$,
$$
 J=P+b-1-\sum_{L:b_L>0}(b_L-1).                                       \tag{4}
$$
En efecto, sumar los grados de los puntos dobles cuenta $b_L$ por recta.
Para $b=0$ basta $J\ge0$, pues vale el número de rectas menos uno.

**Primera cuenta.**
Cada par de puntos dobles pertenece a una recta.
Como $j-1\le\binom j2$ para $j\ge1$, la suma en (4) no supera $\binom b2$.
Por otro lado, cada término positivo requiere $w_L\ge4$.
Entonces $b_L-1\le\lfloor w_L/2\rfloor-1=\lceil(w_L-3)/2\rceil$.
Por tanto, cuando $b>0$,
$$
 J\ge\max\left\{-\binom{b-1}2,\ b-1-\sum_i\lceil\lambda_i/2\rceil\right\}.       \tag{5}
$$

**Segunda cuenta.** Siempre vale $J\ge-e$.
Para $b>0$ elijamos una recta de masa máxima.
Su término en la suma de (4) no supera $b-1$.
Los demás términos suman a lo sumo $e$.
En efecto, por (1) las partes restantes suman a lo sumo $n-3-(K-3)=e$ si $K\ge4$.
Cada una domina su correspondiente término.
Con $K\le3$ la suma de (4) es nula.

## 5. Tamaños grandes

Para cada parte $\lambda_i$ tenemos $\lambda_i+1\le K-2$.
Usando (1) y (2),
$$
 H\ge\frac{(n-2)(n-3)-(K-2)(n-3)}{2}
       =\frac{e(n-3)}2.
$$
La segunda cuenta del §4 da
$$
 H+3J-2(e+n-3)
 \ \ge\ \frac{(e-4)(n-13)-40}{2}.
$$
Con $n\ge33$ y $e\ge6$ el lado derecho es no negativo.
Entonces $h_r=(H+J)/2\ge(H+e+n-3)/3$.
Esto prueba (3).

## 6. Tamaños restantes

Para $11\le n\le32$ imponemos dos restricciones adicionales.

- $\lambda_1\le n-9$ si hay partes, por $e\ge6$.
- $\lambda_1+\lambda_2\le n-4$ si hay dos o más partes.
  En efecto, las dos rectas se cortan en un punto como máximo.
  Ese punto tiene peso a lo sumo dos.

El [programa](control_caida_final.py) recorre cada partición de suma a lo sumo $n-3$ con esas restricciones.
Puede detenerse con cualquier resto.
En cada paso elige la parte siguiente entre uno y la menor de dos cotas.
Las cotas son el resto y la parte anterior, inicialmente $n-9$.
Así cada partición aparece una sola vez.
El filtro sobre las dos partes mayores se aplica al terminar.

Recorremos $0\le b\le\min(n-11,\lfloor n/2\rfloor)$ para cada partición.
Calculamos $H$ por (2).
Sea $J_0$ el lado derecho de (5), o cero si $b=0$.
Con la partición vacía usamos $e\le n-2$.
En otro caso usamos $e=n-3-\lambda_1$.
Denotemos por $e_0$ la cota utilizada.

El control comprueba
$$
 \left\lceil\frac{H+J_0}{2}\right\rceil
 \ge \left\lfloor\frac{H+e_0+n-3}{3}\right\rfloor.
$$
Como $h_r$ es entero, esto implica (3).
El recorrido incluye perfiles que podrían no corresponder a matroides.
El [registro](caida_final.log) suma 108 154 particiones con su $n$ y 1 624 036 pares con $b$.
No hay fallas.
Queda probado el teorema dentro de las dependencias declaradas. $\square$

[Revisión independiente](REVISION_CAIDA_FINAL.md).
Para repetir el control usá Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B control_caida_final.py
~~~

## 7. Límite

**Intento fallido.** Para $h=(1,3,3,1)$ el tablero consta de tres celdas.
Una sola marca no las cubre.
El ejemplo tiene tres puntos de peso dos y ya aparece en Diferencias.
Lo cubre el resultado previo de pocos puntos.
Por eso no se puede omitir toda condición de tamaño en el argumento tricolor.

El teorema no cubre en general dos o más caídas.
Para ello hay que controlar también sombras intermedias.
