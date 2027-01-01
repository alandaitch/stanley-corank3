# Revisión de la cara por capas y los rayos extremos

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable con el margen corregido.** La construcción da una cara que cabe en la escalera de los rayos. Se admite cualquier recorte entero entre cero y el tamaño del rayo mayor menos dos, si hay un rayo largo. Una opción conserva los dos rayos mayores en extremos opuestos. El margen del tablero es $t-1$ con la definición de $t$ de la §2. La recta mayor se descuenta entera del área. Es una condición suficiente. En un plano proyectivo de orden siete falla el presupuesto del recorte.

Revisé el argumento contra [BANDAS, §1](BANDAS.md), [D′, §§1 a 4](../../continuacion-2026-11-27/informe.md), [CARA_RESERVADA, §2](CARA_RESERVADA.md), [RY, Lema 16](../../avances-2026-11-29/rayos/RESULTADO.md) y el pegado de [RECTA_PERFILES, §3](RECTA_PERFILES.md).

## 1. El recorte y la serie

Sea $Q$ de rango tres con $n$ puntos. Fijamos un centro $p$ fuera de $Q$. Los rayos por $p$ particionan $Q$. Todo rayo de tamaño al menos dos da una recta de la restricción a $Q$. Llamamos exteriores a las demás rectas de $Q$. Ordenamos los tamaños como $g_1\ge g_2\ge\dots$ para elegir el parámetro. El orden en la escalera $E$ puede ser otro. Ponemos $d=n-3$.

Elegimos un entero $0\le\ell\le\max(0,g_1-2)$. Sea $N=n-\ell$. Para $0\le z<\ell$ usamos la escalera $E$ en $(x,y)$ truncada a $x+y\le d-z$. La escalera tiene al menos dos partes porque $Q$ tiene rango tres. Sus maximales tienen grado $n-2$. Todo punto de grado menor que el límite de truncación conserva un sucesor. Así cada capa es pura y las capas quedan anidadas.

Un rayo de tamaño $s$ con suma previa $c$ excluye el cuadrante
$$
 x\ge c,\qquad y\ge n-c-s .
$$
Dentro de $x+y\le d$ estos cuadrantes son disjuntos. En efecto, para dos rayos en ese orden, el comienzo del segundo es al menos el extremo del primero. Un punto común tendría $x+y\ge n$. El vértice de cada cuadrante tiene grado $n-s$. Por tanto, en el símplice tridimensional y en grado $i\le d$, se pierden exactamente
$$
 \binom{i+s-n+2}{2}
$$
puntos por rayo si se toma todo el cuadrante a todas las alturas. Los binomios valen cero con argumento superior menor que dos. Para contar solo $z<\ell$ hay que restar de esa pérdida
$$
 \binom{i-\ell+s-n+2}{2}.
$$
En grado relativo $r=i-\ell$ este último término es $\binom{r+(s-\ell)-N+2}{2}$. Por eso el catálogo residual $\mathcal C$ contiene todas las exteriores de tamaño al menos tres sin cambio y, por cada rayo con $s-\ell\ge3$, una parte de tamaño $s-\ell$. Las rectas de dos puntos no aportan en los grados pedidos.

La pieza restante debe ser un ideal puro $G'$ de grado $N-3$ con serie
$$
 h'_r=\binom{r+2}2-\sum_{M\in\mathcal C}\binom{r+|M|-N+2}2,\qquad 0\le r\le N-3.
$$
Sumar $G'+\ell e_z$ a las capas da la serie de $Q^*$ por BANDAS. Si la proyección de $G'$ en $(x,y)$ cabe en $E$, la unión es un ideal. Sus maximales tienen grado $d$. Para $\ell=0$ se necesita la misma inclusión para el pegado exterior.

## 2. Las desigualdades del catálogo

Con $\ell>0$, representamos cada rayo conservado por un subconjunto cualquiera del tamaño residual dentro del rayo original. Dos miembros distintos del catálogo se cortan en a lo sumo un punto. No hace falta un espacio de tamaño $N$ con estas incidencias.

Cada miembro tiene tamaño a lo sumo $N-1$. En efecto, el rayo mayor recortado mide $g_1-\ell\le n-1-\ell$ porque $Q$ tiene rango tres. Cualquier otro miembro corta al rayo mayor original en a lo sumo un punto. Mide por tanto a lo sumo $n-g_1+1\le N-1$.

Sean $K$ y $J+2$ los dos mayores tamaños del catálogo si hay al menos dos miembros. Si uno proviene de $g_1$, restauramos sus $\ell$ puntos para contar la unión con el otro. El rayo restaurado sigue cortando al otro en a lo sumo un punto. Así $n\ge K+J+2+\ell-1$. Si ninguno proviene de $g_1$, usamos las dos mayores y el rayo original completo. Por inclusión y exclusión $n\ge K+J+2+g_1-3\ge K+J+1+\ell$. En ambos casos $k=N-K\ge J+1$.

