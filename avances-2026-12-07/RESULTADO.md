# Stanley en corrango tres. Estado del 7 de diciembre de 2026

Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**El caso general sigue abierto.** Se trabaja con un matroide simple N de rango tres, sus expansiones por clases paralelas de pesos enteros positivos y una recta L. Escribimos R para los puntos que quedan fuera. La Conjetura A literal exige una pila anidada de contracciones reales en un eje. Para Stanley alcanza cualquier ideal de orden puro que tenga la función de Hilbert pedida. En particular, se pueden usar tres ejes o filas virtuales.

## 1. Conjetura A literal hasta cinco exteriores

**Teorema por cómputo.** Si `|R|≤5`, existe una pila anidada de un eje. Se permiten todos los pesos, anfitriones compartidos, secantes sin anfitrión y cualquier cantidad de puntos libres sobre L.

Para cinco exteriores, las únicas posibilidades son las de la tabla. Si hay dos ternas diferentes que no forman parte de una recta de cuatro, comparten exactamente un punto. No puede haber una tercera terna, pues al quitar el punto común quedan dos pares y cada par ya está sobre su recta.

| Geometría en R | Cámaras de L5 | Justificación en un eje |
|---|---:|---|
| Ninguna terna | 12.350 | [GP5](gp5/RESULTADO.md). 12.049 con los certificados previos de un eje, 299 por la segunda ronda revisada y dos cierres de 175 |
| Una terna | 9.900 | [Diez patrones completos](ternas/RESULTADO.md). El último, 148, pasó [60 consultas independientes](revision/rev_148_completo.jsonl) |
| Dos ternas | 1.500 | [Tres patrones completos](ternas/RESULTADO.md) |
| Cuatro colineales | 160 | [Un patrón completo](ternas/RESULTADO.md) y la prueba previa [C4](../avances-2026-11-30/herramientas/RESULTADO_3.md) |
| Cinco colineales | 2 | [E4(1)](../avances-2026-11-30/herramientas/RESULTADO_2.md) para dos rectas |

Para la parte de pesos bajos se reutilizan [RL5g y la cota del cuarto peso](../avances-2026-12-05/recta-liviana/RESULTADO.md). Las desigualdades admiten empates. Las coberturas de los patrones completos pasan a los ausentes por [restricción de rango tres](restricciones.md). Se agregan los puntos libres mediante E2 antes de tomar límites. Los casos de menor tamaño se completan hasta cinco y se restringen. Esto incluye las dos cámaras de cuatro exteriores que antes usaban D.

El [inventario de L5](ternas/inventario_L5.json) cuenta 24.116 cámaras entre todos los tamaños. El [recuento de restricciones](ternas/recuento_historico.json) da 803/803, 199/199 y 15/15 cámaras antes resueltas con D en c3a, c3b y c4. Los 14 certificados completos suman 50.300 construcciones. El [control de procedencia](ternas/control_cierre.json) vincula cada archivo con su registro. En [la revisión por cajas](revision/INFORME.md) constan el programa independiente, el alcance de cada ejecución y los datos unitarios de relleno de OM. Algunas de esas muestras quedan fuera de su región. La prueba usa la unión simbólica de regiones y la respuesta `unsat` al pedir un punto sin cubrir. Los dos verificadores comparten Z3.

## 2. Pesos iguales y orden fijo

- [Pesos iguales en R](iguales/RESULTADO.md). En posición general exterior, A literal vale con cualquier cantidad de puntos y todo peso en L. Al borrar antes la recta por número de parejas solo se pierden cortes. También se cubre una excepción con una cota explícita. [Revisión](iguales/REVISION.md).
- [HI es falsa](hi/RESULTADO.md). Existe una partición de los pares de 54 puntos en a lo sumo 186 emparejamientos sin los órdenes pedidos. Dos argumentos de conteo. La cota de 54 se comprobó por dos cálculos enteros o racionales exactos. Se desconoce el menor tamaño. [Segundo conteo](hi/revision/INFORME.md).
- [RLω es falsa](rlomega/RESULTADO.md). Con todas las clases de la recta de peso 2 y todos los exteriores en posición general de peso 3 puede faltar todo orden fijo. Prueba de existencia con `2^42` exteriores. En esos ejemplos LU da una pila con orden variable. [Revisión](rlomega/REVISION.md).

