# Dejar vivo al anfitrión de la terna

7 de diciembre de 2026. Ningún humano revisó este texto.

Damos una construcción de un eje para una familia con una recta exterior de tamaño arbitrario y dos exteriores más. Para una terna incluye regiones de los patrones 147 y 149 de [c3a](../ternas/RESULTADO.md) y de 127 y 142 con dos fusiones. Empezamos por precisar cuándo se puede borrar al anfitrión de la terna justo antes de pasar a los exteriores.

## 1. El último anfitrión de L

Sean T tres puntos colineales, con pesos `a≤b≤c`, y dos puntos exteriores más d,e de pesos `D≥E`. La única terna colineal en R es T. Sea X el anfitrión común de T y de la pareja de. Si después de borrar los demás puntos de L se borra X, esa fila admite una cola de escaleras puras sobre R **si y solo si**

```
c ≥ E   o   D ≥ a+b.
```

Podemos reflejar todas las filas para que el único corte de X sea `a+b+c`.

* Si `c≥E`, borrá el punto de peso c con clases de pesos `[a+b,E,D]`. Las diferencias son c y `c−E`. Los otros cuatro están en posición general. Borrá un máximo y abrí las clases en orden, como en [la cola de gp5](../gp5/RESULTADO.md).
* Si `D≥a+b`, borrá d con fila `[c,a,b,E]`. Los tres cortes tienen diferencias `a+b,b,0`. Borrá e con fila `[c,a,b]`. Queda T.
* Si `c<E≤D<a+b`, borrar un punto de T de peso t deja tres clases, todas de peso mayor que t. Los dos cortes distan más que la ventana. Al borrar d o e, llamá H al peso borrado y J al del otro. La última clase de esa fila debe pesar al menos J, pues el último corte no puede superar `a+b+c`. Así que el otro exterior va último. La primera clase pesa a lo sumo c y la diferencia al corte de X es al menos `a+b>H`.

Esto describe la posibilidad de completar la fila de X. La compatibilidad con el prefijo anterior es una condición aparte.

## 2. Cadena de cruces

Ahora T puede tener cualquier tamaño `n≥3`. Sus puntos son `t_1,…,t_n`, de pesos `w_1≤…≤w_n=C`. Sean `D≥E≥C`. El conjunto exterior es `R=T∪{d,e}`, con T como única recta de tamaño al menos tres. En L hay un anfitrión X de T. La pareja de puede estar alojada en X o en otro punto Y de peso arbitrario. L puede tener cualquier cantidad de puntos libres.

Elegí un número par f con `0≤f<n`. Los demás anfitriones son los siguientes, en el orden en que se borrarán.

1. Los privados que alojan solo `e t_i`, con i de n a `f+1`.
2. Los que alojan simultáneamente `d t_i` y `e t_(f+1−i)`, con i de 1 a f.
3. Los privados que alojan solo `d t_i`, con i de `f+1` a n.

Para cada centro anotá `α,β` como los pesos de las parejas de d y e dentro de T, usando cero cuando falta la pareja. Entre dos centros consecutivos se cumple `α≤α'` y `β≥β'`. Basta que **el peso del segundo** sea al menos

```
min(C, α'−α+β−β').
```

Si los dos valores se intercambian, basta `α'−α`. El primer anfitrión puede pesar cualquier cosa. En particular, para `f=0` solo se requieren brechas entre pesos consecutivos de T en cada bloque y `w_1` al pasar del primero al segundo. Con fusiones siempre basta C. Para n=3, f=0 da los patrones completos 147 y 149. Con f=2, cuando el tercer punto es un máximo de T, se obtienen 127 y 142.

### Las filas y sus cortes

Usá siempre

```
[L restante, d con su pareja, resto de T por peso creciente, e con su pareja].
```

Para comparar los prefijos posteriores a la clase de L, añadí dos ceros a la lista de pesos de T. Reservá α al principio y β al final, en cada caso retirando una sola copia de la lista. Los ceros interiores no crean nuevos valores de cortes. Después de d y de j términos interiores, la contribución al prefijo además de L y D es

```
F_j(α,β) = α + suma de los j menores de la lista sin α ni β,     0≤j≤n.
```

Esta suma es el mínimo de las sumas de `j+1` términos que incluyen la copia reservada α y excluyen la copia reservada β. Al aumentar α de una copia a otra, con β fija, el mínimo sube entre cero y el aumento de α. En efecto, el cambio de la copia obligatoria se compensa intercambiando esas dos copias cuando hace falta. Al disminuir β, con α fija, la cota es análoga por exclusión. Se puede pasar de un par a otro cambiando un extremo a la vez, salvo si se intercambian ambas copias. En ese caso la lista interior queda igual y el aumento es exactamente `α'−α`.

Además, entre dos pares de extremos cualesquiera la diferencia absoluta de esos mínimos es a lo sumo C. El mínimo irrestricto usa los `j+1` menores. Si falta α o aparece β, un único intercambio basta para satisfacer las dos restricciones. Cuesta a lo sumo C.

Por lo tanto `F'_j−F_j` está entre cero y el peso h del segundo centro. El corte anterior menos el posterior vale `h−(F'_j−F_j)`, dentro de la ventana. El corte justo después de L tiene diferencia h. Los ceros añadidos repiten cortes internos entre los bloques de d y e, incluso al principio o al final del resto de T.

### El final con X vivo

Escribí c por `t_n` y V por los puntos de T salvo c, en orden creciente, cada uno suelto. La última fila del bloque 3 es `[L restante,dc,V,e]`, con dc reunidos. Hay tres posibilidades.

| Alojamiento de de | Filas que faltan en orden |
|---|---|
| X | d con `[Xe,c,V]`, e con `[X,c,V]` |
| Y de peso `y≤D` | d con `[X,Ye,c,V]`, e con `[X,Y,c,V]`, Y con `[X,c,V]` |
| Y de peso `y>D` | Y con `[X,de,V,c]`, d con `[X,e,V,c]`, e con `[X,V,c]` |

En el primer caso, en el salto a d sirven las diferencias `D+C−E` y `D−E`. El corte después de dc se usa dos veces. En el segundo se agrega el primer corte después de X con diferencia y. En el tercero el salto a Y usa `y` e `y+C−E`. Todas caen en la ventana correspondiente. Los saltos restantes quitan un punto de una clase o de la lista, con diferencias cero o el peso borrado. En los tres casos queda la recta `T∪{X}`.

La pila comienza en L. Los puntos libres se agregan por [E2, caso P2](../../avances-2026-11-30/herramientas/RESULTADO_2.md). Esto prueba el enunciado.

## 3. Control y alcance

[control.py](control.py) verifica las clases, el rango final y las ventanas en 2.400 configuraciones con `3≤n≤12`, todos los f pares permitidos, los tres finales y con o sin un punto libre. En 42 de ellas arma los ideales completos, 174.550 monomios en total, y comprueba cierre, pureza y vector h con [el verificador de paredes](../paredes/control.py). Pasaron todos los controles. En la Mac de trabajo se reproduce en esta carpeta con `python3 -B control.py` mediante la cola.

[rayos_c3a.py](rayos_c3a.py) propone órdenes de borrado para el buscador G1 de los diez patrones completos. Extiende la regla de ordenar los cruces a situaciones sin las hipótesis de la prueba. En esas situaciones el buscador debe validar las filas antes de aceptar cada propuesta. Este argumento no cubre por sí solo todo c3a.
