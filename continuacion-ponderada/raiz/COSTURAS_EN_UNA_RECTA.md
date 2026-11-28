# Cambiar varios pesos sobre una recta siguiendo casillas

Sea $N$ un espacio lineal de rango tres con $n$ puntos. Fijemos una recta $A$.
Escribamos $k=n-|A|$. Numeremos los pisos desde $s=1$ hasta $k$.
El piso $s$ contiene una composición ordenada de $n-s$, con al menos dos partes positivas.
Sus casillas tienen índices $0,\ldots,n-s-1$. Un corte propio es una suma parcial distinta del total.

Pedimos dos propiedades del certificado simple.

1. Cada corte nuevo $c$ tiene un corte propio anterior $d\in\{c,c+1\}$.
2. Para cada $j\ge1$, hay exactamente $\#\{L\ne A: |L|>j\}$ partes de tamaño $j$.

La segunda igualdad cuenta todos los pisos juntos. Ambas propiedades pueden verificarse sobre datos finitos.

Sea $P$ un conjunto de puntos de $A$. Para cada $p\in P$ elegimos una casilla $v_{ps}$ por piso.
Al subir un piso, su índice se conserva o baja una unidad.
Las casillas designadas pertenecen a partes distintas dentro de cada piso.
Exigimos que los tamaños visitados por $p$ tengan el siguiente multiconjunto.
Por cada recta $L\ne A$ incidente en $p$, incluimos una copia de $1,\ldots,|L|-1$.
Los otros puntos de esas rectas particionan los $k$ puntos exteriores. Por eso el multiconjunto tiene longitud $k$.

Llamamos fuerte a un camino que verifica una condición adicional.
Para cada corte nuevo $c$, algún predecesor propio $d\in\{c,c+1\}$ satisface
$$\mathbf 1_{v_{p,s+1}<c}=\mathbf 1_{v_{p,s}<d}.$$

**Teorema.** Demos peso común entero $b\ge1$ a los puntos fuera de $P$.
Cada camino fuerte admite cualquier peso entero positivo $a_p$.
Cada camino restante admite independientemente cualquier peso entero $1\le a_p\le b$.
El vector $h$ del dual ponderado es una O-sucesión pura.

### Construcción y ventanas

Escribamos $\delta_p=b-a_p$ y $M=bn-\sum_p\delta_p$.
Reemplazamos cada piso por $b$ capas idénticas. Multiplicamos cada parte por $b$.
En cada parte marcada por $p$ restamos $\delta_p$. Todas las partes siguen siendo positivas.
La suma de la fila nueva es $W_s=M-bs$.
Cada corte ponderado $u$ determina una caja de anchuras $(W_s-u,u,bs)$.
Las anchuras suman $M$. Todas sus esquinas superiores tienen grado $M-3$.

Para un corte original $c$, su posición ponderada es
$$U_s(c)=bc-\sum_p\delta_p\mathbf 1_{v_{ps}<c}.$$
Tomemos un corte $c$ del piso $s+1$. Para $d=c$, el indicador puede aumentar solamente.
Para $d=c+1$, el indicador puede disminuir solamente.
En ambos casos, un cambio exige $v_{ps}=c$.
Por disyunción, a lo sumo una marca puede cambiar.
Si es fuerte, elegimos un predecesor que conserva su indicador. Los demás también se conservan.
Si es liviana, $0\le\delta_p<b$. En cualquiera de sus dos cambios posibles resulta
$$0\le U_s(d)-U_{s+1}(c)\le b.$$
La misma ventana vale sin cambios. Equivale a la inclusión de los rectángulos correspondientes.
Por tanto cada capa horizontal tiene exactamente la escalera determinada por sus cortes.
La unión es cerrada bajo divisores. Sus maximales tienen grado $M-3$.

### Conteo por rectas

