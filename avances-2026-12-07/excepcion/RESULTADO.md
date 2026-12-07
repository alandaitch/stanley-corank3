# Stanley con un peso exterior excepcional

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea `N=L∪R` simple de rango tres, con `L` una recta y ninguna terna colineal en `R`. Supongamos que todos los puntos de `R` salvo a lo sumo uno pesan lo mismo. Entonces `h(N(a)^*)` es una O-sucesión pura. El tamaño de `R`, los pesos enteros positivos de `L` y el peso excepcional son arbitrarios.

La prueba usa hasta tres ejes. Para la [versión de un eje](../iguales/RESULTADO.md) con una excepción tenemos una condición suficiente sobre los pesos de los anfitriones.

## La base

Para `k=|R|≤2` alcanza la pila de un eje que borra los exteriores. Supongamos `k≥3`. Llamemos `e` al punto excepcional, `x` a su peso, `w` al de los otros puntos y `V=x+(k−1)w`. Reservamos las letras mayúsculas `X,Y,Z` para los ejes.

Sobre `R` solo, formá una pila por `Y` que borre primero `e` y luego puntos ordinarios hasta dejar dos. Cada fila tiene clases individuales de peso `w` y los cortes se anidan. La etapa `s=1,…,k−2` ocupa la franja

```
C_{s−1} ≤ Y < C_s,     C_0=0,     C_s=x+(s−1)w.
```

Al proyectar a lo largo de `X` o de `Z`, la extensión de la franja en la coordenada restante es `V−C_s−w`. En efecto, ambos extremos de cada fila pesan `w`.

## Dos listas de la recta

Los rayos de un punto de `L` sobre `R` son pares disjuntos y puntos sueltos. Destiná al eje `X` los puntos donde `e` tiene pareja y al eje `Z` los demás. Para cada lista, ordená los puntos de afuera hacia adentro por cantidad creciente de pares ordinarios `p`. Colocá primero el rayo de `e`, luego los pares ordinarios, después los sueltos ordinarios y al final la clase de la recta residual cuando existe.

Sea `ε=1` para la lista `X` y `ε=0` para la lista `Z`. Los prefijos de rayos miden `x+iw`, con

```
i = ε, ε+2, …, ε+2p, ε+2p+1, …, k−1.
```

Estas listas de prefijos tienen dos propiedades.

1. Dentro de una misma lista, todos los cortes del vecino interior aparecen en el exterior. El total `V` es un corte propio cuando queda algún punto de la recta.
2. Para cada `s=1,…,k−2` aparece al menos uno de los índices `s−1,s`. La lista empieza en cero o uno y avanza de a lo sumo dos. Por lo tanto hay un corte `M` con `C_s ≤ M ≤ C_s+w`. Es propio aun sin clase residual, porque su índice es menor que `k−1`.

## Incorporación por las paredes

Aplicamos [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) de adentro hacia afuera. Si la proyección del ideal existente a lo largo de un eje cabe en la escalera de la contracción por el punto que se agrega, se anteponen por ese eje tantas capas de la escalera como indica su peso. Se obtiene un ideal puro con la función de Hilbert correcta. Siempre queda rango tres pues está presente `R`.

Primero incorporá la lista `X`. Para el primer punto, la pared de corte `M` tiene lados `M` en `Y` y `V−M` en `Z`. Cubre la franja `s` de la proyección por la segunda propiedad. Para cada incorporación siguiente por el mismo eje, la proyección es la escalera del último punto incorporado. Sus cortes coinciden con cortes de la nueva escalera y la masa total crece. Basta la primera propiedad.

Después incorporá la lista `Z`. Sea `D` la masa de la lista `X`. La base se trasladó en `D` por `X`, y los rectángulos de corte `M` ganaron exactamente `D` en ese eje. Cubren la proyección trasladada por la misma desigualdad. Si `D>0`, los bloques incorporados por `X` satisfacen `X<D` e `Y<V`. Los cubre el corte propio `V` de la nueva pared porque queda la clase de la recta de masa `D`. Dentro de la lista `Z` vuelve a bastar la primera propiedad. Una lista vacía se omite. ∎

El mecanismo de [dos listas sobre una recta](../../continuacion-ponderada/raiz/DOS_LISTAS_EN_UNA_RECTA.md) y las [cadenas de CW″](../../avances-2026-12-05/cubrimiento/RESULTADO.md) son antecedentes. Aquí la base solo contiene a `R`. La elección explícita del primer borrado da las dos proyecciones requeridas con los órdenes de rayos prescritos.

## Verificación

Otra instancia revisó la prueba desde W1 y construyó de manera independiente 832 ideales completos. Comprobó 5.427 paredes, cierre, pureza y función de Hilbert por conteo de subconjuntos generadores. Los 832 casos pasaron, incluidos 467 con las dos listas no vacías. [Informe y programa](REVISION.md).
