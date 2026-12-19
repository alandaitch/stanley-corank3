# Reservar capas de la escalera de rayos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Criterio de pared

Sea $Q$ simple de rango tres con $n$ puntos. Un centro $p$ fuera de $Q$ parte sus puntos en rayos de tamaños $g_1\ge g_2\ge\cdots$. Cada rayo de tamaño al menos dos es una recta de $Q$. Llamamos exteriores a las demás rectas de $Q$. Hay al menos dos rayos. Fijamos un orden de las partes de la escalera $E$ de los rayos. Su altura en la parte de tamaño $s$ con suma previa $c$ es $n-c-s$ para $c\le x<c+s$.

Elegimos un entero $0\le\ell\le\max(0,g_1-2)$. Sea $N=n-\ell$. Formamos una lista de tamaños con repeticiones.

- Cada recta exterior de tamaño al menos tres conserva su tamaño.
- Cada rayo de tamaño $s$ aporta $s-\ell$ si $s-\ell\ge3$.

Llamamos $K,J+2$ a los dos mayores tamaños de la lista. Completamos con doses si faltan. Ponemos $k=N-K$. Elegimos una copia de $K$ como mayor y llamamos secundarias a las demás entradas. Para $i\ge1$ sean $R_i=\sum_{\rm secundarias}(s-1-i)^+$ y
$$
 M=\binom N2-1-\sum_{\rm lista}\left(\binom s2-1\right).
$$

**Teorema.** Existe un ideal puro con la serie de $Q^*$ y proyección en $(x,y)$ contenida en $E$ si se cumplen estas dos condiciones.

1. Solo para $\ell>0$ y $J>0$ se pide
$$
 M\ge\lfloor k/2\rfloor+\binom{J+1}2. \tag{M}
$$
2. Para cada parte de tamaño original $s$ con suma previa $c$ se pide
$$
 s>\ell+2,\quad c<k\quad\Longrightarrow\quad R_{s-\ell-2}\ge c+1. \tag{R}
$$

**Elección sin comprobar (R).** Si falta un tercer rayo ponemos $g_3=1$. Tomamos $\ell=\max(0,g_3-2)$, $g_2$ primero y $g_1$ último. Solo esos dos rayos pueden tener $s>\ell+2$. El último queda fuera de $x<k$ pues $K\ge g_1-\ell$. Si el primero conserva tamaño al menos tres, hay una secundaria de tamaño al menos $g_2-\ell$. Así $R_{g_2-\ell-2}\ge1$. Solo queda (M) cuando corresponde.

**Aplicación.** Este criterio da Stanley para un punto de peso excepcional arbitrario y cualquier peso común $w$ en $Q$. Tras la dilatación, la proyección queda en la escalera de la contracción, también dilatada. Pegamos con [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). También sirve como pieza exterior de una lista de centros de pesos arbitrarios sobre una recta completa. En ese caso $p$ es el último centro, y los saltos de [RECTA_PERFILES, §§2 y 3](RECTA_PERFILES.md) deben verificarse con el orden usado en la pared. No se afirma que siempre exista una elección suficiente.

## 2. La serie tras reservar capas

Trabajamos primero con peso uno en $Q$. En $0\le z<\ell$ ponemos la parte de $E$ con $x+y\le n-3-z$. Las capas están anidadas y son puras hasta el corte, pues los maximales de $E$ tienen grado $n-2$.

El complemento de $E$ es la unión de cuadrantes con vértices $(c,n-c-s)$. Dos cuadrantes no se cruzan en grado menor que $n$. Cada uno empieza en grado $n-s$. En el símplice tridimensional completo descontaría $\binom{i+s-n+2}2$ monomios de grado $i\le n-3$. Un binomio con argumento superior menor que dos vale cero. En las capas reservadas solo se descuenta la parte con $z<\ell$. La que falta con $z\ge\ell$ es $\binom{i-\ell+s-n+2}2$.

Por [BANDAS, §1](BANDAS.md), falta un ideal de grado $N-3$ cuya serie en grado relativo $r=i-\ell$ valga
$$
 h'_r=\binom{r+2}2-\sum_{\rm lista}\binom{r+s-N+2}2,\qquad 0\le r\le N-3 .
$$
En efecto, el umbral que conserva cada rayo pasa a ser $n-s=N-(s-\ell)$. Una recta exterior no se descontó en la reserva. Su umbral pasa de $n-s$ a $N-s$ tras quitar el factor de grado $\ell$. Si $\ell>0$ su tamaño es a lo sumo $n-g_1+1\le N-1$, porque corta al mayor rayo en a lo sumo un punto. Así nunca se necesita descontarla en grado menor que $\ell$.

## 3. Tablero del interior

Para $\ell=0$ sirve directamente [D′](../../continuacion-2026-11-27/informe.md) aplicado a $Q$. Si $J=0$ usamos el símplice de grado $\le N-3$ con $x<N-K$. Con $K=2$ no corta nada. Con una entrada mayor descuenta exactamente un símplice trasladado en $N-K$. Es puro porque se puede seguir en $y$.

Supongamos $\ell>0$ y $J>0$. Cada tamaño procedente de un rayo se representa por un subconjunto de ese rayo. Estos conjuntos y las rectas exteriores se cortan de a dos en a lo sumo un punto. Se usan las incidencias en $Q$. No suponemos que la lista se realice en $N$ puntos.

**Tamaño del tablero.** Si una de las dos mayores viene del primer rayo, devolvemos los $\ell$ puntos a esa entrada. Su intersección con la otra sigue teniendo a lo sumo un punto. Si ninguna viene de ese rayo, sumamos el rayo original a ambas mayores. Las tres intersecciones por pares pierden a lo sumo tres puntos y $g_1\ge\ell+2$. En ambos casos $n\ge K+J+1+\ell$, es decir $k\ge J+1$.

