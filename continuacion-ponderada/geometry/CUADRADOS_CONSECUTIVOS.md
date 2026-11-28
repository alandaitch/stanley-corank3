# Dos longitudes exteriores consecutivas mediante cuadrados

**Teorema.** Fijemos un punto $p$ en un espacio lineal finito de rango tres.
Llamemos rayos a los grupos de puntos exteriores colineales con $p$.
Supongamos que cada rayo tiene cardinal divisible por cierto entero $s≥2$.
Supongamos que cada recta que evita $p$ contiene $s$ o $s+1$ puntos.
Entonces existe una pared marcada compatible.
Esto prueba la conjetura para cualquier peso de $p$ y cualquier peso exterior común.

**Construcción del tablero.** Comencemos con pesos exteriores unitarios.
Sean $W$ su cantidad y $g_i$ los tamaños ordenados de los rayos.
Cada suma parcial interna $c$ aporta el rectángulo entero $[0,W-c)×[0,c)$.
Su unión $E$ es la escalera de la contracción por $p$.
Su área $B$ cuenta pares de puntos en rayos distintos.
Cada par pertenece a una única recta exterior.
Denotemos por $u,v$ las cantidades de rectas exteriores con $s,s+1$ puntos.

La hipótesis sobre los rayos divide $E$ en $C=B/s^2$ cuadrados alineados.
Contar los pares proporciona
$$2Cs=(s-1)u+(s+1)v.$$
La distancia cuenta pasos positivos horizontales o verticales hasta una marca dominante.
El criterio de [paredes marcadas](../raiz/MARCAS.md) pide marcar todas las esquinas.
También exige el siguiente número de sitios a distancia exacta $j$:
$$F_j=(s-1-j)u+(s-j)v,\qquad 0≤j≤s-1.$$
Una recta de longitud $l$ aporta $\max(l-1-j,0)$ sitios.
Para $j≥s$ la demanda es nula.

**Tres cuadrados básicos.** Numeremos las coordenadas locales desde cero hasta $s-1$.
El cuadrado D marca todos los sitios del borde derecho y del superior.
Su histograma exacto vale $D_j=2s-1-2j$.
En efecto, a distancia al menos $j$ quedan $(s-j)^2$ sitios.
El cuadrado R marca solamente el borde derecho.
Su histograma exacto es $R_j=s$.

Para $s=2m+1$, H marca todo el borde derecho.
También marca los sitios del borde superior con coordenada horizontal $x≥m$.
Su histograma es $(D_j+R_j)/2$.
Para verlo, partamos de R y contemos sitios a distancia al menos $j$.
Solamente intervienen columnas $0≤x<s-j$.
La marca superior más cercana cuesta $s-1-y+\max(0,m-x)$.
Así cada columna pierde $f(x)=\min(j,\max(0,j+x-m))$ sitios.
Los índices $x$ y $s-j-1-x$ cumplen $f(x)+f(s-j-1-x)=j$.
La pérdida total es $j(s-j)/2$.
Resulta el promedio entre las acumuladas $s(s-j)$ y $(s-j)^2$.

Mezclar D, R y H conserva las distancias locales.
Todo sitio puede alcanzar su borde derecho en hasta $s-1$ pasos.
Cruzar ese borde siempre requiere más pasos.
Al subir, las marcas no derechas del cuadrado superior quedan en su borde superior.
Llegar allí requiere al menos $s$ pasos desde un sitio inferior.
Cualquier marca derecha de otra fila queda horizontalmente tan lejos como el borde propio.
Todas las esquinas del tablero están marcadas por ser extremos derechos de cuadrados.

**Balance.** Pongamos $\alpha=(v-u)/(2s)$.
La cuenta de pares da $2\alpha=2C-u-v$, que es entero.
Cuando $s$ es par, la misma cuenta implica $u+v$ par.
Así $\alpha$ semientero no entero exige $s$ impar.
Sustituyendo $C$ obtenemos
$$F_j-CD_j=\alpha(2j-s+1)=\alpha(R_j-D_j).$$

Si $\alpha≥0$, convertimos $\lfloor\alpha\rfloor$ cuadrados D en R.
Una media unidad adicional convierte otro D en H.
Hay suficientes cuadrados porque $C-\alpha=(u+v)/2≥0$.

