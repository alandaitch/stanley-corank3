# Control independiente de las construcciones con salto

7 de diciembre de 2026. Codex (OpenAI), por pedido de Alan Daitch. Ningún humano revisó este texto ni el código.

## Resultado y alcance

Las seis construcciones ensayadas pasan los controles. Se verificaron **48 ideales completos de N**, con **2.594.322 monomios**, y **12 ideales de Q**, con **501.768 monomios**. Tiempo total: **2,827 s**. No hubo fallas de cierre, pureza, inclusión, función de Hilbert ni pegado. Se mantuvieron intactas las notas originales.

Se usaron `w=1,2` y `a=1,2,7,19`. Además se verificaron **12 identidades formales en A=y^a**, una por construcción y valor de w. Junto con los controles completos de G y B, certifican la misma construcción para **todo entero a≥1** en esos seis ejemplos, incluidos los valores a<w. No se trata sólo de extrapolar las cuatro evaluaciones numéricas de a.

Esto controla ejemplos finitos y el parámetro a de esos ejemplos. No verifica el argumento asintótico ni calcula el umbral W₀ de [ASINTOTICO](ASINTOTICO.md).

## Incidencias empleadas

Se reconstruyeron los dos matroides completos de 43 y 48 puntos desde el [archivo histórico](../../avances-2026-11-29/pared/registros/caza_union_52_resisten.json). Se completaron las rectas de dos puntos y se comprobó que cada pareja de puntos apareciera en una única recta, tanto en N como en Q=N−p. Sus perfiles coinciden con los de [RESULTADO, §1](RESULTADO.md#1-salto-de-la-cadena-forzada). La recta final es una exterior de nueve puntos y f un rayo de tres.

Para tipo II se construyó un ejemplo de **29 puntos** con rayos de tamaños `7,6,5,5,5`. Se empieza con cinco grupos de cinco puntos y las 25 transversales `y=ax+b` sobre F₅. Se agrega p común a los cinco rayos y se incorporan dos puntos al primero y uno al segundo. Se completan las parejas restantes con rectas de dos puntos. El control de incidencia demuestra que es un espacio lineal simple válido, por tanto un matroide de rango tres. No se afirma una inmersión de esta extensión en un plano proyectivo concreto.

En ese ejemplo se elige una transversal exterior L₀ de **cinco** puntos y el tercer rayo como f, también de cinco. L₀ es más corta que los rayos de siete y seis. El ladrillo forzado inicial mide **seis**, mayor que K=5, y aun así todos los pisos tienen al menos dos partes. Esto controla precisamente el borde que distingue la elección II de [DENSO_GENERAL](DENSO_GENERAL.md).

## Saltos efectivamente construidos

En cada geometría se usó el salto lleno `x=k−z_(q+1)` y el intermedio `x=⌊(k−z_(q+1))/2⌋`.

| N | K | k | q | x lleno / intermedio | Cadena llena | Cadena intermedia |
|---|---:|---:|---:|---:|---|---|
| 43 | 9 | 33 | 4 | 24 / 12 | 33,33,33,33,6,3 | 33,33,33,21,6,3 |
| 48 | 9 | 38 | 4 | 26 / 13 | 38,38,38,38,8,4 | 38,38,38,25,8,4 |
| 29, tipo II | 5 | 23 | 2 | 12 / 6 | 23,23,7,3,1 | 23,17,7,3,1 |

Se comprobaron la identidad de área y holgura, los retiros exactos de filas de la cadena, las demandas decrecientes, N1, N2 y los dos testigos de N3 del salto. En tipo II no se exigió que L₀ fuera máxima: se controlaron directamente las propiedades necesarias. El resto se pagó mediante una implementación propia de T, basada en su definición, sin importar los programas históricos. Las cadenas completas se volvieron a comprobar por sus sumas de nivel C1 y sus capacidades C2.

## Control monomial y polinomios por rectas

El [programa](control_ideales.py) arma las composiciones de Q con el ladrillo forzado al final. Enumera literalmente sus escaleras y exige inclusión entre pisos. Después enumera todos los monomios de G, comprueba los divisores inmediatos y verifica que todos sus máximos tengan grado W−3.

La torre mixta de umbral q+1 se construye desde los rayos. Se comprueban su multiconjunto y sus saltos antes de enumerar B. Se exige que B sea un ideal y se controlan directamente las dos condiciones del pegado:

* La cara C de G en primera coordenada cero está contenida en B.
* Cada máximo de B de grado menor que W−2 pertenece a C.

Para w=2 se dilatan las celdas de G en cubos y las de B en cuadrados. Se controlan nuevamente cierre, pureza de G y las dos condiciones del pegado. Para cada a ensayado se enumera la unión completa de la franja `[0,a)×B_w` y `G_w+a·e₁`, se comprueba su pureza en grado wW+a−3 y se cuenta su histograma.

Los polinomios de Q y N se calculan desde sus **rectas originales**, contando subconjuntos de clones que generan rango tres. Se resta lo contenido en cada recta y se corrigen las intersecciones de rango uno. Se convierte ese conteo en h. Para P=N/p, de rango dos, se cuentan los subconjuntos que no están contenidos en una sola clase de rayos. Estos cálculos no usan cadenas, pisos ni la identidad de borrado y contracción como criterio de aceptación.

La verificación para a arbitrario compara los dos coeficientes en A=y^a de `(1−y)^3H`. Desde el ideal, esos coeficientes son

```
constante: (1−y)^2 H_(B_w)
de A:     (1−y)^3 H_(G_w) − (1−y)^2 H_(B_w).
```

Desde las rectas de N, con t rayos y exteriores de tamaños ℓ, son

```
constante: 1 − Σ_rayos y^[w(W−g)] + (t−1)y^(wW)
de A:     −Σ_ext y^[w(W−ℓ)] + (Σ_ext ℓ)y^[w(W−1)] − (Σ_ext(ℓ−1))y^(wW).
```

La igualdad se comprueba como polinomios enteros con coeficientes de ambos signos, sin sustituir un valor de a. La identidad resultante y las dos inclusiones ya verificadas dan la construcción para todo a≥1, con w=1 o w=2.

## Reproducción y huellas

El [resumen](control_ideales_resumen.json) contiene las huellas del código, de las notas leídas, de los datos históricos y del registro completo. Este último conserva cadenas, rondas, pisos, máximos y controles por pesos en `$W/h-salto/control_ideales.json`.

Con R, W y COLA definidos fuera del repositorio:

```sh
cd "$R"
python3 "$COLA" --gb 1 --nombre ternas -- env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -B avances-2026-12-07/h-salto/control_ideales.py --salida "$W/h-salto/control_ideales.json" --tope-total 90 > "$W/h-salto/control_ideales.log" 2>&1
```

Se usa un único núcleo, tope global de 90 segundos y checkpoint atómico por construcción y valor de w. No se hizo un barrido intensivo. El registro guarda testigos y contadores; no guarda listas grandes de monomios.