Para el conteo de incidencias usamos solo un conjunto $U$ de $\ell$ puntos descartados en el rayo mayor. Si dicho rayo sigue en el catálogo, $U$ es disjunto de su porción conservada. Los otros miembros cortan a $U$ en a lo sumo un punto. Sea $L_0$ un miembro de tamaño $K$. Para cada $i\ge2$ sea $B$ el número de secundarias $M$ de tamaño al menos $i+2$. Escribimos $R_i=\sum_{M\ne L_0}(|M|-1-i)^+$. Cada secundaria activa tiene al menos $|M|-2$ puntos fuera de $U\cup L_0$. Allí hay a lo sumo $n-\ell-K+1=k+1$ puntos distintos. Las repeticiones suman a lo sumo $\binom B2$. Para $B\ge1$ resulta
$$
 R_i\le k+1+\binom B2+(1-i)B\le k+\binom B2.
$$
Si $B=0$, la demanda es nula. La cota solo se requiere para $i\ge2$ en el Lema 3 de D′. Con $\ell=0$ el catálogo es el de $Q$ y sirven las cotas originales de D′.

**Margen.** Definimos
$$
 t=\binom N2-\sum_{M\in\mathcal C}\left(\binom{|M|}2-1\right).
$$
La fila de cálculo pertinente es
$$
 \left(\binom N2-\binom K2\right)
 -\sum_{M\ne L_0}\left(\binom{|M|}2-1\right)=t-1.
$$
La recta mayor sale entera del área. Para dos o más rectas basta pedir
$$
 t-1\ge \lfloor k/2\rfloor+\binom{J+1}2 .
$$
Así se aplica el Lema 2 de D′. Las diferencias consecutivas de las demandas son las cantidades de secundarias que llegan a cada índice. La desigualdad sobre $R_i$ da el Lema 3 y, por tanto, las cadenas de la Proposición 4. La identificación de la serie usa el truncamiento de CARA_RESERVADA, §2. Solo hacen falta los coeficientes hasta grado $N-3$. En particular no hay que interpretar la cantidad de partes unitarias como una cantidad de rectas de un espacio nuevo.

## 3. Qué rayos conservados caben en la pared

Apilamos D′ a lo largo de $x$. Aquí medimos los cortes $L$ sobre $y$. Los rectángulos son $[0,L)\times[0,W-L)$ en $(y,z)$, donde $W$ es la masa del piso. La cara que queremos controlar es $z=0$. Se tiene $x<k=N-K$.

- Con $\ell=g_1-2$, todo cuadrante excluido empieza en grado al menos $n-g_1=N-2$. El grado de $G'$ es $N-3$. Sirve cualquier orientación.
- Con $\ell=g_2-2$, ponemos $g_1$ al final en $E$. Solo este rayo puede seguir largo. Su cuadrante empieza en $x=n-g_1$. Si sigue largo, $K\ge g_1-\ell$ y por tanto $x<N-K\le n-g_1$.
- Con $\ell=g_3-2$, ponemos $g_2$ primero y $g_1$ último. Solo estos dos rayos pueden seguir largos. El de $g_1$ queda cubierto como antes. Para $g_2$ hace falta $y<n-g_2$.

En el último caso, si $g_2-\ell\ge3$, hay al menos dos rectas en el catálogo y $J+2\ge g_2-\ell$. La primera oferta de D′ es $k$ en todos los niveles. Cada $R_i$ con $1\le i\le J$ es positivo. Por ello la primera cadena tiene $J$ etiquetas positivas y da un ladrillo de tamaño $J+1$ en el primer piso. Lo colocamos **al final** en esta convención. Equivale a ponerlo primero cuando se miden los cortes en $z$. El último corte propio del primer piso es $(N-1)-(J+1)=N-J-2$. La altura en $y$ en $z=0$ es ese corte, con extremo excluido. Por anidamiento, en toda la pila
$$
 y<N-J-2\le n-g_2.
$$
Así se evita también el cuadrante inicial. Si $g_2-\ell\le2$, ese cuadrante ya empieza por encima del grado residual.

Si no queda ninguna recta larga, basta el símplice de grado $N-3$. Si queda una sola, sirve el símplice con $x<N-K$. Para las tres orientaciones indicadas, cualquier rayo todavía largo es entonces el último. Si además se quiere permitir una posición arbitraria para ese único rayo residual, se puede quitar directamente su cuadrante del símplice en todas las alturas. La serie es la misma y los puntos de grado inferior conservan su sucesor en $z$.

En particular, si hay a lo sumo dos rayos de tamaño al menos tres, se puede tomar $\ell=0$ y los dos extremos indicados. En ese caso se aplica D′ directamente a $Q$ sin presupuesto adicional. Con un solo rayo largo basta el extremo final. Sin rayos largos el grado basta.

## 4. Criterio para otros órdenes

Con la misma primera cadena al final, el [Lema 16 de RY](../../avances-2026-11-29/rayos/RESULTADO.md) da un criterio adicional cuando hay al menos dos rectas residuales. En el piso $b$ su ladrillo mide al menos
$$
 \lambda_b=1+\#\{i\ge1:\min(k,R_i)\ge b\}.
