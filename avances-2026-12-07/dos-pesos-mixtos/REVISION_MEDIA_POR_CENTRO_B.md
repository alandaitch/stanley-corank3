# Revisión independiente de Dos sectores y la masa media por centro

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

## Ronda 1. Geometría, normalización y entrada

Dictamen favorable para [Media por centro](MEDIA_POR_CENTRO.md). Revisión en papel sin consultar códigos ni otros informes.

Dividir las masas por $K$ preserva todas las comparaciones, incluso con grupos de masa normalizada menor que uno. Cada grupo de $Q$ pesa a lo sumo uno. Cada bloque contiene a lo sumo un centro anterior porque se prohíben tres centros colineales. La fila del último centro no requiere insertarlo después, por lo que nunca interviene su peso libre como ventana. Si el grupo de masa $r_m$ existe, pertenece a una recta cuyos únicos centros son el actual y el de la fila siguiente. Es un bloque ordinario en la fila $m$ y en la siguiente su masa se suma exactamente a la del centro entrante. Es disjunto del grupo de masa $r_{m-1}$, si ambos existen.

Si la base es uniforme, abrir parejas de la primera lista deja un orden para las cajas de tres segmentos. Los dos cortes que delimitan el segmento intermedio son internos y distintos. Entre ellos, extremos incluidos, queda al menos uno sin borrar porque dos cortes borrados no son consecutivos. Ese corte da las dos anchuras requeridas en la proyección. El orden de los bloques permite el grupo $r_0$ en un extremo. En la alternativa general se pide esta última condición dentro de la hipótesis de entrada. Se incluye el caso de rango menor que tres con proyección vacía. Con un solo centro no hace falta calcular $B$ ni $\Delta$.

Como la masa de toda letra de centro presente es a lo sumo $W$, solo los mixtos nuevos pueden causar una zona prohibida y su longitud es a lo sumo uno. La reflexión conserva la ventana por complementos. El total antiguo nunca cae estrictamente en la zona porque ésta termina a lo sumo en el total nuevo menos $W$.

## Ronda 2. Primeros sectores

De (1) se obtiene $b\ge7d$ y $p\le d/2$. Para $1\le m\le m_0$ vale $D\ge md+p$. El primer centro del tramo bajo coincide con el recién agregado. El lado bajo tiene $\lceil m/2\rceil$ centros, uno más que el alto anterior. El alto tiene exactamente tantos como el bajo anterior, también para $m=2$.

Si ambos sectores tienen centros, los dos últimos objetivos suman $(m-2)\mu_m+md$. Añadir sus dos bloques finales da a lo sumo $m\mu_m+md+2\sigma+2<S_m$. Al restar los pesos de todos los bloques con centro queda la disponibilidad conjunta de los ordinarios. Cada incremento objetivo supera al bloque interpuesto y la necesidad de relleno crece hasta el último objetivo de cada sector. La reserva $r_m$ se aparta primero y se usa como inicio del alto, donde cabe en las $2d$ unidades iniciales. Luego se pueden atender los dos lados de modo sucesivo sin romper bloques. Un bloque que no cabe deja una pérdida menor o igual que uno, suficiente para el margen de dos. Para $m=1$ el alto sin centros todavía puede recibir esa reserva en el extremo exterior.

Con $m\ge2$ el alto nuevo de índice $j$ compara con el bajo antiguo $j$, a diferencia de inicios entre $2d-2$ y $2d+\sigma+2$. El bajo nuevo $j\ge1$ compara con el alto antiguo $j-1$, a diferencia entre $b-d-2$ y $b+2\sigma-d+2$. Ambas cotas inferiores son positivas, y sumar uno a cada cota superior da a lo sumo $b$. La zona de cualquier mixto de esos tipos queda dentro del bloque viejo. Para el bajo inicial la longitud precisa de la zona es $r_{m-1}$ y el borde opuesto anterior se preparó con esa misma masa. Esto cubre $m=1$ usando la entrada. No se recurre a un supuesto mínimo de una unidad entre cortes ordinarios.

## Ronda 3. Signo del acumulado y últimas filas

Para términos centrados en $[-A,C]$ con suma cero se puede conservar el acumulado en $[0,A+C]$. Debajo de $A$ se añade un positivo y desde $A$ se añade un negativo. El primer caso no supera $A+C$ y el segundo no baja de cero. Si el signo pedido ya no existe, la suma de lo pendiente es el opuesto del acumulado y los términos restantes de un signo llevan monótonamente a cero. En particular el caso $A=0$ no fuerza un término imposible. Se pueden intercalar ceros.

