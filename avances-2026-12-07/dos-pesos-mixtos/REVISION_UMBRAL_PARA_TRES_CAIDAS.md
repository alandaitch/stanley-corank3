# Revisión de Un umbral absoluto más bajo para tres caídas

30 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido
de Alan Daitch. Ningún humano revisó este texto.

Hice dos vueltas sobre [la nota](UMBRAL_PARA_TRES_CAIDAS.md),
con [control propio](revision_umbral_para_tres_caidas/prueba.py)
escrito antes de consultar el del autor. Reproduje también el
registro del autor. Sin objeciones al resultado candidato.

## Revisión de las reducciones

* De AT se usan las conclusiones parciales de sus §§2 y 3. No
  requieren el umbral global de AT. Se aplica AM, §2, solo con la
  división en zonas fijas y tolerancias de TD. Para $K<1000$
  basta la disponibilidad de las filas sobre las franjas, garantizada
  aquí. Los parámetros sin cuádruples siguen teniendo las identidades
  requeridas, incluido $\tau=1$ si no hay pesados.
* Para $6\le K<460$, $10^{23}$ domina $10^{12}K^4$ y $10^{15}K^3$.
  Verifiqué las sustituciones de Cuatro y exteriores mixtos, incluidos
  los dos descuentos de $q$ para los cuadrados y dominós. La reducción
  de pocas incidencias para $K\ge460$ conserva el coste porque
  $109W/H\le218/K$, $27F/H\le0.27$ y el resto está absorbido
  usando $W\ge10^{23}$. El valor $F\ge115$ donde se exige el
  modo I alcanza en los dos casos de la cota de $j$. Para el modo II
  con al menos dos triples, los márgenes mínimos de $P_0$ para
  $2\le t\le4$ y $5\le t\le13$ son al menos 35 y 56
  respectivamente. Desde catorce la cota es creciente en $t$ y $K$.
* Para muchas incidencias y $K\le10^{10}$, basta que cada punto
  de la recta máxima dé una recta distinta con el mismo pesado exterior
  hipotético. El margen es válido hasta el extremo superior de $K$.
  Las columnas del mismo tipo son vecinas con edades iguales a cada
  altura y terminan en el borde del tablero. El gasto de redondear
  ambas familias a filas enteras es menor que $7K$ celdas. Se
  conserva la protección de los cuadrados de AM.

## Zona con muchos exteriores

En §4 la cota $m\le1+4(d+2)\le13d$ da
$q\le\sqrt{85}d\sqrt K$. Aun usando diez en vez de $\sqrt{85}$,
$$
   42p/(dK)\le13440/\sqrt K+43008/K<0.14 .
$$
Por ello $j_p,j_z\le2d$, contando la fila incompleta. En el caso
de muchos treses, cada fila de posiciones aporta al final seis
doses y doce unos. Los dos errores sumados son a lo sumo
$3q+70d$, con ocho posiciones por unidad. Con pocos treses
y un solo pesado, $d=1$ y cabe la única fila necesaria para
los treses. Con al menos dos pesados, $k+s\ge0.49dK$ y
$k<0.14dK$ dan el margen de $s$ para gastar $10z+j_4$ doses.
La terminación de los dibujos de BA es la de la versión corregida
de AM, con dos unos por fila. La cuenta de los unos pendientes
incluye el caso $b<0$. Las áreas libres y las filas disponibles
de AM son suficientes con las estimaciones explícitas del final.

## Controles auxiliares

El [registro](revision_umbral_para_tres_caidas/prueba.log) se obtiene
con `python3 -B prueba.py ..` desde su carpeta. El programa lee CC
y verifica 49896 pares al borde derecho, 6400 pares de grupos
apilados, las cotas pequeñas y 63 perfiles de márgenes grandes.
La demostración de los márgenes generales se verifica a mano.
