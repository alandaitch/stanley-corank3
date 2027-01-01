# Revisión de los coeficientes de cortes

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Coeficientes de cortes](COEFICIENTES_DE_CORTES.md), CFCT1,
y sus [87 certificados](racionales_coeficientes_de_cortes.txt).
No encontré objeciones en las dos vueltas.
El resultado es candidato asistido por cómputo.
Usé como antecedentes los resultados citados, en particular
[Cortes de masa seis](CORTES_DE_MASA_SEIS.md), CMSX1.

## Primera vuelta

Con dos grandes disjuntas y $s=7$ se tiene $p=2$ y $\delta=6$.
Ninguna otra recta puede superar cuatro de masa, por las dos
intersecciones. Es contradictorio con (1) de CMSX.

Si $W$ es par y $\Delta=1$, al emparejar los cortes impares dejando
el menor para el camino hasta cero, las diferencias de los cortes
emparejados suman a lo sumo el mayor menos el menor.
El camino final agrega el menor más uno a $2o$.
El ajuste de dos en $B-h$ permite la misma exigencia (1) que en
$\Delta=0$. En la paridad opuesta basta descontar de $W$ las
columnas de los caminos impares hasta dos y la columna que queda
sola. Se obtiene la cota utilizada en (2).

Para (4), comprobé que las parejas entre dos grupos de puntos de
$A_1$ y del exterior se cuentan por sus rectas una sola vez.
Esto incluye los términos con signo arbitrario de los coeficientes.
En la penalización por los cortes es necesario el signo de $a_5$
verificado por la tabla. La sustitución por $y_0$ usa $V-2\pi\ge0$.
La desigualdad estricta de (5) permite redondear la suma porque se
aplica a una cantidad entera tras descontar $2d\epsilon+2\pi y$.
Si $u$ es impar y $z$ par la contribución restante de $A_1$
es al menos $w_{A_1}-7$. Se obtienen las cotas de las dos paridades.

Cuando los unitarios están alineados, los grupos de dobles por
unitario no pueden repetir una pareja exterior.
Esto prueba el ahorro de a lo sumo $Y(Y-1)$ incidencias frente a
la cota inicial $uY$ de rectas de masa tres. Si $Y>u$ y $u$ par,
la pérdida de los grupos mayores que dos la cubren tres unidades
por unidad de corte, de modo que la condición $\beta<8$ alcanza
para (6). Para unitarios no alineados se aplica la mejora en
$\Lambda$ de CMSX con la corrección de paridad de $S-h$.

Antes de ver el código y registro del autor ejecuté dos controles.

* El [lector racional](revision_coeficientes_de_cortes/prueba.py) verifica
  que los 87 pares esperados aparecen una vez. Realiza 17 126
  comparaciones de (3) con fracciones exactas y 1 951 comprobaciones
  de pendientes, además de (5) y los signos requeridos. Desde siete
  dobles exteriores las expresiones son afines porque el corte es
  positivo y ya no cambia la paridad ni aparecen masas tres o cinco.
* El [barrido](revision_coeficientes_de_cortes/prueba.cpp) adapta mi
  control de CMSX. Verifica la pérdida de cada lista con el nuevo orden.
  Recalcula las dos capacidades para cada $\alpha$ mediante todas las
  parejas. Recorrió 1 494 888 listas. El total inicial de valores de
  $\alpha$ fue 65 996 682. Se excluyeron 6 521 por el ajuste en $J_*$
  de los tamaños pares entre veinte y veinticuatro. Quedaron
  65 990 161 comparaciones favorables.

## Segunda vuelta

Releí el uso de (6) y (7) de CMSX y la separación de los tamaños
grandes. La nueva lista no reduce la cantidad de parejas iniciales
garantizadas por el camino de longitud al menos $W-2s$ en los casos
que requieren esa estimación.
Verifiqué que el programa del autor impone la restricción $i_F\le t$
solo en la rama impar, hace las comparaciones enteras de los
certificados y aplica la mejora condicional de $J_*$ después de
calcular la primera cota de $\beta$.
Reproduje el [registro del autor](coeficientes_de_cortes.log) con su
[programa](control_coeficientes_de_cortes.cpp) sin diferencias.

Para repetir el [control propio](revision_coeficientes_de_cortes/prueba.log)
desde la carpeta de esta revisión se puede usar Python 3 y C++17 con
aserciones activas.

~~~sh
cd revision_coeficientes_de_cortes
c++ -O3 -std=c++17 prueba.cpp -o prueba
{ python3 prueba.py ../../racionales_coeficientes_de_cortes.txt && ./prueba; } | diff - prueba.log
~~~