Sin reserva final, separar al comienzo $r_m$ y restar $x_m$ por centro deja suma cero. Con reserva final se retiran además $W+r_{m-1}$ y un centro. La masa restante es $(m-1)x_{m-1}-r_m$, justo $(m-1)\lambda$. Los términos efectivamente usados están en $[-(\lambda-b),\sigma+1]$. El corte inmediatamente anterior al bloque reservado también tiene acumulado centrado cero. Si ese bloque es mixto, su inicio entra en las comparaciones requeridas.

Para $m>m_0$, $D<md+p$, incluso si $D<p$. Para $m\ge2$ se tiene $D/(m-1)<2d+p\le5d/2$ y $2\sigma+1=d/2-5$. Da $A+C<3d-4$. Si $\lambda=x_m$, la cota mejora a $A+C<2d$. Además
$$
 m(x_m-x_{m-1})=W+r_{m-1}-r_m-x_{m-1}\le\sigma+1.
$$
La otra desigualdad necesaria para (4) sigue de $\lambda\ge x_{m-1}-r_m/(m-1)$ y $k\le m-1$. El desplazamiento total superior en (4) no supera $1+\sigma+1+2d\le3d-1$.

Con reserva final, $r_m+k(\lambda-x_{m-1})=r_m(1-k/(m-1))$ queda entre cero y uno para todo inicio de mixto. Para (3) se tiene $(m-1)(\lambda-x_m)=x_m-W-r_{m-1}$. Cuando $k\le m-2$ la suma de las contribuciones de $D$ es $D/(m-1)+(m-2)D/(m(m-1))=2D/m$. El exceso no supera $3\sigma+1+2D/m<4d$. Con $k=m-1$, el mayor corte de ese recuento está justo antes de la reserva y tiene acumulado centrado cero. El extremo total cumple (3) con igualdad inferior. La cota inferior en los otros cortes nace de $\lambda\ge x_m$.

Si $m_0=0$, la fila uno coloca el bloque del centro al final de su lectura, junto al extremo en que estaba $r_0$ en el origen. Todos los cortes positivos previos a ese bloque cumplen (3) por la reserva de $r_1$ y $D<d+p$. El último corte cumple la igualdad. En los demás pasos la lectura contraria transforma (3) vieja en $kx_{m-1}-4d\le t\le kx_{m-1}$ salvo para el total antiguo. El recuento inmediatamente superior al del inicio de un mixto nuevo da distancia al menos $x_{m-1}-4d-(3d-1)\ge1$. El mismo recuento o uno menor no supera el inicio. Los casos sin recuento superior disponible no lo necesitan.

## Ronda 4. Enlace en $m_0$

Para $m=m_0\ge1$, $D=md+\tau$ con $p\le\tau<d+p$, aun si $D-p$ es múltiplo exacto de $d$. En particular $\tau-r_m>0$. Se mide desde el lado alto. Hasta el último centro alto, los inicios dan la cota superior en (3) para $k<H$ y el final anterior da la cota inferior para $1\le k\le H$. En efecto
$$
 d-\sigma-2=3\sigma+10\ge1+(d+p)/2,
$$
que absorbe $r_m+k(\tau-r_m)/m$ para $k\le H=\lfloor m/2\rfloor$. Para $k=0$ el primer corte positivo alcanza $r_m$.

Del lado opuesto ponemos $l=m-k$. Con $l<L=\lceil m/2\rceil$, el siguiente inicio bajo implica $S_m-t\le l(\mu_m+d)\le lx_m$. Con $l=L$ la cota inferior sobre $t$ ya está verificada en $k=H$, incluso para $m_0=1$ por la reserva. Para $l\ge1$ el final del último bloque bajo contado implica $S_m-t\ge lx_m-(d+\sigma+2+\tau)\ge lx_m-4d$. Para $l=0$ se usa el propio total. Esto incluye todos los cortes del relleno intermedio, que tienen $k=H$ y $l=L$ simultáneamente.

La lectura de $m_0+1$ invierte precisamente la que acaba de verificarse. Si la pila termina antes, no hace falta esta comparación. La proyección y las palabras de rayos reales permiten concluir por el Teorema 1 indicado en el texto. No encontré objeciones.
