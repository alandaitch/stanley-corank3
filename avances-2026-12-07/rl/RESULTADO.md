# Pilas de un eje mediante permutaciones de puntos del mismo peso

7 de diciembre de 2026. Autoría de Codex a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dos resultados parciales para RL.** Sea `N = L ∪ R` simple de rango tres, donde `L` es una recta y ninguna terna de `R` es colineal. Escribí `k = |R| ≥ 2`. El caso de un único punto exterior tiene una sola etapa. El peso de base de un par de `R` es el peso de su anfitrión en `L`, o cero si la recta del par no corta a `L` en un punto de la configuración.

1. **Dos pesos de base.** Si a lo sumo un punto de `R` tiene peso distinto del resto y hay a lo sumo dos pesos de base entre todos los pares, hay una pila anidada que borra solamente `R`. No se impone ninguna cota a los pesos ni a sus multiplicidades.
2. **Diagonales.** Para pesos de `R` cualesquiera hay otra condición suficiente. Ordená `R` por peso decreciente desde el segundo punto. Por cada peso positivo `g` contá cuántas etiquetas distintas `2t−s−3` aparecen en los pares `s<t` de base `g`. Alcanza con tener en `L` al menos esa cantidad de puntos de peso `g`. En particular bastan `2k−3` copias de cada peso positivo usado como base, sin limitar cuántos pesos distintos hay.

Son pilas `(P1)` en un eje. Los dos resultados admiten puntos libres de cualquier peso y cualquier patrón de fusiones. Ambos cubren casos de [RL, §6.6](../../avances-2026-12-04/w2-fichas/RESULTADO.md) y permiten también pesos de la recta mayores que los exteriores. Queda abierta RL en general. El orden de los puntos de la recta puede cambiar entre etapas, como en el Teorema LU de esa nota.

## 1. Ordenar por pesos de base

Fijá un orden `r_1,…,r_k` de los puntos exteriores. En la etapa `s` hay una ficha por cada `t>s`, con peso `a(r_t)`. Su clase contiene el anfitrión del par `s,t` si existe. Las demás clases son puntos de `L` solos. Por posición general, ningún anfitrión se usa dos veces en una etapa.

Usá una lista común de lugares. Por cada peso positivo hay tantos lugares de ese peso como puntos de ese peso en `L`. Se pueden agregar lugares de peso cero. En cada fila asigná cada ficha a un lugar diferente de su peso de base. Colocá en ese lugar **la clase verdadera completa**, sin cambiar su anfitrión. En los lugares positivos vacíos de cada peso repartí los puntos sueltos de ese peso. Por conteo alcanzan exactamente. Omití los lugares nulos vacíos.

Sea `D_s(P)` la masa de las fichas de la etapa `s` en un prefijo `P` menos la masa de las de la siguiente en ese mismo prefijo. Si en cada prefijo

```
0 ≤ D_s(P) ≤ a(r_{s+1}),
```

la pila es válida. En efecto, la masa de base del prefijo es idéntica en ambas filas. Dado un corte propio en la fila siguiente, elegí el mismo prefijo arriba. Su masa está en la ventana y sigue siendo propia, porque la masa total de la fila superior supera a la otra en el ancho de la ventana. Es la prueba del [Lema de fichas, §2](../../avances-2026-11-30/herramientas/RESULTADO_4.md) aplicada a lugares de peso fijo cuya identidad puede variar.

## 2. Dos pesos de base

Poné primero el punto exterior excepcional, si existe. Las fichas de todas las filas pesan lo mismo. Basta que entre dos filas de `m` y `m−1` fichas las posiciones elegidas se entrelacen débilmente. Entonces en cualquier prefijo hay en la primera fila tantas fichas como en la segunda o una más.

Los lugares de base no usada pueden quedar al final. Para una base cero creá `k−1` lugares de ese tipo. Si hay un solo tipo, elegí los primeros `m` lugares en cada fila. Tratemos dos tipos `A,B`, con `a ≤ b` lugares respectivamente. Poné `N_0=a+b`. Hay al menos `k−1` lugares por la primera fila. Para cada `m` sea `x_m` el número de fichas de base `A`. Las únicas restricciones que usaremos son

```
max(0,m−b) ≤ x_m ≤ min(m,a).
```

**Lema binario.** En una misma palabra de `a` letras A y `b` letras B se pueden elegir, para cada `m=N_0,…,0`, exactamente `m` posiciones con cualquier cantidad permitida `x_m` de letras A. Las elecciones en filas sucesivas se entrelazan. Cada fila puede decidirse sin consultar las otras.

*Construcción.* Poné `l=⌊(b−a)/2⌋` y `r=b−a−l`. Usá la palabra

```
B^l (BA)^a B^r.
```

