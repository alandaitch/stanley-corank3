# Tres clases dobles y el tamaño de un posible caso pendiente

**Teorema.** Tres puntos tienen peso dos. Todos los restantes tienen peso uno.
Sean $V$ la cantidad de unitarios y $J+2$ la segunda mayor masa de recta.
Si $J≥17$ o $V≥240$, el dual tiene un ideal puro.
También se permiten dilataciones comunes.
La demostración incluye una enumeración finita entera.

## Presupuesto y límites de búsqueda

Llamemos $K$ a la mayor masa. Sea $k=V+6-K$ la masa fuera de una máxima $A$.
Denotemos por $B$ una segunda recta de peso $J+2$.
Sea $e$ la cantidad de rectas sin puntos dobles.
El [presupuesto firmado](REGIMENES_PARA_CLASES_DOBLES.md) vale $e$ para tres dobles colineales.
En efecto, su descuento $Δ$ vale dos. Para los no colineales, $Δ=3$, dando presupuesto $e-1$.
Así un fallo requiere $e≤T+\binom J2$, siendo $T$ las rondas contadas.

Podemos suponer $1≤J≤47$ por la [cota $16t$](COTA_POR_NUMERO_DE_DOBLES.md).
Un tablero sin niveles cubre $J=0$.
También podemos suponer $J<k<32(J+2)^2$ por los [regímenes anteriores](REGIMENES_PARA_CLASES_DOBLES.md).
El caso $J=k$ tiene soporte en dos rectas. Siempre $J≤k$.
Podemos exigir más de cuatro clases fuera de $A$ por el [teorema de cuatro exteriores](../local/CUATRO_EXTERIORES.md).

Definamos $E=\lfloor k/2\rfloor+\binom J2$. Por el [lema de rondas](../local/DOS_CLASES_DOBLES.md) tenemos $e≤E$.
Para $j≥1$, $D_j$ cuenta las secundarias de masa al menos $j+2$.
Sea $h_j$ el máximo $v≥0$ con $v+(j+1)\binom v2≤D_j$.
El mismo lema da, para $3≤m≤J+2$,
$$mT≤k+\sum_{j=1}^{m-2}(m-j-1)(1+h_j).$$
Aplicamos esta desigualdad hasta $m=12$, además de $2T≤k$.
Las exteriores con masa suficiente son hasta $\min(e,\lfloor\binom V2/\binom{j+2}2\rfloor)$.
Hasta tres rectas pasan por varios dobles.
En cada uno de los tres lápices, una recta con un solo doble necesita $j$ unitarios.
Estas rectas aportan a lo sumo $\lfloor3V/j\rfloor$ en total.
Otra cota para $D_j$ es
$$\left\lfloor\frac{Kk+\binom k2+3(V+1)}{\binom{j+2}2}\right\rfloor.$$
En efecto, la suma de parejas de copias en las secundarias vale
$Kk+\binom k2+\sum_{p\ \mathrm{doble}}(d_p-1)$.
Cada grado $d_p$ vale hasta $V+2$.
Estas cotas crecientes en $e$ permiten usar primero $E$ y después cada candidato $e$.

## Uniones a las dos rectas elegidas

Escribamos $a,b$ para sus cantidades de dobles.
Los indicadores $h,s$ registran un doble compartido o un unitario compartido.
Valen $a+b-h≤3$ y $h+s≤1$.
Sobre $A,B$ quedan $x=K-2a-s$, $y=J+2-2b-s$ unitarios exclusivos.
Fuera de $A$ hay $U=k-6+2a$ unitarios.
Imponemos $x,y≥0$, $x+y+s≤V$ y $k-3+a>4$. En particular, $U>0$.
Escribamos $a_0=\mathbf1_{a=0}$ y $b_0=\mathbf1_{b=0}$.

- Las $xy$ uniones cruzadas son distintas. Cada doble exterior bloquea un emparejamiento entre ambos lados.
  Por tanto $e≥a_0+b_0+xy-(3-a-b+h)\min(x,y)$.
- Cada unitario exterior ve al menos $K-3-a$ unitarios interiores por rectas sin dobles.
  Cada recta útil tiene un punto interior y hasta $J+1$ exteriores.
  Así $e≥a_0+K-3-a$ y $(e-a_0)(J+1)≥U(K-3-a)$.
  Se sigue $K≤E+6$.
- A cada unitario interior le bloquean hasta $(3-a)(J-1)$ uniones exteriores.
  Cada recta bloqueadora contiene ese unitario y un doble. Pesa hasta $J+2$.
  Las familias útiles para distintos interiores son disjuntas.
  Así $e≥a_0+(K-2a)\lceil(U-(3-a)(J-1))^+/(J+1)\rceil$.
