# Dos pesos exteriores y cualquier cantidad de parejas grandes

7 de diciembre de 2026. Codex. Ningún humano revisó este texto.

**Teorema.** Sean L una recta y R su complemento en posición general. Si hay a lo sumo dos pesos exteriores y cada anfitrión pesa al menos lo que pesa el segundo exterior más pesado, existe una pila anidada de un eje. Los puntos libres de L pueden pesar cualquier cosa.

El [caso de pesos iguales o con una excepción](../iguales/RESULTADO.md) incluye la situación en que el máximo es único. Con menos de tres exteriores tampoco hace falta cota. Probamos directamente el umbral del máximo A para dos pesos `A>B`, con multiplicidades arbitrarias.

## Preparación

Borrá los anfitriones de L antes que los exteriores. Cada fila tiene los rayos exteriores y, al final, la clase restante de L cuando la haya. En cada fila completá los puntos sueltos arbitrariamente en parejas ficticias, dejando uno solo si el total exterior es impar. Al leer la fila real, abrí cada pareja ficticia en sus dos puntos. En las palabras que siguen, cada letra es el peso de un punto y los pares consecutivos indicados son parejas reales o ficticias. Cuando se intercambian puntos de igual peso se asignan a cada bloque los integrantes de la pareja correspondiente.

En una transición se pide, para cada corte posterior b, un corte anterior en `[b,b+A]`. El total de los exteriores siempre está disponible en la fila anterior, pues queda al menos el anfitrión siguiente. Esto permite usar el extremo derecho de la última pareja incluso si es el total.

## Cantidad par de exteriores

El exceso de parejas homogéneas de la letra mayoritaria sobre las de la minoritaria es la mitad de la diferencia de las multiplicidades. Poné ese número fijo de parejas mayoritarias al comienzo. Restan cantidades iguales, digamos m, de cada letra. Hay t parejas AA, t parejas BB y `m−2t` parejas mixtas. Ordená las filas por t decreciente y usá, tras el prefijo común, la palabra

```
(AA BB)^t (AB)^(m−2t).
```

Compará las sumas de los primeros j puntos de dos palabras sucesivas. En cada tramo donde difieren, la anterior dice `AA BB` y la posterior `AB AB`. Las diferencias de prefijos son `0,A−B,0,0`. En particular, en todo índice par hay un corte anterior y la diferencia es admisible. En un índice impar la diferencia es cero. Si el corte anterior falta porque sería interior a una pareja real, avanzá un punto hasta el índice par siguiente. El costo es como máximo A. Esto incluye los cortes introducidos al abrir parejas ficticias.

## Cantidad impar

Sean U la letra más numerosa y V la otra, en cantidades `m+2d+1,m`, con `m≥1`. U puede ser la más liviana. En toda fila se pueden sacar d parejas UU como prefijo fijo. Quedan `m+1` copias de U y m de V, con un punto suelto de la preparación.

* Si el suelto es V, hay una pareja UU. Reservá para el final `V | UU`.
* Si el suelto es U y hay alguna pareja mixta, reservá `VU | U`.
* Si el suelto es U y no hay pareja mixta, m es par. Llamá excepcional a esta fila.

Las filas ordinarias terminan con la misma palabra `VUU`. Antes de esa terna quedan `m−1` copias de cada letra. Ordená ese tramo y las filas ordinarias como en el caso par. En la terna final, cualquier corte pedido que falte en la fila anterior se alcanza avanzando un único punto, porque los únicos bloques son puntos y parejas.

Poné todas las excepcionales primero, con palabra `(AA BB)^(m/2) U` después del prefijo fijo. Entre excepcionales vale la comparación de palabras idénticas. Si se pasa de una excepcional a una ordinaria, esta última tiene al menos una pareja mixta en el tramo par, pues `m−1` es impar. Separá su última pareja AB junto con la terna final. En la excepcional separá las últimas dos parejas y el suelto. Todo lo anterior se compara por el caso par. Quedan cinco puntos.

| Mayoritaria | Anterior | Posterior | Diferencias de prefijos, con Δ = A−B |
|---|---|---|---|
| U = A | AA BB A | AB BAA | 0, Δ, Δ, 0, 0 |
| U = B | AA BB B | AB ABB | 0, Δ, 0, 0, 0 |

En la fila anterior solo pueden faltar los cortes primero y tercero. Para el primero basta avanzar A. Para el tercero se avanza B y aun en el peor caso `Δ+B=A`. Esto prueba todas las inclusiones.

Se completa con [la unión al máximo](../iguales/RESULTADO.md) y se anteponen los libres por [E2, P2](../../avances-2026-11-30/herramientas/RESULTADO_2.md). Con un anfitrión o ninguno se aplica directamente la construcción con libres de [la revisión](REVISION.md). La prueba no limita cuántas parejas pesan más que A en una fila.

## Control

Una segunda instancia de Codex revisó por lectura la prueba, incluidas la reserva de la terna, la transición excepcional, la unión al máximo y la extensión libre. El [control numérico y simbólico del autor](comprobar_binarios.py) enumeró 2.114 perfiles de parejas completadas, con 3 a 30 exteriores. Verificó 8.834 transiciones y 207.452 pedidos, sin fallas. En cada transición solo ofreció los cortes de las parejas completas de la primera fila y pidió todos los prefijos de puntos de la segunda, incluido el total.

Para cada pedido el control exige un mismo corte testigo cuyas diferencias en número de puntos y en número de letras A pertenezcan ambas a `{0,1}`. Como esas cantidades son los coeficientes de B y de `A−B`, la diferencia de masas queda en `[0,A]` para todos los pesos a la vez. Se reproduce en esta carpeta con `python3 -B comprobar_binarios.py` mediante la cola en la Mac de trabajo.