## 3. Seis exteriores y recta liviana

**RL6 por cómputo.** Si cada anfitrión pesa a lo sumo el mínimo exterior y `|R|≤6`, basta una pila de un eje que borra solo R. En posición general incluso basta un orden fijo. En seis patrones con ternas, un vector por patrón excluye los 86.400 pares de órdenes fijos y hay certificados de orden variable para todos los pesos admisibles.

| Patrones completos con seis exteriores | Orden universal | Unión de órdenes fijos | Orden variable | Total |
|---|---:|---:|---:|---:|
| [Posición general](rl6/RESULTADO.md) | 244.132 | 2 | 0 | 244.134 |
| [Con ternas](rl6/TERNAS.md) | 343.728 | 1.003 | 6 | 344.737 |

El segundo equipo reconstruyó el catálogo y las inclusiones por cajas. [Auditoría de posición general](revision6/INFORME.md) y [auditoría con ternas](revision6/TERNAS.md). El caso RL para tamaño arbitrario sigue abierto. Hay [familias adicionales](rl/RESULTADO.md) con pocos pesos de base o con multiplicidades suficientes.

## 4. Stanley con cualquier cantidad de exteriores en posición general

- [Una excepción](excepcion/RESULTADO.md). Prueba por dos listas sobre una base sin recta. [832 ideales completos](excepcion/REVISION.md).
- [Hasta dos excepciones de peso arbitrario](virtual-extension/GENERAL.md). Los demás exteriores tienen un peso común y L tiene pesos arbitrarios. Se usa una [tabla con primera fila prescrita](virtual-extension/RESULTADO.md), la [identidad por pareja](virtual-extension/APLICACION.md) y una pared. [Control de 78 ideales](virtual-extension/REVISION_GENERAL.md) y [lectura adversarial](virtual-extension/ADVERSARIAL.md).
- [Dos valores A y B](virtual-tres/MARCAS.md), con `a` puntos A, `m` puntos B y `A≥B`. Si `M_g` cuenta los pares mixtos cuyo anfitrión pesa g, basta `Σ_(g>0) ⌈M_g/a⌉≤m`. La prueba permite volver a abrir una columna que ya estaba fusionada. [Revisión de las marcas](virtual-tres/REVISION_MARCAS.md).
- [Una lista de paredes](virtual-tres/UNA.md) para tres excepciones iguales y [lema de los dos extremos](virtual-tres/EXTREMOS.md). [Revisión y 1.153 ideales completos](virtual-tres/REVISION_UNA.md).

- [Tres excepciones iguales de peso menor](virtual-tres/TRES.md). Vale Stanley para todo peso de L. La [revisión de la prueba](virtual-tres/REVISION_TRES.md) y el [control de dos paredes](virtual-tres/CONTROL_TRES.md) incluyen el caso de soporte insuficiente. Hay una extensión parcial al sentido de pesos inverso. Entre ambos sentidos se reconstruyeron 580 ideales completos.

## 5. Otros métodos y alcance

- [Recta pesada](pesada/RESULTADO.md), [dos pesos exteriores](pesada/BINARIOS.md) y [obstrucción a usar una sola pila por capas](pesada/COAREA.md).
- [Paredes no puras](paredes/RESULTADO.md). El ideal tridimensional es puro. [Revisión](paredes/REVISION.md).
- [CWR](cwr/RESULTADO.md). Un prefijo de exteriores seguido por las dos listas de la recta. [Revisión de las proyecciones](cwr/REVISION.md).
- [Una recta exterior y dos puntos adicionales](c3a-rayos/RESULTADO.md). [Intercambios](c3a-rayos/P1.md) y [auditoría de los lemas anteriores](revision/ANTECEDENTES.md).
- [Obstrucción a borrar siempre el grupo pesado primero con prefijos comunes](revision-gp/VIRTUAL.md). Los conteos por pareja conservan la serie, pero las inclusiones exigen una prueba adicional.

Las verificaciones son de otras instancias de IA. El alcance del muestreo de ideales figura en cada informe. Los certificados de cobertura se apoyan en consultas simbólicas exactas. Los registros voluminosos quedan en `$W`. Consultá [las huellas](huellas.txt) y las de cada carpeta de cómputo para identificarlos.