- Entre los $U$ unitarios exteriores cada punto pierde hasta $3(J-1)$ vecinos por los lápices.
  Las rectas restantes distintas de $A$ alojan hasta $(J+2)(J+1)$ parejas ordenadas.
  Entonces $e(J+2)(J+1)≥U(U-1-3(J-1))$.

También puede usarse $(k-6)^+$ en lugar de $U$ en la última condición.
Si la expresión resultante es positiva, ya es creciente a partir de ese valor.

## Pares cubiertos por las rectas sin dobles

Si $e=0$, retenemos el registro sin este filtro. Para $e>0$, sea $H$ su longitud máxima.
Tenemos $2≤H≤\min(V,K)$. Llamemos $I$ al total de incidencias de las $e$ rectas.
Un unitario fuera de la recta de tamaño $H$ pierde hasta tres uniones por dobles.
Por ello las uniones restantes con esa recta suman al menos $(H-3)^+(V-H)$ incidencias.
Cada una de las otras $e-1$ rectas necesita al menos una incidencia adicional.
Si cruza la elegida, sirve su punto sobre ella. Si la evita, sus incidencias estaban libres.
Así
$$I≥H+e-1+(H-3)^+(V-H).$$
Si $d_x$ cuenta las incidencias exteriores del unitario $x$,
$$\sum_x d_x(d_x-1)≤e(e-1),\qquad I(I-V)≤Ve(e-1).$$
La primera cuenta intersecciones de rectas ordenadas. La segunda usa Cauchy-Schwarz.
Además $I≤H+(e-1)\min(H,J+2)$ y $I≥H+2(e-1)$.
A suma acotada, el máximo de $\sum\binom{l_i}2$ concentra unidades en las longitudes mayores.
En efecto, trasladar una unidad desde $u$ hasta $v≥u$ incrementa la suma en $v-u+1$.
Se fija la primera longitud $H$. Para las restantes se parte de dos.
Se completa sucesivamente hasta $\min(H,J+2)$, respetando la cota superior de $I$.

Cada lápiz particiona los $V$ unitarios. Sus grupos tienen hasta $K-2$ puntos.
Los $H$ puntos elegidos pertenecen a grupos distintos en cada lápiz.
Con masa $n$, al menos $r$ grupos no vacíos y techo $c$, usamos primero
$\max(r,\lceil n/c\rceil)$ unidades, una por grupo. Después concentramos la masa restante.
Esto da la máxima cobertura de pares en tal partición.
Si $n=r=0$, la cobertura es cero.
La suma de estas tres cotas limita las parejas de rectas incidentes con dobles.

Si $K>J+2$, hay una única recta principal. Recorremos su cantidad $a$ de dobles.
Con $a=0$ hace falta $H=K$.
Con $a>0$ hace falta $H≤J+2$, y la principal cubre $\binom{K-2a}2$ parejas una sola vez.
En cada lápiz incidente se retira esa parte, quedando al menos $H-1$ grupos.
La masa restante es $V-K+2a$ y el nuevo techo es $J$.
Los lápices no incidentes también tienen techo $J$, sobre toda la masa original.
Tomamos la mayor cota válida entre los cuatro valores de $a$.
Cualquier pareja de unitarios debe estar cubierta por alguna de las familias anteriores.
Si la suma de las capacidades queda debajo de $\binom V2$, descartamos el registro.

## Enumeración exhaustiva

Los rangos anteriores son enteros y explícitos.
El [primer barrido](sonda_tres_dobles.cpp) recorre $J,k,K,e$ y todas las intersecciones admisibles.
El [segundo filtro](pares_duales.py) prueba todos los $H$ y aplica ambas capacidades.
Se evaluaron 27.487 cuádruplas en este último filtro.
Para $J=1,\ldots,16$ los máximos $V$ retenidos fueron, respectivamente,
$$5,12,19,29,40,54,68,82,92,111,132,154,163,187,213,239.$$
Para $17≤J≤47$ no quedó ninguna cuádrupla.
Eso prueba la afirmación. La [dilatación](UNA_CLASE_DOBLE.md) da el caso escalado. □

Una [segunda implementación en C++](../hall/rev_tres_clases_dobles.cpp) usó máscaras etiquetadas para ambas rectas.
Calculó los límites cuadráticos mediante búsqueda binaria. Reprodujo las 47 salidas y los 27.487 registros.
[Primer barrido](sonda_tres_dobles.log) · [Segundo filtro](pares_duales.log) · [Control independiente](../hall/rev_tres_clases_dobles.log)

Las cuádruplas retenidas son parámetros necesarios. Su existencia geométrica sigue pendiente.
No se deduce una falla de Stanley ni del algoritmo a partir de ellas.