Supongamos ahora $\alpha<0$.
En un cuadrado D podemos marcar adicionalmente $(a,0)$ para $0≤a≤s-2$.
Únicamente cambian las distancias de $(x,0)$ con $0≤x≤a$.
Bajan desde $s-1-x$ hasta $a-x$.
Ninguna marca exterior mejora estas distancias porque ambos bordes de salida están marcados.
El cambio exacto por nivel es
$$\mu_a(j)=\mathbf1_{0≤j≤a}-\mathbf1_{s-1-a≤j≤s-1}.$$
Se verifica $\mu_a=\mu_{s-2-a}$, por complementar ambos intervalos.
Sumando las $s-1$ opciones obtenemos $\sum_a\mu_a(j)=s-1-2j$.
Por cada unidad entera de $|\alpha|$, usamos una copia de cada opción.
Usamos cuadrados diferentes.
Una media unidad requiere una copia por pareja $a,s-2-a$.
Estas parejas carecen de punto fijo porque entonces $s$ es impar.
Alcanzan los cuadrados disponibles:
$$C-|\alpha|(s-1)=v≥0.$$
Ambos casos proporcionan el histograma requerido.
El criterio de marcas permite cualquier peso central.
La dilatación de la pared admite cualquier peso exterior común. $\square$

**Corolario.** Supongamos que todas las rectas exteriores tienen longitud $s+1$.
Si $s$ divide $W$, entonces vale el teorema.
En efecto, para un punto exterior sobre un rayo de tamaño $g$,
sus rectas exteriores particionan los otros $W-g$ puntos en grupos de $s$.
Por tanto $s$ divide $g$.

**Control.** `cuadrados_consecutivos.py` construye diseños transversales mediante operaciones sobre espacios vectoriales finitos.
El programa elimina puntos de un rayo y verifica cada par de puntos.
Calcula las distancias sobre el tablero completo, incluyendo sus fronteras interiores.
Su ejecución comprobó 36 diseños y 565.974 sitios.
Las longitudes exteriores alcanzaron 14 y el marcador intermedio apareció 14 veces.

## Para una longitud exterior basta un semigrupo

**Teorema.** Supongamos que todas las rectas exteriores tienen exactamente $s+1$ puntos.
Cada tamaño de rayo puede escribirse como suma de enteros $s$ y $s+1$.
Entonces existe la pared marcada para cualquier multiplicidad central y cualquier multiplicidad exterior común.

**Prueba.** En ambas coordenadas subdividamos cada rayo según alguna descomposición admitida.
Los extremos originales permanecen y los subintervalos definen una partición rectangular del tablero.
Denotemos por $A,D$ las cantidades de cuadrados pequeños y grandes.
Denotemos por $M$ la cantidad de rectángulos mixtos.
Si hay $e$ rectas exteriores, comparar áreas da
$$e=2M+\frac{2sA}{s+1}+\frac{2(s+1)D}{s}.$$
La coprimalidad de $s,s+1$ implica $(s+1)\mid2A$ y $s\mid2D$.
Por tanto, los dos últimos términos son enteros.

Marquemos ambos bordes superiores y derechos de cada rectángulo mixto.
A distancia al menos $j$ quedan $(s-j)(s+1-j)$ sitios, para $0≤j≤s$.
Su histograma exacto aporta $2(s-j)$.
Equivale al aporte de dos rectas.

Apliquemos el primer mosaico sobre los $A$ cuadrados pequeños.
Usamos $u=0$, $v=2sA/(s+1)$ y parámetro $s$.
Sus marcas son todas D, R o H.
Apliquemos también el primer mosaico sobre los $D$ cuadrados grandes.
Usamos $u=2(s+1)D/s$, $v=0$ y parámetro $s+1$.
Sus marcas ocupan ambos bordes, con algunas adiciones inferiores.
Las cuentas locales utilizan únicamente las áreas y cantidades enteras prescritas.
No exigen que los cuadrados de cada tamaño sean contiguos.

Todo rectángulo protege su salida derecha con marcas.
Sólo los cuadrados pequeños R,H pueden carecer de algunas marcas superiores.
Desde ellos, consideremos los posibles competidores en la misma franja de abscisas.
Toda celda situada encima tiene anchura $s$.
Por tanto es un cuadrado pequeño o un rectángulo mixto.
Toda marca fuera del borde derecho pertenece entonces a algún borde superior.
Visitar ese borde requiere al menos $s$ pasos.
El borde derecho propio ya ofrece distancia máxima $s-1$.
Así todos los histogramas locales se conservan.
Su suma aporta exactamente $e(s-j)$ para $0≤j<s$, como requeríamos. $\square$

**Consecuencia.** Basta que cada tamaño de rayo sea al menos $s(s-1)$.
En efecto, si $g=ks+r$ con $0≤r<s$, entonces $k≥s-1≥r$.
La descomposición correspondiente es $g=(k-r)s+r(s+1)$.

`cuadrados_mixtos.py` verifica 46 diseños transversales reales y 382.261 sitios.
Contabiliza 4.157 rectángulos mixtos en 39 de esos diseños.
