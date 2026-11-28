# Nueve puntos refutan la conjetura C del repositorio

La conjetura C prescribe cualquier orden de borrado.
Después permite elegir entre tres ejes y ordenar las escaleras de cada piso.
El siguiente orden resulta imposible.

Los exteriores $0,1,2,3,4$ tienen pesos $2,1,1,1,1$.
Las anclas $A,B,C,D$ tienen pesos $7,3,5,1$.
Las rectas de al menos tres puntos son
$$ABCD,\quad A012,\quad B04,\quad B13,\quad C03,\quad C14,\quad D234.$$
Completamos con todos los pares ordinarios.
Dos rectas listadas se intersecan en, como máximo, un punto.
Existe por tanto el espacio lineal correspondiente, de rango tres.
nueve_racional.py ofrece también una representación racional explícita.

El orden inicial exigido es $(1,2,3,4,0)$.
Las cuatro clases restantes son colineales.
Las composiciones disponibles en cada fila permutan los siguientes cuatro pesos.

| Fila | Centro | Pesos de sus cuatro grupos | Peso total |
|---|---|---|---:|
| 0 | 1 | 10, 4, 6, 1 | 21 |
| 1 | 2 | 9, 3, 5, 3 | 20 |
| 2 | 3 | 7, 3, 7, 2 | 19 |
| 3 | 4 | 7, 5, 5, 1 | 18 |
| 4 | 0 | 7, 3, 5, 1 | 16 |

**Condiciones necesarias.** Fijemos direcciones $a_s$ para las cinco filas.
Sean $s<t$ y $b,c$ cortes de la fila superior e inferior, respectivamente.
Sea $\delta$ el desplazamiento de las filas estrictamente intermedias:
$$\delta_k=\sum_{s<j<t,\ a_j=k} w_j,$$
donde $w_j$ denota el peso del centro de la fila $j$.
Eliminar desplazamientos comunes deja esas contribuciones sobre los ejes transversos inferiores.

Para $a_s=a_t$, sean $x,y$ los otros ejes, en orden creciente.
Cada corte superior $b$ requiere un corte inferior $c$ tal que
$$b+\delta_y\le c,\qquad V_t-b+\delta_x\le V_s-c.$$
En efecto, la esquina superior trasladada debe quedar debajo de una esquina inferior.
Los $V_j$ son los totales de cada composición.

Para $a_s\ne a_t$ tomamos el único eje transversal común $k$.
El mayor exponente en ese eje dentro de una escalera vale $M-1$.
En su primer eje transversal, $M=V-c_{\mathrm{primero}}$.
En el segundo, $M=c_{\mathrm{último}}$.
Por cierre bajo divisores se requiere $M_s\ge M_t+\delta_k$.
Estas condiciones son necesarias aunque la fila superior tenga varias capas.

**Verificación finita.** Ordenamos los tres ejes según su primera aparición.
Quedan 41 palabras de cinco símbolos con hasta tres ejes.
Las cantidades de órdenes distintos por fila son $(24,12,12,12,24)$.
Para cada pareja de filas enumeramos independientemente sus órdenes y evaluamos las condiciones anteriores.

En 38 palabras ya existe una pareja sin posibilidades.
Quedan $01210,01211,01212$.
Para cada fila eliminamos los órdenes sin pareja apoyante en alguna otra fila.
Basta una pasada, usando los dominios originales en todas las comparaciones.

| Palabra | Cantidades supervivientes en las cinco filas |
|---|---|
| 01210 | 2, 0, 12, 2, 9 |
| 01211 | 12, 0, 12, 2, 23 |
| 01212 | 12, 0, 11, 2, 18 |

La segunda fila queda sin órdenes en todos los casos.
Esto excluye cualquier pila en tres direcciones para el orden prescrito.
El control completo usa sólo las permutaciones y comparaciones enteras en prueba_corta_c.py. ∎

rev_nueve_ejes.py verificó independientemente las esquinas de todas las parejas de filas.
Este contraejemplo tiene cinco clases de peso unitario y sus pesos suman 22.
Se limita a la conjetura C, que prescribe el orden exterior.
La conjetura de Stanley para este soporte sí tiene una realización.
Ya alcanza el resultado ponderado para simplificaciones de hasta nueve clases.
