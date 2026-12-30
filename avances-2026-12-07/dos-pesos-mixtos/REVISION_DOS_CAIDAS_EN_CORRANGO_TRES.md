# Revisión de Dos caídas en corrango tres

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé en dos vueltas el reparto y las dos consecuencias de [la síntesis](DOS_CAIDAS_EN_CORRANGO_TRES.md).
No encontré una brecha. Esta revisión comprueba las implicaciones entre
enunciados y las nuevas afirmaciones. Las pruebas y los recorridos finitos
de los resultados anteriores tienen sus propios controles.

## 1. Hipótesis y reparto

La retirada de colazos conserva el corrango y deja un dual sin lazos.
Los lazos del matroide original no obligan a usar variables adicionales.
Si se omiten los ceros finales, las alturas pertinentes son las del
matroide sin colazos. En los rangos cero y uno se usan dos índices
negativos para (1). En rango dos se compara $h_0$ con cero. Para los
demás rangos la propiedad de signos de Diferencias, §2, hace equivalente
(1) a tener a lo sumo dos descensos estrictos. El índice de (2) se obtiene
de $n-(r-2)-1=4$.

Contrasté los enunciados empleados en el reparto.

- Un punto de peso al menos cuatro impone $n\ge6$. Tras truncar a cuatro,
  toda transversal de masa originalmente superior a cuatro sigue excediendo
  ese tope, porque tiene al menos dos puntos. Por Diferencias, (2), la
  hipótesis excluye todas esas transversales. Cuadrados por rayos admite
  cualquier peso del centro.
- En pesos de uno y dos, Perfiles de cinco a ocho unitarios, §1, cubre
  todos los tamaños. En pesos hasta tres con uno o dos triples, Siete y
  ocho unitarios con triples, §1, usa Tableros si hay al menos nueve
  unitarios, y las dos notas sobre impares hasta ocho puntos impares.
  Los tres pares restantes $(7,2),(8,1),(8,2)$ son su parte nueva.
- Si hay al menos tres triples colineales, El tramo finito de los triples
  colineales cubre en su §1 los casos de cero o un doble exterior y los
  de dos o más con masa exterior al menos 43. Su recorrido de masa exterior
  hasta 42 completa esa rama.
- En el último caso, después del resultado de Cinco exteriores, toda
  recta deja fuera al menos seis puntos de la simplificación. Triples
  de rango tres hasta masa 47 aplica sin cota adicional de unitarios.
  Con masa al menos 48, Filas con dos cortes admite desde 35 unitarios
  y Tres cortes entre triples pide $W\ge44$ y hasta 34 unitarios. Aquí
  $W$ es masa total menos cuatro, aun si otra nota emplea $n$ para el
  número de clases. Coinciden las hipótesis sobre el rango de los triples.

No encontré una dependencia circular de estos repartos. Por ejemplo,
Cinco a ocho impares puede usar el resultado sobre dos pesos, ya cerrado
sin recurrir al de uno o dos triples. La rama de tres cortes puede usar
las franjas de la de masa pequeña, cuya construcción tampoco necesita
el enunciado de tres cortes. Los enlaces de retorno a revisiones y a
extensiones posteriores en notas previas no intervienen como premisas
en la síntesis. Las cantidades de listas y de certificados en el tramo
hasta masa 47 coinciden con su registro detallado.

## 2. Las dos dilataciones

Sea $n'=n/d$. Con $n'\ge5$, la comparación se hace en el grado
$n-4d-1$ y $z=4d$. En la fórmula de Diferencias cada término se
multiplica por $d$ respecto de $z=4$ y masa total $n'$. Incluye el
extremo $n'=5$, cuando la comparación reducida es $h_0\ge h_{-1}$.
Para $n'<5$ el rango reducido es a lo sumo uno. La fórmula
$[d]_y^3H(y^d)$ vale en todos los grados porque el numerador completo
solo añade a la fórmula truncada el término del vacío, de grado igual
a la masa total y coeficiente fijado por las incidencias. La subdivisión
en cubos conserva el orden y cada maximal nuevo debe usar el último
resto en cada coordenada. Se pueden completar con variables no utilizadas
porque el número de monomios de grado uno del caso reducido es a lo sumo tres.

La versión con centro libre requiere que Cuadrados por rayos dé marcas
en la escalera del centro elegido cuando al retirarlo se mantiene rango
tres. Verifiqué esto para las piezas generales, los dos tableros
excepcionales y los puntos exteriores de peso tres. La proyección con
coordenadas ampliadas por bloques permanece dentro de la escalera ampliada.
En rango dos se usa la escalera para los pesos exteriores originales,
multiplicada por la cadena del centro.

Una segunda comprobación consiste en dilatar directamente las marcas.
Si $e\in\{0,\ldots,d-1\}^2$, una marca $u$ pasa a $du+(d-1,d-1)$.
Domina $dv+e$ exactamente cuando $u$ dominaba $v$. En consecuencia
la nueva edad de $dv+e$ es $d$ veces la edad de $v$ más $2d-2-|e|$.
El histograma pasa de $A(t)$ a $[d]_t^2A(t^d)$, la misma transformación
que se obtiene en las contribuciones de todas las transversales por la
serie invertida de rango dos. El criterio de Marcas permite reponer el
peso del centro libremente.

En el ejemplo uniforme, al truncar a $z=2,\dots,4d-1$ sigue habiendo una
transversal de masa $2\min(2d,z)>z$. La caída es estricta para cada uno
de esos $4d-2$ índices y el máximo común divisor de $4d+1$ y $2d$ es uno.

## 3. Control independiente

El [programa](revision_dos_caidas_en_corrango_tres/prueba.py) se escribió
antes de leer el del autor. Enumera las 37 geometrías etiquetadas de tres a
cinco puntos, con pesos ordenados de uno a cinco. Cuenta los conjuntos
generadores por soporte, contrasta el signo en (2), la equivalencia para
puntos pesados y 8582 comparaciones de dilatación común. Además dilata las
marcas de seis tableros, con una transversal de tres puntos en un caso y
eliminación de rango dos en otro. Compara los 1710 coeficientes de 72
ideales frente al cálculo por generadores. El ejemplo de la síntesis llega
a 18 caídas en el ensayo. Reproduje el [registro independiente](revision_dos_caidas_en_corrango_tres/prueba.log)
y el del autor.

~~~sh
python3 -B revision_dos_caidas_en_corrango_tres/prueba.py | diff - revision_dos_caidas_en_corrango_tres/prueba.log
~~~
