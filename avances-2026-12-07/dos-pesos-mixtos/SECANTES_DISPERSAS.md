# Separar los grupos de marcas cuando hay pocas rectas restantes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Tomamos $r$ fijo, con las marcas $T$ de rango tres, los $n$ ordinarios de peso $w$ y las cantidades $S,K$ de [SECANTES_LOCALES](SECANTES_LOCALES.md). Los pesos $a_v,w$ son enteros positivos. Llamamos $e$ a la cantidad de rectas restantes, las que no contienen ninguna marca. Sea
$$
 b=\max\left(1,\max_{F\text{ secante}}\left\lceil\frac{\sum_{v\in F\cap T}a_v}{w}\right\rceil\right).
$$
Con ninguna secante tomamos $b=1$. Una marca está activa si pertenece a alguna secante. Pedimos para el dual de la expansión de $T$ un ideal puro con la serie pedida que se proyecte dentro de la escalera de un orden $\pi$ de sus pesos. Todas las marcas de peso mayor que $bw$ deben preceder en $\pi$ a las demás. Son inactivas. Si ninguna supera $bw$, basta cualquier orden con esa inclusión.

**Teorema.** En toda sucesión con $n\to\infty$ supongamos
$$
 e=o(n^2),\qquad K=o(n),\qquad SK=o(n),\qquad
 b=o(n/\sqrt e).
 \tag{1}
$$
Entonces vale Stanley para el dual de la expansión desde cierto índice. La prueba es a mano. La última condición se puede reemplazar, para un $\epsilon>0$ fijo, por
$$
 bK=o(n),\qquad b\sqrt e\le(1-\epsilon)n .
 \tag{2}
$$

Para cuatro marcas en rango tres sirve cualquier orden de proyección por [EXTENSION_CENTROS, §3](EXTENSION_CENTROS.md). Así, bajo las tres primeras condiciones de (1), se admiten en cada secante varias marcas de peso mayor que $w$, incluso con cocientes respecto de $w$ que tiendan a infinito si su suma es $o(n/\sqrt e)$. Para marcas colineales ya sirve [CENTROS_FIJOS](CENTROS_FIJOS.md).

## 2. Las partes ordinarias disponibles

Trabajamos por subsucesiones de una supuesta sucesión de fallos. Ponemos $x=\sqrt e$. Las incidencias de las marcas cubren $O_r(nK)=o(n^2)$ pares ordinarios. Como en [MARCAS_LIVIANAS, §4](MARCAS_LIVIANAS.md), tenemos $K=O(x)$, $x=o(n)$ y $e\ge(1-o(1))n$. En efecto las rectas con más de $(1+\delta)\sqrt n$ ordinarios, para $\delta>0$ fijo, cubren $o(n^2)$ pares. Su incidencia total es $O_\delta(n)$ por Cauchy y la cota de intersecciones. Para el resto basta dividir la cantidad de pares por la cota de pares en cada recta y dejar $\delta$ arbitrario. La cota $K=O(x)$ sale de contar enlaces hacia una recta máxima como en la nota citada.

Basta probar el resultado con (2), pues la última condición de (1) la implica, por ejemplo con $\epsilon=1/2$. Para $2\le j\le b$ hay al menos $c_\epsilon n$ restantes de tamaño mayor que $j$, con $c_\epsilon>0$. En efecto, las restantes de tamaño a lo sumo $b$ cubren a lo sumo
$$
 eb^2/2\le (1-\epsilon)^2n^2/2
$$
pares. Descontadas además las rectas con marcas y las de más de $2\sqrt n$ puntos ordinarios, falta una fracción positiva de los pares. Cada recta que los cubre aporta a lo sumo $2n$ pares. Por tanto, cuando $b\ge2$ se tiene $b<K$. Así $b^2=o(n)$ y $b=o(x)$.

Cada una de esas restantes de tamaño mayor que $j$ aporta una parte de tamaño exacto $j$ en unidades de $w$. Como en MARCAS_LIVIANAS, para $j=o(n/x)$ se obtiene la cota mejor de $(1-o(1))n$ partes de ese tamaño. Esto permitirá conservar una fracción positiva de cada demanda. Usaremos el balance por rectas y el lema de continuación de §§2 y 5 de esa nota.

## 3. Cambiar de secante

Al principio de cada piso reservamos una zona de masa fija $A+Lw$, con $A$ la suma de pesos marcados y
$$
 L=(2r+3)(b+K).
$$
Las marcas de peso mayor que $bw$ van siempre al principio, en el orden de $\pi$. Después de cada una dejamos separadas tantas unidades como su incremento máximo en la continuación. Ese máximo es a lo sumo $K-1$ y solo depende de sus rayos con una marca. Durante todo el prefijo esta sección permanece fija. Describimos las posiciones a partir de su final.

Las otras marcas tienen masa total $D\le rbw$. Ordenamos las secantes en cualquier orden. Para cada una, con $g$ ordinarios, ponemos primero las marcas ajenas a ella, individuales y sin incrementos, y después la parte de las marcas de esa secante con incremento $jw$, para $j=g-1,\ldots,0$. A la derecha completamos la zona con unidades. En cada paso interno se acorta la parte en $w$. La ventana vale por [SECANTES_LOCALES, §2](SECANTES_LOCALES.md).