Escribamos $H(t)$ para el polinomio que cuenta monomios por grado.
Una fila de masa $W$, con $d$ partes $u_i$, tiene numerador bidimensional
$$1-\sum_i t^{W-u_i}+(d-1)t^W.$$
En efecto, cada rectángulo termina en un corte propio.
Al agregar los rectángulos por cortes crecientes, la intersección previa termina en el corte anterior.
La resta de cada intersección da la fórmula, incluidos ambos extremos.

Sea $d_s$ la cantidad de partes del piso $s$.
La contribución de su franja se multiplica por $t^{(s-1)b}(1-t^b)$ en el numerador tridimensional.
Sumando, obtenemos
$$(1-t)^3H(t)=1-t^{bk}
+\sum_{s,i}(t^{M-u_{si}}-t^{M-b-u_{si}})
+\sum_s(d_s-1)(t^{M-b}-t^M).$$

Primero dejemos $bj$ en cada parte original de tamaño $j$, conservando formalmente $M$.
Cada recta secundaria de longitud $h$ aporta los tamaños $1,\ldots,h-1$.
Su suma telescópica es $t^{M-b}-t^{M-bh}$.
La operación puede hacerse en polinomios de Laurent cuando algún exponente formal resulta negativo.
La recta $A$ ya tiene el exponente correcto, pues $bk=M-w(A)$.
Además
$$\#\{L\ne A\}+\sum_s(d_s-1)=\sum_{L\ne A}|L|-k
=\sum_q(d_q-1),$$
donde $d_q$ cuenta todas las rectas por $q$.

La marca de $p$ reemplaza $bj$ por $bj-\delta_p$ en sus partes.
Por cada recta secundaria incidente de longitud $h$, transforma la suma anterior en
$$t^{M-b+\delta_p}-t^{M-bh+\delta_p}.$$
Cada recta secundaria toca $P$ en a lo sumo un punto.
Las partes visitadas por las marcas también son disjuntas.
Así cada término de recta pasa a $-t^{M-w(L)}$ una vez.
Los $d_p-1$ términos de punto pasan a $t^{M-a_p}$.
El coeficiente final en $t^M$ sigue siendo $-\sum_s(d_s-1)$.

Resulta exactamente el numerador ponderado de rango tres,
$$1-\sum_L t^{M-w(L)}+\sum_q(d_q-1)t^{M-a_q}
+\bigl(\#\{L\}-1-\sum_q(d_q-1)\bigr)t^M.$$
Se obtiene contando los soportes que generan rango tres por inclusión y exclusión sobre rectas.
Cada soporte no vacío de rango uno se contó $d_q$ veces.
El soporte vacío determina el último coeficiente. La [derivación completa](../../continuacion-2026-11-27/informe.md) figura en la sección 6.7.
La igualdad de numeradores prueba el teorema. $\square$

### Alcance

El criterio entrega un certificado finito para infinitas elecciones de pesos.
Queda abierto garantizar caminos con los histogramas prescritos para cualquier geometría.
La búsqueda sobre distintos órdenes de partes comprueba sólo los órdenes explorados.

El [primer buscador](costuras_livianas.py) encontró caminos livianos en 210 espacios de rango tres.
Se contaron 22.290.319 monomios. [Registro](costuras_livianas.log)
El [control independiente](../local/rev_costura_de_pisos.py) ensayó otros 190 espacios.
Encontró 189 caminos livianos y 164 fuertes, con presupuesto finito de búsqueda.
Verificó los ideales para tres elecciones independientes del peso fuerte. [Registro](../local/rev_costura_de_pisos.log)

El [buscador para varias marcas](costuras_simultaneas.py) encontró 134 certificados en 170 incidencias.
Entre ellos hubo 60 con caminos fuertes y livianos simultáneos.
Se reconstruyeron 566.101 monomios. [Registro](costuras_simultaneas.log)
La [segunda implementación](../local/rev_costuras_simultaneas.py) encontró 162 certificados en 220 espacios.
Incluyó 46 casos con tres marcas y 31 con todas sus marcas fuertes.
Contó 2.631.830 monomios. [Registro](../local/rev_costuras_simultaneas.log)