$$
Si ya desapareció, la última parte mide al menos uno. La prueba de ese lema solo usa las ofertas iniciales, las cadenas y la regla de anidamiento de D′, que acabamos de verificar para el catálogo.

Sea $s$ un rayo con $s-\ell\ge3$ y $c$ su prefijo en $E$. Si $c\ge k$ el cuadrante no toca la pila. Si $c<k$, basta
$$
 R_{s-\ell-2}\ge c+1 .
$$
En efecto $\lambda_{c+1}\ge s-\ell-1$. La altura en $y$ del piso $c+1$ es a lo sumo $N-c-1-\lambda_{c+1}\le n-c-s$. Cubre también los pisos siguientes por anidamiento. Esto permite ensayar cualquier $\ell$ del intervalo de la §1 con un orden dado.

## 5. Aplicación y límite

La cara del ideal completo en $z=0$ cabe en la escalera de rayos. Al dilatar por $w$ se conserva la inclusión. Esto da el último apoyo de una lista de RECTA_PERFILES cuando la condición (1) se verifica con el orden final elegido. No basta permutar el último perfil después de comprobar (1). Con un único centro excepcional, la condición entre centros es vacía y se obtiene H para las instancias que cumplen el criterio. Si $Q$ tiene rango menor que tres, su pieza es vacía y se usa directamente el conteo por soportes.

**Obstrucción al recorte.** En $\mathrm{PG}(2,7)$ elegimos un punto $p$ y tomamos los otros $n=56$ como $Q$. Hay ocho rayos de siete puntos y 49 exteriores de ocho. Para cualquiera de los tres recortes de la §3 se tiene $\ell=5$, $N=51$, $K=8$, $J=6$ y $k=43$. El margen vale
$$
 t-1=\binom{51}2-49\left(\binom82-1\right)-1=-49.
$$
El presupuesto pide $21+21=42$. La demanda supera incluso el área. Esto descarta el tablero residual de D′ con estas capas. No excluye otro ideal. De hecho $\ell=0$ funciona por la §4. En $Q$ se tiene $k=48$ y $R_5=48\cdot2+8=104$. Todo prefijo menor que 48 satisface la condición. El caso de los planos ya tenía otros argumentos en RY.

## 6. Un ejemplo donde falla todo el criterio combinado

Tomamos los puntos de $Q=\{0,1,2,3\}\times\mathbb F_{29}$ y agregamos $p$. Las rectas por $p$ son los cuatro grupos de abscisa fija con $p$. Las otras rectas son
$$
 \{(i,ai+b): i\in\{0,1,2,3\}\},\qquad a,b\in\mathbb F_{29}.
$$
Dos puntos de abscisas distintas determinan un único $a$ y un único $b$ porque la diferencia de abscisas es invertible. Dos puntos de la misma abscisa determinan su grupo con $p$. Esto verifica la geometría de rango tres. Se trata del diseño transversal $TD(4,29)$ con centro añadido. Hay $n=116$ puntos de $Q$, cuatro rayos de 29 y $29^2=841$ exteriores de tamaño cuatro.

- Si $0\le\ell\le24$, los cuatro rayos residuales miden $h=29-\ell\ge5$. Se tiene $K=h$, $N=116-\ell$ y $k=87$. En el nivel $h-2$ las tres secundarias de tamaño $h$ aportan uno cada una. Las exteriores no aportan porque $h-2\ge3$. Así $R_{h-2}=3$. En todo orden el segundo rayo empieza en $c=29<k$ y pide $R_{h-2}\ge30$ en la §4. No se cumple.
- Si $25\le\ell\le27$, se tiene $N\le91$. Las exteriores solas dan $t-1\le\binom{91}2-1-5\cdot841=-111$. El margen es negativo antes de descontar los rayos residuales.

En el primer tramo falla incluso una reordenación de los ladrillos de las cadenas de D′ en esta orientación. En el piso $c+1=30$ se necesita una parte extrema de tamaño al menos $h-1$ para no entrar en el cuadrante del segundo rayo. Un ladrillo tan grande requeriría una etiqueta del nivel $h-2$ de valor al menos 30. Todas las etiquetas de ese nivel suman tres.

**H sí vale.** En el [tablero original de RY, Teorema 10](../../avances-2026-11-29/rayos/RESULTADO.md) se tiene $e=841$, $k=87$, $J=4-2=2$ y $g_2=29$. El presupuesto es $\lfloor87/2\rfloor+\binom22+2\cdot29=102\le841$. También aplica el Corolario 18. Su única desigualdad, para $i=1$, pide $2(3-1)=4$ y las exteriores aportan $E_1=2\cdot841=1682$. El pegado del Lema 14 y la [dilatación de ASINTOTICO, §2](../h-salto/ASINTOTICO.md) permiten pesos $a,w$ positivos arbitrarios. El ejemplo refuta únicamente la suficiencia universal del criterio de recortes y primera cadena.
