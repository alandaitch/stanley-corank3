# Revisión de Exteriores y caídas en corrango tres

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](EXTERIORES_Y_CAIDAS.md).
La síntesis EXCF1 y el corolario EXCF2 se sostienen como
candidatos a mano, con las dependencias citadas en el texto.

Los cuantificadores de ITO1 y RCLA1 permiten aplicar la
dicotomía después de extraer un límite de $e/m$.
En el caso de límite positivo se usa cualquier $\epsilon$
positivo estrictamente menor que dicho límite. La cota
$\max(k,2)$ cubre el caso $k=1$.
Para límite cero se mantienen simultáneamente $e\to\infty$
y $e=o(m)$, que es lo que requiere RCLA1.

Para (1) el índice de la diferencia es $n-s-1$, incluido
cero cuando $s=n-1$. Al recortar un peso que supera $s$
el exceso retirado se descuenta del total, de todas las
rectas por el punto y de la corrección puntual, con variación
neta nula. Como las diferencias negativas son finales, el
signo en ese índice decide el número requerido de caídas.
En el máximo sobre familias se pueden omitir las de cero
o una recta por las desigualdades del texto.
La expresión de incidencias descuenta los puntos ausentes.

En EXCF2 una familia de $u$ rectas tiene a lo sumo
$\binom u2$ pares de incidencias en puntos comunes.
Para los pesos acotados se obtiene la cota
$c\binom u2\le (u-1)s$ pues $u\le l$. Si hay dos pesos
mayores que $c$, cada punto fuera de la recta común da
un par diferente de rectas de los dos haces, con a lo
sumo $(l-1)^2$ pares. Con un único peso mayor que $c$
cada recta no incidente tiene a lo sumo $l$ puntos de
peso a lo sumo $c$ y TACT1 se aplica con parámetro fijo.

### Control independiente

Preparé y ejecuté [un programa propio](revision_exteriores_y_caidas/prueba.py)
antes de leer los controles del autor. Cuenta los independientes
según los soportes de los complementos, formando los productos
de los polinomios de elecciones de copias en cada punto.
Después toma todas las familias de dos o más rectas sin
reducir de antemano a las de masas más altas. Comprueba
también el valor exacto de la diferencia y las estimaciones
del corolario.

La primera vuelta usó pesos de uno a tres para 1 161
configuraciones y 7 695 cortes. Son las simplificaciones
de tres a cinco puntos, tomando una por tipo a isomorfismo,
con todas las asignaciones de pesos.

## Segunda vuelta

Releí las hipótesis de las notas invocadas y el criterio
por familias. El control del autor usa las cantidades de
copias de cada clase y aprovecha que las sumas máximas por
cardinalidad se logran con las rectas de mayores masas.
Reproduje su registro con 801 geometrías ponderadas y
4 834 cortes.

Para incluir recortes efectivos de pesos en mi propio programa
extendí de tres a cuatro el extremo superior del rango de pesos.
El [registro final](revision_exteriores_y_caidas/prueba.log)
abarca 4 672 configuraciones y 42 784 cortes. Se reproduce en
Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B revision_exteriores_y_caidas/prueba.py
~~~

Los controles son auxiliares. No encontré objeciones pendientes.