Cada casilla ocupa una posición o dos posiciones consecutivas. De cada casilla se elige una sola posición. Las dobles siempre tienen una A y una B. En cada fila las casillas son disjuntas y se leen de izquierda a derecha. Puede haber posiciones sin casilla.

- **De N₀ a b.** Con `c=N_0−m`, agrupá las `2c` posiciones centrales del tramo `(BA)^a` en `c` casillas dobles consecutivas. Todo lo demás queda en casillas simples. Afuera quedan `a−c=m−b` letras A. Podés elegir desde `m−b` hasta `a` letras A.
- **De b a a.** Con `h=b−m`, usá las `a` casillas dobles del tramo `(BA)^a` si `h` es par. Si es impar desplazá ese tramo una posición a la derecha y agrupá como `(AB)^a`. La B adicional existe porque en este caso `b>a`. Usá además las primeras `l−⌊h/2⌋` posiciones y las últimas `r−⌈h/2⌉` como casillas simples. Todas son B. Podés elegir entre cero y `a` letras A.
- **De a a cero.** Partí del tramo de dobles que quedó para `m=a`. Quitá `a−m` posiciones de cada extremo del tramo y agrupá lo restante en `m` casillas dobles consecutivas. Podés elegir entre cero y `m` letras A.

Las recetas coinciden en los extremos comunes.

*Por qué hay entrelazado.* Si `I_i` son las casillas de una fila y `J_i` las de la siguiente, basta que

```
max I_i ≤ min J_i ≤ max J_i ≤ min I_{i+1}.
```

En el primer tramo, cada nueva doble toma el final de una casilla anterior y el principio de la siguiente. Esto vale también para la primera doble, que se forma a partir de dos simples. Las simples que persisten a la izquierda coinciden con `I_i` y las de la derecha con `I_{i+1}`.

En el segundo tramo, el desplazamiento a la derecha elimina una simple del extremo derecho. Cada doble nueva empieza en el final de su doble anterior y termina en el inicio de la siguiente, o antes de la primera simple de la derecha o en ella. El desplazamiento a la izquierda es simétrico y elimina una simple del extremo izquierdo. Las simples supervivientes vuelven a coincidir con el extremo correspondiente. En el tercer tramo cada doble nueva une el final de una doble con el principio de la siguiente. Esto verifica las desigualdades en los tres tramos. ∎

Usá la parte de la construcción que empieza en `m=k−1`. En cada fila elegí exactamente la cantidad de letras A requerida y asigná las fichas dentro de cada tipo en cualquier orden. La sección 1 da la pila. Esto cubre, en particular, todos los patrones con dos pesos de anfitrión y todas las posiciones presentes, o con un único peso de anfitrión y posiciones ausentes arbitrarias.

## 3. Diagonales para pesos exteriores arbitrarios

Elegí el primer punto de `R` libremente y ordená los demás por peso no creciente. A cada par `1 ≤ s<t ≤ k` de base `g` asignale el lugar

```
(d,g)  con  d = 2t−s−3.
```

Cada par de valores distintos `(d,g)` usa un lugar. Para `g>0` estos lugares existen por hipótesis. Para `g=0` se crean los necesarios. Ordená los lugares por `d` creciente, desempate arbitrario, y dejá los sobrantes al final.

En la fila `s`, las fichas en orden de `t` creciente ocupan las etiquetas `s−1,s+1,s+3,…`. En la fila siguiente ocupan las etiquetas `s,s+2,…`, estrictamente intercaladas. En cada prefijo se da una de dos posibilidades.

- Si ambas filas tienen `i` fichas, la diferencia de pesos es `a(r_{s+1})−a(r_{s+i+1})`, también para `i=0`. Está entre cero y la ventana por el orden de borrado.
- Si la primera tiene una ficha más, la diferencia es exactamente `a(r_{s+1})`.

La sección 1 concluye. Como `0 ≤ d ≤ 2k−4`, bastan las multiplicidades anunciadas.

## 4. Controles propios

[control.py](control.py) comprueba la disponibilidad de cada tipo y las desigualdades entre los extremos de las casillas para todo `1 ≤ N_0 ≤ 55`, todo `a ≤ b` y todo `m`. Son 30.449 filas. También genera configuraciones en posición general, con y sin anfitriones ausentes, y arma las clases verdaderas de cada pila. Usa el verificador previo de las clases, cortes e ideales completos.

| Construcción | Pilas válidas | Ideales completos con masa hasta 50 |
|---|---:|---:|
| Dos pesos de base | 300 | 118 |
| Diagonales | 300 | 91 |

No hubo fallas. Las pruebas son combinatorias. Estos controles no son una revisión independiente. Se reproducen con `python3 -B control.py` desde esta carpeta, mediante la cola de cómputo en la Mac de trabajo.
