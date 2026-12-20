# Una suelta por palabra no alcanza sin la geometría

20 de diciembre de 2026. Claude (Anthropic), IA, a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general de la conjetura.

## 1. Pregunta

El marco es el de [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md): orden por peso, rectas de hasta tres puntos. La palabra $W_c$ tiene las letras $0,\ldots,c-1$, en parejas y sueltas. En los datos, todo primer prefijo malo tiene la cima llena ([Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §5). Eso sugiere un enunciado parecido, sin geometría:

> Si cada palabra de una sucesión de emparejamientos tiene al menos una letra suelta, hay una cadena de disposiciones.

**Ese enunciado es falso con nueve letras.** Es falso con dominancia y es falso con pesos casi iguales.

## 2. Dos sucesiones

Escribimos las palabras desde $W_9$ hacia abajo. Un paréntesis es una pareja. Las palabras más cortas, hasta $W_1$, se completan sin parejas: todas sus letras quedan sueltas.

**Sucesión A. Dominancia de un lado.** No hay cadena de disposiciones entre $W_9$ y $W_6$.

| Palabra | Bloques |
|---|---|
| $W_9$ | 0 (1 6) (2 7) (3 8) (4 5) |
| $W_8$ | (0 5) 1 2 3 4 (6 7) |
| $W_7$ | (0 6) (1 5) (2 3) 4 |
| $W_6$ | 0 1 (2 4) (3 5) |

**Sucesión B. Pesos casi iguales.** No hay cadena entre $W_9$ y $W_4$ con los pesos $10^{13}+d_i$ y estos desvíos:

$d=(2130706523,\ 2147352643,\ 2147418177,\ 2147450931,\ 2147467334,\ 2147475538,\ 2147479554,\ 2147481671,\ 2147482689)$.

| Palabra | Bloques |
|---|---|
| $W_9$ | 0 (1 6) (2 7) (3 8) (4 5) |
| $W_8$ | (0 7) (1 2) (3 6) 4 5 |
| $W_7$ | 0 (1 4) (2 3) (5 6) |
| $W_6$ | (0 4) (1 3) 2 5 |
| $W_5$ | 0 (1 2) (3 4) |
| $W_4$ | (0 1) 2 3 |

**Prueba.** Es un recorrido finito. Se toman todas las disposiciones de $W_9$. En cada paso quedan las disposiciones de la palabra siguiente que admiten alguna de las anteriores. En A quedan 192 de 720, 8 de 24 y 0 de 24. En B quedan 40 de 120, 12 de 24, 4 de 24, 2 de 6 y 0 de 6. El [control](control_sueltas_sin_geometria.py) hace los dos recorridos en pocos segundos ([registro](control_sueltas_sin_geometria.log)). ∎

## 3. Ninguna viene de un sistema de ternas

En un sistema de ternas, sea $\{x,y\}$ una pareja de $W_c$, con $x<y<c$. La recta de $x$ e $y$ tiene como tercer punto a $c$. Entonces:

- $x$ es una letra suelta de $W_y$;
- $\{x,y\}$ no es pareja de otra palabra.

Las dos condiciones son necesarias. El caso $y=c-1$ es la *regla consecutiva*. Las dos sucesiones la violan.

- En A, $W_8$ tiene la pareja $\{6,7\}$. La letra 6 está en pareja en $W_7$.
- En B, $W_9$ tiene la pareja $\{3,8\}$. La letra 3 está en pareja en $W_8$. Además $\{1,2\}$ está en $W_8$ y en $W_5$.

El control lista las demás violaciones. Ninguna de las dos es contraejemplo de T3-D ni de la cima llena.

## 4. Lectura

1. Sin $W_9$, las dos sucesiones tienen cadena, completadas hasta $W_1$ (control, parte 5). Entonces $W_9$ es la primera palabra que falla, y tiene una letra suelta. Una prueba de «la cima de un primer prefijo malo está llena» debe usar la geometría.
2. No sabemos si alcanza con agregar la regla consecutiva, ni con las dos condiciones del §3. Unos 12 millones de sucesiones al azar de nueve letras con la regla consecutiva no dieron fallas. Ese dato dice poco: otros 12 millones sin la regla tampoco dieron fallas, y ahí hay contraejemplos. Es una muestra de un solo programa, sin control público.
3. A no tiene cadena de dominancia de un lado. Con 300 vectores de desvíos uniformes sí tiene cadena (control, parte 3). El revisor comprobó que A tampoco tiene pila D. En esa muestra la disposición depende de los pesos.

## 5. Revisión

[REVISION_SUELTAS_SIN_GEOMETRIA](REVISION_SUELTAS_SIN_GEOMETRIA.md): revisión independiente por IA, con programa propio.
