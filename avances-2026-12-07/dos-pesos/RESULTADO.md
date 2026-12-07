# Dos pesos excepcionales fuera de la recta

7 de diciembre de 2026. Codex a pedido de Alan Daitch. Ningún humano revisó este texto.

**Proposición.** Sea `N=L ∪ R` simple de rango tres, con `L` una recta y `R` en posición general. Sean `X,Y` dos puntos de `R`, de pesos `x,y`. Los otros `r ≥ 1` puntos exteriores pesan `w`. Si cada anfitrión pesa al menos

```
min(|x−w|, |y−w|),
```

vale la conjetura de Stanley. Se permiten todos los emparejamientos, incluso una pareja `XY`, secantes sin anfitrión y puntos libres de cualquier peso. Se usan tres ejes. No se concluye la Conjetura A literal.

Intercambiando los nombres de las excepciones, basta considerar la cota `|x−w|`. No se impone ninguna desigualdad entre `x,y,w`. El argumento usa dos listas sobre un núcleo uniforme, como en el [caso de una excepción](../excepcion/RESULTADO.md). Aquí los órdenes iniciales de ambas listas deben ser compatibles. Para lograrlo se eligen por separado el orden de borrado y el de las clases en el núcleo.

## 1. Dos listas y una posición reservada

Los rayos de cada punto de la recta en `R` son pares disjuntos y puntos sueltos. Llamá A a la lista donde `Y` está suelto y B a la lista donde tiene pareja. La primera incluye los puntos libres. Se ordenan de afuera hacia adentro, es decir, en sentido de borrado. La fila terminal de una lista es la última que se borra en ella. Las listas vacías se omiten.

Reservá el rayo de `Y`. Quedan `r+1` puntos en A y `r` en B. En cada lista se usa una grilla por número de puntos **sin** el rayo reservado. En esta grilla sea `p` la cantidad de pares. Para el orden de borrado usá `p` creciente y, en los empates, estas tres categorías en orden:

1. `X` está en un par de la grilla.
2. `X` está en el rayo reservado, lo que ocurre solo en la eventual fila `XY`.
3. `X` está suelto en la grilla.

En cada fila poné los pares primero y los sueltos después. Cuando `X` está en la grilla va en el último par o en el primer suelto, según corresponda. En el **último grupo de perfil idéntico** de cada lista, si `X` está en la grilla, llevá su rayo al final de la grilla, incluso cuando es un par. El perfil es la pareja formada por `p` y la categoría.

**Inserción del rayo reservado.** Distinguimos dos casos.

- **Caso F.** La fila `XY` existe y es terminal de B. En ambas listas insertá siempre el rayo de `Y` al final.
- **Caso T.** En cualquier otro caso, sea `t=2p_0` si existe la fila `XY` de parámetro `p_0`, y `t=0` si no existe. Insertá siempre el rayo de `Y` tras `t` puntos de la grilla. Cuando existe `XY`, en B queda después de ella un perfil de categoría 3 con el mismo `p_0` o un perfil con más pares. En particular `t≤r−1`. Si la categoría terminal de B es 1, se tiene `t≤r−2`.

La inserción en T está definida en todas las filas. Los índices pares son bordes de rayos en el orden de pares primero. Si se ha movido un par terminal de `X` al final, solo podría perderse el penúltimo índice de la grilla. El límite `t≤r−2` en B cuando se mueve un par, y `t≤r−1` en A, lo excluyen.

Si `x<w` invertí finalmente el orden de todos los rayos. La clase de los puntos restantes de la recta, cuando existe, va al final, sin participar de la inversión.

## 2. Comparación dentro de una lista

Trabajá primero antes de invertir. Reemplazá provisionalmente el peso de `X` por `w`. En la grilla comprimida faltan los cortes de índices impares hasta `2p−1`. Por ello al avanzar en la lista solo se pierden cortes. El cambio del grupo terminal no rompe la inclusión. Si el rayo llevado al final es un par, todo perfil anterior distinto tiene a lo sumo `p−1` pares, porque la categoría 1 es la primera en cada empate. Los `p−1` pares iniciales permanecen y los demás puntos se agrupan al final en un único par tras los sueltos. Si el rayo movido es un suelto, los índices no cambian.

El rayo reservado está en un borde común y tiene masa provisional constante en cada lista. Los cortes de rayos de cada fila posterior siguen incluidos en los anteriores. Al recuperar el peso real, un prefijo gana `x−w` exactamente si contiene a `X`. La posición de `X` no retrocede. En la grilla comprimida se alcanza al final del par de índice `2p` o en el suelto de índice `2p+1`. La fila especial inserta `X` en el rayo reservado justo después de `2p_0` y antes del siguiente índice, o al final en F. La modificación del grupo terminal que demora el rayo de `X` no lo adelanta.

Así, en los bordes comparados, la diferencia entre corte anterior y posterior es cero o `x−w`. Al invertir, los prefijos se reemplazan por sus complementos en la masa exterior total, y cambia el signo. Cada diferencia queda entre cero y `|x−w|`. Si se pide el corte de masa exterior total, ya está en la fila anterior. Los puntos libres de A están al comienzo y sus transiciones internas usan testigos exactos. Por tanto, el peso exigido al pivote posterior basta.

## 3. Núcleo uniforme y dos ventanas

Sean `W_1,…,W_r` los puntos ordinarios en un orden arbitrario. En expresiones de palabras, `W^j` denota un tramo de `j` de esos puntos en orden. Llamá `T_R` a la masa exterior total. Definí un orden `U` de los exteriores.