**Diferencias.** Elegimos $\ell$ puntos del primer rayo fuera de su subconjunto residual. Si no queda tal entrada, elegimos $\ell$ puntos cualesquiera de ese rayo. Cada miembro residual toca el conjunto elegido en a lo sumo un punto. Tomemos además el miembro mayor de tamaño $K$. Fuera de la unión hay a lo sumo $k+1$ puntos.

Sea $B$ el número de secundarias de tamaño al menos $i+2$, para $i\ge2$. Cada una tiene al menos $s-2$ puntos fuera de esa unión. Las repeticiones cuestan a lo sumo $\binom B2$. Para $B\ge1$ resulta
$$
 R_i\le k+1+\binom B2+(1-i)B\le k+\binom B2 .
$$
Para $B=0$ basta $R_i=0$.

**Área.** Las $K$ filas de largo $k$ y las de largos $1,\ldots,k-1$ tienen área $\binom N2-\binom K2$. Cada secundaria de tamaño $s$ pide $\binom s2-1$ en la demanda ponderada. Por eso el margen es $M$. La primera cuenta omitía el $-1$ de la fórmula de $M$. La mayor se descuenta entera del área.

Con estas cotas rige la prueba de [CARA_RESERVADA, §2](CARA_RESERVADA.md). La condición (M) garantiza las filas libres. La cota de $R_i-k$ garantiza la diferencia estricta de restos. La proposición de cadenas de D′ da la pila con $k$ pisos, en el eje $x$, y la serie de §2.

## 4. La proyección

Usamos la [primera cadena de D′, Lema 16](../../avances-2026-11-29/rayos/RESULTADO.md). En la primera ronda hay $K\ge J+2$ filas de largo $k$, de modo que la etiqueta de nivel $i$ vale $\min(k,R_i)$. En el piso $x=c<k$ podemos hacer que la parte extrema que limita la altura en $y$ mida al menos
$$
 1+\#\{i:R_i\ge c+1\}.
$$
En efecto, la regla del Lema 16 mantiene el ladrillo en el extremo mientras su tamaño sea al menos dos. Usamos rectángulos de ancho $L$ en $z$ y altura $N-c-1-L$ en $y$ para cada corte $L$. En esa convención el ladrillo va primero en $z$. Se puede invertir la lista de partes en todos los pisos a la vez, lo que intercambia las coordenadas horizontales. La prueba de la cadena solo requiere las ofertas y el anidamiento ya verificados.

Para un rayo con $s\le\ell+2$ el cuadrante empieza por encima del grado residual. Si $c\ge k$ queda fuera de la pila. En los demás casos, (R) garantiza una parte de tamaño al menos $s-\ell-1$ en $x=c$. Por tanto en ese piso
$$
 y<N-c-1-(s-\ell-1)=n-c-s .
$$
El anidamiento extiende la cota a los pisos siguientes. Así la pila evita todos los cuadrantes. La trasladamos por $\ell$ en $z$. Los descensos que cruzan la unión caen en la última capa reservada porque la proyección está en $E$ y no se excede el grado permitido. Con las capas de §2 se obtiene el ideal puro buscado. $\square$

## 5. Dónde se detiene el criterio

En el plano proyectivo de orden siete, con un punto retirado, el recorte de cinco capas da $M=-49$. El recorte de cero capas sí funciona. La elección del número de capas importa.

**Fallo para todos los recortes.** Tomemos cuatro grupos de 29 puntos $\{i\}\times\mathbb F_{29}$, $i=0,1,2,3$. Unimos cada grupo con $p$ en una recta. Las demás rectas son las 841 gráficas $y=ai+b$ en esos cuatro valores de $i$. Cada par entre grupos fija $a,b$ de manera única. Los pares de un grupo y los pares con $p$ están cubiertos una sola vez.

- Para $0\le\ell\le24$ quedan cuatro tamaños $h=29-\ell\ge5$. Se tiene $K=h$, $k=87$ y $R_{h-2}=3$. El segundo rayo en cualquier orden tiene $c=29$. Haría falta $R_{h-2}\ge30$.
- Para $25\le\ell\le27$ se tiene $N\le91$. Las rectas exteriores solas dan $M\le\binom{91}2-1-841\cdot5=-111$.

Esto impide usar conjuntamente (M) y (R) para cualquier recorte de esta familia. El ejemplo ya está cubierto por [RY, Teorema 10](../../avances-2026-11-29/rayos/RESULTADO.md). El presupuesto pedido allí es 102 y hay 841 rectas exteriores. La obstrucción se refiere solo al criterio de esta nota.

**Recorte intermedio.** En la misma construcción tomemos las 27 abscisas de 0 a 26. Hay $n=783$ puntos en $Q$. Para $\ell=0$ el segundo rayo pide $R_{27}\ge30$ y solo hay 26. Con $\ell=2$ quedan 868 tamaños de 27, entre los 27 rayos residuales y las 841 exteriores. Dan $N=781$, $K=27$, $J=25$ y $k=754$. Ahora $M=789\ge377+325=702$ y $R_{25}=867\ge k$. Sirve cualquier orden. El ejemplo ilustra el efecto del recorte. También se resuelve por el Corolario 18 de RY.

[Revisión del conteo y de la primera cadena](REVISION_CAPAS_RAYOS.md). [Otra revisión del recorte con tercer rayo y de la versión general](REVISION_CUADRANTES.md). Ambas son de instancias de la misma familia de modelos.