Al llegar a $j=0$, las partes marcadas en la zona que cambia tienen cortes
$$
 0=s_0<s_1<\cdots<s_d=D .
$$
Incluimos su frontera final. Todas las diferencias son a lo sumo $bw$. En el siguiente piso ponemos al principio de esa misma zona una composición **ordinaria** dada por las posiciones
$$
 p_i=w\lfloor s_i/w\rfloor .
$$
Omitimos las repeticiones. Toda parte mide a lo sumo $b$ unidades. Las posiciones positivas son cortes con testigo $s_i$ en la ventana. Todos los cortes posteriores a $p_d$ tienen testigo porque $p_d>D-w$ y después de $D$ había unidades. Por tanto después de $p_d$ colocamos las marcas que cambian en el orden que queramos. Completamos con unidades hasta la misma frontera fija.

Hacemos dos operaciones.

1. Acortamos simultáneamente en una unidad por paso todas las partes ordinarias iniciales que aún miden al menos dos. Dejamos las unidades liberadas a la derecha de la parte que las liberó. Cada corte nuevo tiene su extremo anterior a distancia $w$. Los intervalos originales conservan su masa. En total cada parte inicial de tamaño $u\ge2$ habrá usado una parte de cada tamaño $u,\ldots,2$.
2. Ya hay $p_d/w$ unidades iniciales. En cada paso llevamos una de ellas al final de la zona. La lista preparada se desplaza $w$ a la izquierda y los testigos quedan a distancia $w$. En la parte final solo se agregan cortes sobre unidades y se conserva la frontera. Toda la lista puede empezar así en el origen de la zona que cambia.

Para la próxima secante preparamos todas las marcas ajenas y después las suyas seguidas de unidades. Basta fusionar estas últimas marcas y $g'-1$ unidades si la próxima tiene $g'$ ordinarios. Para la salida final preparamos el orden $\pi$ con las unidades de cada incremento máximo después de su marca. Todas las reservas caben porque las unidades iniciales suman a lo sumo $rb$ y las de preparación a lo sumo $rK$. La salida final se puede repetir. Si no hay secantes basta la continuación sin prefijo.

## 4. Presupuesto del prefijo

Con secantes, hasta la salida final hemos usado $T_0=S+O_r(b)$ pisos. Vale
$$
 KT_0=o(n),\qquad T_0=o(\sqrt n),\qquad L=O_r(K).
$$
Aquí $S=O_r(K)$, $S^2=o(n)$ y usamos (2). La zona fija gasta $O(LT_0)=o(n)$ unidades y solo $O_r(1)$ partes de cada tamaño mayor. En efecto, cada secante requiere un solo cambio y en cada cambio hay a lo sumo $r$ partes iniciales que disminuyen. El número de secantes es a lo sumo $\binom r2$.

A la derecha de la zona fija aplicamos la construcción de [SECANTES_LOCALES, §4](SECANTES_LOCALES.md). Si $nT_0=o(e)$ bastan unidades. Si $e=O(nT_0)$ elegimos como allí $\sqrt{T_0}=o(h)$, $h=o(H)$ y $H=o(n/x)$, con $H$ potencia de dos. Se llenan los $T_0$ pisos en un intervalo fijo de masa $n-T_0-L$ en unidades, con anchos hasta $h$. Después se mantienen las marcas preparadas durante la alineación y la división por mitades. La preparación ya no contiene partes ordinarias mayores que uno en la zona fija. El coste extra allí es $O(LH)=o(n)$. La longitud final es $t=o(n/K)$. Se usan a lo sumo $3n/4+o(n)$ unidades en esta segunda rama. En la primera se usaron $o(e)$.

Para los tamaños $j\ge2$ usados en el llenado de la derecha se tiene $j=o(n/x)$ y se usaron a lo sumo $5n/8+o(n)$ partes por tamaño, incluidos los cambios de §3. Hay al menos $(1-o(1))n$ disponibles. Para los tamaños usados exclusivamente en §3 alcanza la cota $c_\epsilon n$ de §2. Todos los tamaños usados son $o(x)$ y las cantidades disponibles divididas por $K$ tienden uniformemente a infinito. Se cumplen las condiciones de MARCAS_LIVIANAS, (4).

Cada marca consumió $t-S_v$ ceros, donde $S_v$ cuenta los ordinarios de las secantes por ella. Como dispone de al menos $(n-S_v)/K$ ceros quedan suficientes. Se aplica el lema de continuación en orden $\pi$. Las torres iniciales se forman por fusión y en el resto de la zona ordinaria del último piso hay solo unidades y parejas. Así pasa la ventana. El pegado de la pieza de $T$ por la proyección supuesta concluye la prueba. $\square$

## 5. Por qué redondear cada corte

Una sola parte ordinaria para reemplazar todas las marcas pediría alcanzar $D-w$. Cuando hay varios grupos separados, esa longitud puede superar todos los tamaños disponibles. Al redondear hacia abajo cada corte se usa solo la mayor diferencia entre posiciones consecutivas, redondeada hacia arriba. En cambio, si $b\sqrt e\ge n$ la cuenta de pares de §2 puede dejar de garantizar una sola parte de tamaño $b$. La prueba no cubre todos los pesos.

[Revisión independiente](REVISION_SECANTES_DISPERSAS.md).
