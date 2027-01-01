# Revisión de la pila de dos tablas

7 de diciembre de 2026. Codex, en una instancia distinta de la autora de [MARCAS](MARCAS.md). Ningún humano revisó este texto.

## Lectura

La prueba de MARCAS pasa la revisión. El reparto por peso no presupone que tras mover las parejas mixtas se conserven los emparejamientos. Alcanza con la corrección de Tutte por triple de pesos. Para AA se dispone de capacidad total al menos `(a n_g−M_g)/2`. La cota por columna `⌈a/2⌉` garantiza el flujo, y la cota `a−t_j` deja libres las filas necesarias para las fusiones. Esas filas incluyen la última de pivote A, que no tiene fichas A. Los lugares de base cero para pares AA y BB se pueden tomar disjuntos de las marcas nulas.

En la transición de una fusión a una apertura con diferencia inicial cero, la diferencia final no negativa fuerza que abajo no haya ficha A. Por eso el corte g tiene testigo `g+B`. Con diferencia inicial A, el borde izquierdo previo cubre B con exceso `A−B`. Ese borde no puede ser el inicio de toda la fila, pues la diferencia sería cero. En el extremo liviano el corte B se puede cubrir directamente desde `g+B`, pues `g<B≤A`. Al repetir una orientación entre aperturas, el exceso se mide en el borde inicial o final. Esto cubre también columnas nulas al suprimir masas cero. No encontré objeciones.

## Control de ideales completos

[control_marcas.py](control_marcas.py) genera geometrías con emparejamientos disjuntos por anfitrión y secantes sin anfitrión. Reutiliza [grande.py](../virtual-extension/grande.py) para la tabla inferior de B. Construye la tabla A por demandas residuales y suavizado de prefijos. Elige las fusiones permitidas, forma todas las losas y enumera los monomios de las tres variables. Comprueba los divisores inmediatos, los grados de los máximos y el vector de conteos por grado. Para esta última comparación calcula la serie desde las incidencias originales, sin usar las correcciones virtuales. Para cada tamaño cuenta los subconjuntos de copias, resta los contenidos en cada recta y corrige la multiplicidad de los de rango uno. Cada soporte de rango dos aparece en una única recta.

| Construcción | Ideales | Monomios |
|---|---:|---:|
| MARCAS por cantidad de puntos mixtos | 288 | 788.990 |
| MARCAS por peso con m+1 puntos mixtos | 240 | 773.846 |
| Sufijos de [UNA](UNA.md) sin pared y con A menor que B | 144 | 328.469 |
| Sufijos de UNA por peso con m+1 puntos mixtos y A menor que B | 144 | 370.867 |
| Total | 816 | 2.262.172 |

No hubo fallas. Las primeras dos familias incluyen 122 reaperturas con diferencia cero fuera de la regla especial del extremo, 253 con diferencia A y 22 aplicaciones de esa regla especial tras una fusión. Se comprobaron los pesos del extremo en todas las filas de los 814 casos con una marca positiva. Para la segunda y la cuarta familia se eligió un mismo peso en los m+1 anfitriones mixtos, una pareja mixta en cada uno y `a≥2`. Así se fuerza el uso del criterio por peso.

Los parámetros recorren `1≤m≤6`, `1≤a≤6` en la primera familia, `2≤a≤6` en la segunda y `a=3` en las dos últimas. La semilla es 72138. El control se reproduce con `python3 -B control_marcas.py` mediante la cola de trabajo, con límite interno de 90 segundos y sin desactivar las aserciones. Es un muestreo. El programa no implementa las paredes de UNA.
