# Pesos exteriores iguales y una excepción en un eje

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea `N = L ∪ R` simple de rango tres, con `L` una recta y `R` en posición general (ninguna terna colineal). Si los puntos de `R` pesan lo mismo, vale la Conjetura A literal para cualquier tamaño de `R` y todo peso entero positivo en `L`. Se admite también un punto excepcional de peso `x` entre los exteriores de peso `w` si cada anfitrión pesa al menos

```
min(w, x, |x−w|).
```

Un anfitrión es un punto de `L` colineal con dos exteriores. Los puntos libres pueden pesar cualquier cosa. El [resultado para Stanley por tres ejes](../excepcion/RESULTADO.md) cubre una excepción sin cota.

## Construcción

Cuando `k = |R| ≥ 3`, borramos toda la recta primero. El rango permanece igual a tres porque quedan los puntos de `R`. La fila de cada pivote de la recta consta de sus rayos exteriores, que son pares disjuntos y puntos sueltos, y luego la clase de la recta residual cuando no está vacía. En una transición entre pivotes de la recta, la fila anterior siempre tiene un corte propio de valor `a(R)`. El [Lema 4](../../RESULTADO.md) pide para cada corte propio posterior `b` un corte propio anterior entre `b` y `b + h`, donde `h` es el peso del pivote posterior.

**Pesos iguales.** Borrá por cantidad creciente de pares `p`. En cada fila poné los pares primero. Los cortes interiores a la masa de `R` son los múltiplos `jw` con `1 ≤ j ≤ k−1`, excepto los de índices

```
1, 3, …, 2p−1.
```

Al aumentar `p` solo se pierden cortes. Cada demanda tiene testigo idéntico, incluido el total exterior si se pide. El argumento admite anfitriones que reúnen varios pares, secantes sin anfitrión y puntos libres. Así se evita la condición de entrelazado [HI](../hi/RESULTADO.md) para el orden de borrado contrario.

**Unión a la cola, para pesos arbitrarios.** Borrá un exterior de peso máximo `M`. Abrí los rayos del último pivote de la recta en el mismo orden y omití ese exterior. En los bordes de rayos la diferencia con el corte anterior es cero o `M`. Si se abre un par anterior al rayo del máximo, el borde derecho del par da una diferencia igual al peso de su segundo punto. Si es posterior, el borde izquierdo da `M` menos el peso de su primer punto. Esos bordes son propios porque en el primer caso el rayo del máximo queda después y en el segundo queda antes. En el rayo del máximo queda a lo sumo un punto. Borrá luego el primer punto de la fila en cada paso hasta dejar dos. Las contracciones tienen clases individuales por posición general. Es la unión usada en [gp5](../gp5/RESULTADO.md).

Para `k=1` borrá el único exterior. Para `k=2` borrá ambos exteriores. Si su par tiene anfitrión, ponelo primero en ambas filas. Si falta, poné la ficha exterior sola al principio de la primera fila. El orden de la recta se conserva y los cortes correspondientes difieren en el peso de la ficha. Esto cubre los tamaños pequeños para todo peso.

## Un exterior excepcional

Supongamos `k ≥ 3`. Escribí `d` para el número de pares ordinarios de cada anfitrión, `b=1` cuando el excepcional tiene pareja y `b=0` si está solo. Entonces `p=d+b`. Usá la construcción que corresponda al menor de los tres umbrales. Los libres se pueden anteponer al final de la construcción por [E2, P2](../../avances-2026-11-30/herramientas/RESULTADO_2.md). Si todos son libres basta repetir el mismo orden de los exteriores.

1. **Umbral `|x−w|`.** Ordená por `p` creciente y en los empates poné primero `b=1`. En cada fila van los pares ordinarios, el rayo excepcional y los sueltos ordinarios. En la grilla por cantidad de puntos faltan los mismos índices impares de la prueba homogénea. El final del rayo excepcional está en `2p+1−b`, índice no decreciente. Para un mismo índice solicitado, la diferencia anterior menos posterior vale cero o `x−w`. Si `x<w`, invertí los rayos en cada fila manteniendo al final la clase de la recta. Los complementos en `a(R)` invierten ese signo.
2. **Umbral `x`.** Ordená por `d` creciente y luego por `b` creciente. Usá los mismos rayos sin invertir. Con `d` fijo solo se suprimen cortes. Al subir de `d` a `d'`, cada corte inicial pedido `jw` con `j` par hasta `2d'` tiene testigo idéntico hasta `2d`. Después sirve `jw+x`, ya alcanzado en la fila previa, posiblemente en el corte total. Desde el final del rayo excepcional siguiente, todos los cortes pedidos son `jw+x` con `j ≥ 2d'` y coinciden.
3. **Umbral `w`.** Ordená por `b` creciente y luego por `d` creciente. Van pares ordinarios, sueltos ordinarios y por último el rayo excepcional. Dentro de cada grupo hay inclusión. En el único cambio posible de grupo se piden antes del rayo excepcional cortes `jw` con `j ≤ k−2`. La fila anterior recorre los `k−1` ordinarios con pasos de uno o dos, así que ofrece `jw` o `(j+1)w`. El total exterior vuelve a coincidir.

Aplicá la unión al máximo. ∎

**Alcance del umbral.** Con tres exteriores de pesos `w,w,x`, poné dos anfitriones de peso `h`, uno del par ordinario y otro de un par mixto. Si se borra primero toda la recta, los dos perfiles de rayos son `(2w,x)` y `(w+x,w)`. Aun permitiendo la clase de la recta en cualquier posición y ambos órdenes, se necesita `h ≥ min(w,x,|x−w|)`. La [revisión, §2](REVISION.md) enumera los cortes y prueba la necesidad. Esto limita ese orden de borrado. El caso de tres exteriores tiene otras pilas.

## Dos extensiones

- Si los vectores de cantidades de pares por tipo de pesos forman una cadena componente a componente, la misma inclusión da una pila para cualquier peso de la recta. Tomá una plantilla de parejas de un vector máximo. Conservá en cada fila las primeras parejas de cada tipo que indique su vector y abrí las demás. El multiconjunto de pesos permite asignar los rayos verdaderos. Al crecer el vector se pierden cortes.
- Si hay dos pesos exteriores `W>w` con multiplicidades arbitrarias y cada anfitrión pesa al menos `W+w−1`, ordená los pivotes por cantidad creciente de pares de peso `2W` y poné esos pares al principio. Hasta el final de esos pares en la fila anterior se encuentran los mismos cortes pedidos. Después los saltos anteriores miden a lo sumo `W+w`. El primer corte que alcanza el pedido se pasa a lo sumo en `W+w−1`, por integridad. La fila anterior llega al total exterior.

## Respaldo

Una segunda instancia revisó la construcción homogénea, la unión al máximo y el umbral de la diferencia. Aportó los otros dos umbrales, el ejemplo de necesidad y las extensiones. El autor de esta nota revisó esos argumentos verificando los prefijos y los casos extremos. El [control separado](REVISION.md) comprobó 99.372 transiciones, 103.740 uniones al máximo y 1.728 casos de la obstrucción. Las pruebas son combinatorias.
