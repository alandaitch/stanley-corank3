# Revisión de Rango cuatro sin torsión en la cota de alturas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Rango cuatro sin torsión](RANGO_CUATRO_SIN_TORSION.md), §§1–3, incluyendo los casos en que quedan muy pocos puntos fuera de $F$. Al suponer que $F\cup S$ genera, se puede borrar el resto sin cambiar el rango ni el valor. La aditividad del rango con $J$ se extiende de $S$ a cada subconjunto $D$ porque $r(D\cup J)-r(D)\ge r(S\cup J)-r(S)=|J|$. La comparación de coeficientes en las variables desplazadas recupera así el polinomio generador de la restricción, incluso en rango cero.

Para $r(S)=3$ recalculé el coeficiente neutro por inversión en el retículo de planos cerrados. Los pesos de Möbius de las rectas son $-1$. Los de los puntos son el número de rectas que los contienen menos uno y el del vacío vale $-T$. Ningún punto contribuye al neutro. La cota $T\ge |S|-2$ se obtiene al extender una base, pues por cada punto añadido al menos dos rectas contribuyen una unidad más y el término en $-|S|$ pierde una unidad. En la excepción del §2, una etiqueta distinta de su opuesto obligaría a dos posiciones con suma cero. Las tres etiquetas de orden dos forman con cero un subgrupo de Klein.

Al contraer un punto libre, los productos que conservan indeterminadas libres tienen soportes no vacíos disjuntos en esas variables. Ello preserva la independencia formal incluso si el anillo de coeficientes tiene divisores de cero, pues el monomio de grupo que acompaña a cada uno es invertible. En rango tres con una base de Klein ninguna clase de la contracción abarca toda la base. En rango cuatro con $r(S)=3$, al contraer fuera de su clausura las clases tocan a lo sumo un punto de $S$. En los dos usos se conservan suficientes puntos para generar.

## 2. Segunda lectura y consecuencias

En rango cuatro con $r(S)=4$, la diferencia en (1) recibe, con signo positivo, exactamente los subconjuntos de rango tres que ganan rango al agregar $f$. Sus clausuras en $S$ son los hiperplanos de la fórmula. El coeficiente neutro de cada sumando es no positivo, por lo cual todos deben ser nulos en esa coordenada. Cada hiperplano en la suma es una terna de suma nula.

Para comprobar el uso de $e,f$ distintos, levanté a la matroide original un hiperplano de la simplificación de la contracción por $e$. Todas las clases no libres de fuera tienen suma cero. Para $x$ fuera del hiperplano levantado, la recta $ex$ es ajena a $f$ y dos elementos de su clase en $S$ se extienden con $f$ y un elemento más de $S$ a una base. La clausura en $S$ de estos tres elementos de $S$ contiene la clase **entera** y al menos un punto fuera de ella. La terna tiene que ser exactamente la clase más ese punto, al cual le correspondería etiqueta cero.

Si solo hay un punto libre y el grupo carece de subgrupos de Klein, la conexión por intercambios de bases conserva el multiconjunto de etiquetas de cada terna. La suma en (1) repite entonces el mismo elemento no nulo un número positivo de veces. El grupo aditivo del anillo es libre sobre sus símbolos. El ejemplo del §3 evita esta conclusión porque cada producto de la terna de Klein se anula.

Verifiqué el §4 con [Impares en cualquier rango](IMPARES_EN_CUALQUIER_RANGO.md), §§1 y 4, y [Alturas por paridad](ALTURAS_POR_PARIDAD.md), §§2–3, junto con su [revisión](REVISION_ALTURAS_POR_PARIDAD.md), §2. Todo hiperplano de rango tres contiene al menos tres puntos libres. En una M-partición los cambios entre alturas y lados mediante fibras son enteros en ambos sentidos, de modo que el rango completo y el índice uno dan determinante de valor absoluto uno en la matriz cuadrada de alturas distintas. Para la versión sin M-partición, en el caso de separación finita, las ecuaciones sobre vectores formales valen para todas las filas de (6) por las relaciones simultáneas de dependencia. Esto conserva los empates de clases dentro de cada componente y al reagrupar se mantiene la suma cero. Con pesos independientes alcanza la proyección directa de los exponentes. La conclusión en ambos casos expresa los pesos exteriores en la base de alturas del eje. No encontré objeciones tras la segunda lectura.

## 3. Control independiente

Escribí el [programa](revision_rango_cuatro_sin_torsion/prueba.py) antes de leer el control del autor. El [registro](revision_rango_cuatro_sin_torsion/prueba.log) se reproduce desde su carpeta con Python 3.12 y las aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Usé eliminación racional sobre vectores enteros y transformé la indicadora de los generadores cambiando una variable por vez. Probé todos los conjuntos libres con los grupos cíclicos de órdenes dos, tres y cuatro y con el de Klein, incluidas las etiquetas nulas.

| Rango | Puntos de las configuraciones | Sustituciones | Anulaciones con generación |
|---:|:---|---:|---:|
| 1 | 1 | 17 | 0 |
| 2 | 4 | 1 587 | 0 |
| 3 | 3, 5 | 7 858 | 66 |
| 4 | 4, 6, 6, 7 | 248 558 | 3 924 |

Las 3 990 anulaciones con generación sobre 258 020 sustituciones quedan fuera de las hipótesis del teorema. El programa identifica la del ejemplo racional de siete puntos. En rango cuatro se comprobaron también 160 instancias de (1) antes de sustituir las variables. Para las cuatro configuraciones se construyeron repartos por borrado y contracción, se verificó la cobertura exacta de los subconjuntos generadores y se hizo eliminación de Bézout sobre los indicadores escogidos para los 42 hiperplanos. En los 64 conjuntos de indicadores resultantes se obtuvo el retículo exterior completo. Reproduje también el registro del autor, con 310 543 asignaciones bajo las hipótesis y 26 956 anulaciones.