| Caso | Antes de invertir |
|---|---|
| F | `W^r X Y` |
| T | `W^t Y W^(r−t) X` |

Si `x<w`, invertí la palabra. Numerá los ordinarios de izquierda a derecha en la palabra definitiva. Las dos filas terminales son agrupaciones de esa palabra por pesos, en rayos de uno o dos puntos. En F la última pareja de B es `XY` antes de invertir. En T la pareja reservada de B es `YW` antes de invertir. En A la letra `Y` queda sola. Cuando un par de `X` está al final de la grilla, su orden interno antes de invertir es `WX`. Las identidades de los ordinarios pueden cambiar entre las dos filas porque la comparación de proyecciones solo usa pesos.

Borrá en el núcleo por el orden `U`, hasta dejar dos puntos, sobre el eje vertical. En cada fila ordená los puntos restantes por la restricción de **otro orden fijo** `V`. Dentro del núcleo hay anidamiento, porque quitar una clase individual en cualquier posición conserva cada corte pedido o lo desplaza en el peso de la clase eliminada.

Tras borrar `s` puntos, sea `C_s` la masa borrada. La losa llega verticalmente hasta `C_s` en anchura. Si los extremos restantes en `V` pesan `a_s,b_s`, sus proyecciones tienen anchuras transversales `T_R−C_s−a_s` y `T_R−C_s−b_s`. Elegimos los ejes horizontales para que la pared A use la primera y B la segunda. Basta entonces encontrar, entre los cortes de las filas terminales, un corte en `[C_s,C_s+a_s]` en A y otro en `[C_s,C_s+b_s]` en B. Esto se exige para `1≤s≤r`.

Si el prefijo de longitud `s` de `U` termina en un borde de rayo, su corte es exacto. Si parte una pareja, basta pagar el peso de la letra siguiente. El final de esa pareja es propio porque al menos dos letras siguen al prefijo. Estos órdenes `V` cubren todos los casos.

- **Si x ≥ w**, tomá `V = X Y W_1 … W_r`. En T, siempre quedan `X` y al menos un ordinario. Los extremos pesan `x,w`. A solo puede pedir `w` o `x`. B pide a lo sumo `w`, salvo si se parte una pareja `WX` al final de la palabra, pero ese corte penúltimo nunca se pide. En F, para `s<r` los extremos vuelven a pesar `x,w`. Los pares de B antes de `XY` son ordinarios. Para `s=r` los extremos pesan `x,y`. B tiene el corte exacto anterior a `XY` y A puede necesitar `x`.
- **Si x < w en F**, tomá `V = W_1 … W_r X Y`. Se elimina `Y` primero. A tiene ahí un corte exacto y B puede necesitar `x`, disponible en el último extremo. Luego ambos extremos pesan `w`.
- **Si x < w en T con t>0 e y ≥ w**, tomá `V = X W_1 … W_r Y`. Se elimina `X` primero. Hasta que se elimine `Y`, A tiene ventana `w` y B tiene ventana `y`, suficiente aun al partir `WY`. Después solo quedan ordinarios.
- **Si x < w en los demás casos T**, tomá `V = X W_r Y W_1 … W_{r−1}`. Tras quitar `X`, mientras queden al menos dos ordinarios los extremos pesan `w,w`. Si `t>0` entonces `t≥2`, de modo que `Y` se elimina con al menos dos ordinarios todavía vivos. En ese caso `y<w`. Si `t=0` la palabra termina en `WY`. Antes de quedar dos puntos nunca se pide partir esa pareja. Al quedar solo `W_r,Y`, el corte para B es exacto y A dispone de `w`.

## 4. Pegado

Aplicá W1 como en el [argumento de las dos listas](../excepcion/REVISION.md). Colocá primero B sobre el núcleo, de la fila terminal a la inicial, y después A en el otro eje horizontal. Para cada pared los prefijos de rayos se miden en el eje vertical. En el primer pegado de A, el traslado de la proyección del núcleo en la dirección de B se compensa con la masa de B en la clase de la recta. Las losas agregadas en B tienen anchura vertical a lo sumo `T_R` y transversal a lo sumo la masa de B. Las cubre el corte `T_R` de A cuando B no está vacía. Los otros pasos usan las comparaciones de la sección 2. Esto da ideal puro y función de Hilbert correcta por [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md).

## 5. Respaldo

Una [segunda instancia de Codex](REVISION.md) revisó la prueba por inclusiones de rectángulos y el criterio W1. El control numérico es de la instancia autora de la prueba.

[control.py](control.py) arma las filas y las incidencias de 1.350 configuraciones con pesos y geometrías seudoaleatorios, de tres a diez exteriores. Comprueba por proyección los rectángulos de las losas posteriores hasta la siguiente losa del mismo eje. Después usa el verificador de ideales de [la biblioteca previa](../../avances-2026-12-02/insercion/gp5_4_ag_lib.py) para validar las clases, armar los 1.350 ideales completos y controlar cierre por divisores, pureza y conteo por grado contra el vector h. No hubo fallas. Los controles incluyen los doce cruces de caso y comparaciones de peso de la tabla, después de elegir los nombres de las excepciones.

| Caso | x ≥ w, y ≥ w | x ≥ w, y < w | x < w, y ≥ w | x < w, y < w |
|---|---:|---:|---:|---:|
| F | 133 | 81 | 24 | 93 |
| T con t=0 | 284 | 117 | 49 | 159 |
| T con t>0 | 154 | 94 | 40 | 122 |

Se reproduce desde esta carpeta con `python3 -B control.py`, mediante la cola en la Mac de trabajo. Las pruebas combinatorias no dependen del muestreo.
