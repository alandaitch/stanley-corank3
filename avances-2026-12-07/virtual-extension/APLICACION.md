# Pilas virtuales con perfiles mixtos regulares

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea `N=L∪R` simple de rango tres. Los exteriores están en posición general. Partí R en dos grupos, a puntos de peso A y m puntos de peso B, con `a,m≥1`. No se requiere que A sea mayor que B. El peso de base de un par exterior es el peso del punto de L que lo aloja, o cero si la secante no tiene anfitrión. Para cada valor g, sea `M_g` la cantidad de pares mixtos de peso de base g.

**Teorema.** Si `a divide a M_g` para todo g, vale Stanley con pesos arbitrarios en L. Basta que se cumpla en uno de los dos sentidos, agrupando por A o por B. La pila es virtual de un eje. Las filas posteriores pueden apartarse de las contracciones de los puntos originales. Por eso la conclusión es sobre la función de Hilbert y no implica la Conjetura A literal.

El caso de una excepción, `a=1`, da otra prueba del [resultado de tres ejes](../excepcion/RESULTADO.md). Con dos o más puntos por grupo se admiten perfiles mixtos constantes, pero también basta que el promedio por peso de base sea entero. Los pesos de la recta pueden ser todos distintos: en ese caso cada anfitrión con pares mixtos debe alojar un par por cada exterior del primer grupo.

## 1. Qué cambios de incidencia preservan el polinomio

Numerá los exteriores en cualquier orden de borrado. Llamá `d_i` a sus pesos y `n` a la masa total. Antes de unir clases, en la fila i poné un lugar por punto de L y una ficha de peso `d_j` por cada `j>i`. El lugar y la ficha empiezan separados. Unir una ficha de peso b a un lugar de peso g reemplaza dos clases por una de peso `g+b`. Se permite una sola ficha por lugar en esa fila. Los lugares vacíos de peso cero se omiten.

Con la variable x del polinomio de Tutte, el [Lema 1](../../RESULTADO.md) da para ese cambio en la contracción de rango dos la diferencia

```
−(x^g−1)(x^b−1)/(x−1)^2.
```

Por borrado y contracción, el aporte de esa fila al polinomio completo se multiplica por `(x^d_i−1)/(x−1)`. En efecto, el polinomio de la restricción siguiente entra con coeficiente uno. Al último exterior le corresponde la contracción sobre L, sin fichas. Se obtiene **por pareja alojada** la corrección

```
−[d_i]_x [b]_x [g]_x,      [v]_x = (x^v−1)/(x−1).
```

Para g cero la corrección se anula. Las filas reales usan exactamente estas uniones porque por posición general dos fichas no pueden caer en la misma clase de una etapa. Se sigue que alcanza con preservar, para cada peso g, las tres cantidades de pares AA, AB y BB de esa base. La posición de cada pareja dentro de su grupo puede cambiar. La conversión a la función generatriz en grados es `y^(n−3) T_N(1,1/y)`. En particular no aparece un factor de traslación dependiente de i en la corrección escrita en x.

Cada fila tiene al menos los dos lugares positivos de L y conserva su masa. Si los cortes se anidan, la unión de losas tiene ideal y pureza por la misma prueba del [Teorema 1](../../RESULTADO.md), que solo usa esas masas y la inclusión. La identidad de polinomios da la cuenta por grados.

## 2. Reservar las columnas mixtas

Borrá primero los a puntos de peso A y después los m de peso B. Para cada g positivo hay `n_g` lugares, tantos como puntos de ese peso en L. Para g cero agregá un lugar por cada par no alojado, más los lugares vacíos que hicieran falta. Escribí `P_g,Q_g` para las cantidades de pares AA y BB de base g.

Reservá en cada grupo de columnas `m_g=M_g/a` lugares. El conjunto X así formado tiene m lugares. En **cada** fila de pivote A poné una ficha B en cada lugar de X. Esto genera exactamente los pares mixtos. Para g positivo la desigualdad

```
2P_g + M_g ≤ a n_g
```

resulta de contar los extremos de peso A en los emparejamientos de los anfitriones de peso g. Para g cero se satisface por la cantidad de lugares agregados. Así, quedan `n_g−m_g` lugares disponibles para repartir `P_g` fichas A a lo largo de las filas.

Para las filas de pivote B, asigná a las columnas las cargas de pares BB de sus anfitriones verdaderos. En las columnas nulas usá una carga uno por cada pareja BB sin anfitrión. Cada carga es a lo sumo `⌊m/2⌋`, y suman `m(m−1)/2`. El [teorema de la primera fila prescrita](RESULTADO.md) entrega un orden de todos los lugares y las filas de fichas B, de longitudes `m,m−1,…,1`. La primera, con soporte X, es la última fila de pivote A. Añadí la fila vacía al final. Las diferencias de prefijos son cero o B en masa.

## 3. Completar el triángulo superior en ese mismo orden

Repartí `P_g` lo más parejo posible en las `n_g−m_g` columnas de base g disponibles. Si no queda ninguna, `P_g=0`. Las cargas obtenidas son a lo sumo `⌈a/2⌉` y suman `a(a−1)/2`. Para `a=1` no falta ninguna ficha.

Para `a≥2` existe una tabla binaria con esas cargas de columna y filas de tamaños `a−1,…,1`. En efecto, la suma de cualesquiera t cargas, si `1≤t≤a−2`, es a lo sumo

```
t⌈a/2⌉ ≤ t(2a−1−t)/2 = (a−1)+…+(a−t).
```

Para `t≥a−1` basta la suma total. Aplica el argumento de flujo de [§2](RESULTADO.md). El suavizado de [§3](RESULTADO.md) entre todas las filas de esta tabla, ahora sin primera fila fija ni cotas (1), conserva filas y columnas y da entrelazado en el orden ya elegido. Agregá una fila vacía y reinsertá las columnas X sin fichas A.

En las primeras a filas, el aporte B a cualquier prefijo es constante. La diferencia entre los aportes A de filas seguidas es cero o A. En el paso a las filas de pivote B ya se agotaron las fichas A. Desde ahí se usa el entrelazado de la sección 2. Las masas de base de los lugares son iguales en todas las filas. Para un corte propio posterior, el mismo prefijo anterior es testigo, con diferencia entre cero y el peso del nuevo pivote. El testigo es propio por la diferencia entre las masas totales. Eliminar lugares vacíos solo suprime repeticiones.

Se cumplen los cortes y las tres cuentas requeridas en la sección 1. Esto prueba el teorema. ∎
