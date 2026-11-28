# Dos clases dobles en cualquier matroide de rango tres

**Teorema.** Sean dobles dos clases paralelas de una matroide de rango tres.
Las demás clases tienen multiplicidad uno.
Entonces el vector $h$ del dual es una O-sucesión pura.
También se permite multiplicar todas estas multiplicidades por un entero positivo común.

Trabajamos en la simplificación, con pesos dos en $x,y$ y uno en los demás puntos.
Las pruebas aceptan espacios lineales finitos, incluso si carecen de representación sobre un cuerpo.
Podemos quitar los lazos de la matroide de rango tres.
En el dual son coloops y conservan el polinomio $h$ por conificación.

## Reducciones geométricas

Llamaremos exteriores a las rectas que evitan $x,y$. Sea $e$ su cantidad.
La recta $xy$ contiene $f$ unitarios.
Fuera de ella, cada lápiz centrado en $x$ o $y$ particiona los unitarios.
Sus partes son las incidencias unitarias de sus rectas distintas de $xy$.

**Lema 1.** Basta considerar lápices con al menos dos partes de tamaño tres o superior.

**Demostración.** Supongamos que en el lápiz de $y$ hay hasta una parte grande.
Quitamos $y$, con sus dos copias.
Aplicamos el [teorema para un doble y dos cotas simultáneas](RECTA_MAS_UN_CENTRO.md).
En la contracción de $y$ elegimos como grupos extremos la parte compartida y la mayor restante.
Todos los grupos intermedios pesan hasta dos.
Así, la inserción de $y$ cumple la sección «Núcleo ponderado con cotas de dos coordenadas».
La base de rango dos, si aparece, tiene todos sus puntos en una recta.
En ese caso el soporte original está cubierto por dos rectas.
El [teorema de dos rectas](../raiz/DOS_RECTAS_COMPLETO.md) da también ese caso. □

Sean $K$ y $J+2$ las mayores masas de dos rectas distintas $A,B$, respectivamente.
Sea $k$ la masa fuera de $A$. Entonces hay $U=K+k-4$ unitarios en total.
La intersección pesa hasta dos. Por tanto $J\le k$.
Si $J=k$, todo el espacio queda en $A\cup B$.
Podemos suponer $J<k$ y más de cuatro clases fuera de $A$.
Para las otras geometrías aplicamos el [teorema de cuatro exteriores](CUATRO_EXTERIORES.md).
También podemos suponer $1\le J\le16$.
El [teorema de regímenes](../raiz/REGIMENES_PARA_CLASES_DOBLES.md) cubre $J\ge17$.
Para $J=0$ basta el tablero sin niveles.

## Presupuesto y rondas

En el [algoritmo firmado](../raiz/UNA_CLASE_DOBLE.md) las demandas son
$$R_i=\sum_{L\ne A}(w(L)-i-1)^+\quad(1\le i\le J).$$
El presupuesto vale $e$, porque los dos lápices comparten exactamente una recta.
El lema de vida citado vale para cualquier número de clases dobles.
El tablero tiene $K$ filas de longitud $k$ y una fila de cada longitud menor positiva.
Si sale el primer nivel inicialmente, terminamos inmediatamente: existen $K\ge J+2$ filas completas.
En otro caso, las reservas iniciales son simples, distintas y menores que $k$.
Entonces cobran exactamente.
Tomamos el [descuento de reservas iniciales](../geometry/UN_PESO_Y_MUCHOS_PUNTOS.md).
Si $q$ niveles reciben $k$ en la primera ronda, alcanza
$$e\ge T+\binom J2-\binom{J-q}2.\tag{1}$$
Aquí $T$ cuenta rondas regulares con diferencia uno entre las dos ofertas iniciales.
Para utilizar (1) por contradicción basta acotar las rondas anteriores al primer fallo.

Sea $D_j=R_j-R_{j+1}$, donde $R_{J+1}=0$.
Cuenta las secundarias de masa al menos $j+2$.
Definamos $h_j$ como el máximo entero $v$ con $v+(j+1)\binom v2\le D_j$.
Sea $u_i$ la oferta del nivel $i$ dentro de una ronda.

**Lema 2.** Para cualquier entero $m$ entre tres y $J+2$,
$$2T\le k,\qquad mT\le k+\sum_{j=1}^{m-2}(m-j-1)(1+h_j).\tag{2}$$

**Demostración.** En la primera ronda contada quedan a lo sumo $k$ filas.
Toda ronda contada con $j$ niveles regulares consume al menos $j+1$ filas.
Esto prueba $2T\le k$.
Las rondas con exactamente $j$ regulares forman un intervalo.
Después de su primera ronda, el nivel $j$ necesita a lo sumo $D_j$ unidades.
En efecto, las diferencias consecutivas sólo disminuyen mientras ambos niveles pagan ofertas regulares.
Cuando sale $j+1$, su pago tampoco supera el de $j$.
Si el nivel inferior se recorta con saldo cero, la misma desigualdad subsiste.
Para $j=J$, el saldo inicial ya era $D_J$.
Consideremos las rondas contadas posteriores a aquella primera ronda.
Si aún faltan $b$ de ellas, subsisten al menos $(j+1)b$ filas.
Como $u_0>u_1$, se tiene $u_j<k$.
Quedan a lo sumo $j+u_j$ filas por unicidad de longitudes menores que $k$.
Luego el pago actual alcanza $1+(j+1)(b-1)$.
La suma limita la cantidad posterior de rondas por $h_j$.
Un prefijo $j$ contribuye así hasta $1+h_j$ rondas contadas.
Cobrar $m$ filas por ronda sobreestima sólo los prefijos $j<m-1$.
La corrección correspondiente da (2). □

Se usa (2) para $m\le12$, junto con $2T\le k$.
Todas las $D_j$ admiten la cota $e+1+\lfloor2(U-f)/j\rfloor$.
Cada parte de tamaño al menos $j$ utiliza $j$ unidades de uno de los lápices.
La recta común aporta hasta uno, y las exteriores hasta $e$.
También sirve reemplazar $e$ por cualquier cota superior y $U-f$ por $U$.
Sea $T_0$ el menor de los límites enteros obtenidos para $T$.
Una falla de presupuesto requiere $\binom{J-q}2<T_0+\binom J2-e$.
Sea $b$ el primer entero positivo cuyo reemplazo por $q$ cumple esa desigualdad.
Si no existe, alcanza el presupuesto.
En cualquier otro caso necesario se cumple $R_b\ge k$, pues $q\ge b$.

## Cotas globales de los parámetros

El [primer enumerador](barrido_dos_dobles.cpp) usa las siguientes condiciones necesarias.
Ante insuficiencia del presupuesto se cumple $e\le E=\lfloor k/2\rfloor+\binom J2-1$.
Sean $d_A,d_B$ las cantidades de dobles sobre ambas rectas.
Pongamos $V=k-4+2d_A$ y $P=K-2d_A$.
Son los unitarios fuera y dentro de $A$.
El soporte afuera contiene $k-2+d_A>4$ clases, luego $V>0$.
Escribamos $a_0=\mathbf1_{d_A=0}$ y $b_0=\mathbf1_{d_B=0}$.

- Cada unitario exterior a $A$ ve al menos $K-d_A-2$ unitarios interiores por rectas exteriores.
  Solamente los $2-d_A$ dobles fuera de $A$ pueden bloquear sus uniones.
  Cada exterior distinta de $A$ recibe hasta $J+1$ unitarios externos a $A$.
  Así $e\ge a_0+K-d_A-2$ y $e\ge a_0+\lceil V(K-d_A-2)/(J+1)\rceil$.
- Cada unitario interior pierde hasta $(2-d_A)(J-1)$ conexiones con los unitarios exteriores a $A$.
  Una recta bloqueada contiene ese unitario y un doble, dejando hasta $J-1$ unitarios más.
  Las exteriores contadas por dos unitarios interiores distintos son disjuntas como familias de rectas.
  Por tanto $e\ge a_0+P\lceil(V-(2-d_A)(J-1))^+/(J+1)\rceil$.
- Entre los $V$ unitarios, cada uno pierde hasta $2(J-1)$ conexiones por los dos lápices.
  Cada exterior recibe hasta $(J+2)(J+1)$ parejas ordenadas. Luego
  $$e(J+2)(J+1)\ge V(V-2J+1).\tag{3}$$
- Sean $h$ y $s$ los indicadores de intersección doble y unitaria entre $A,B$.
  Quedan $u=K-2d_A-s$, $v=J+2-2d_B-s$ unitarios exclusivos sobre los dos lados.
  Sus $uv$ parejas dan rectas distintas, diferentes de $A,B$.
  Cada doble exterior a ambas bloquea hasta $\min(u,v)$ conexiones.
  Así $e\ge a_0+b_0+uv-(2-d_A-d_B+h)\min(u,v)$.
  Exigimos $s+h\le1$ y $P+J+2-2d_B-s\le U$.
  El código recorre todos los subconjuntos posibles de los dos dobles.

La primera desigualdad da $K\le E+4$.
Ponemos $k_0=J^2+12J+31$ y
$$G(k)=2(k-4)(k-3-2J)-(k+J(J-1))(J+1)(J+2).$$
Entonces $G(k_0)=27J^3+282J^2+1097J+1450>0$.
Además $G'(k_0)=3J^2+41J+108>0$ y $G''=4$.
Si $k\ge k_0$, entonces $V\ge k-4$ y (3) contradice $e\le E$.
Por eso basta $J<k<k_0$.
Podemos reemplazar $V$ por $v_0=(k-4)^+$ en (3).
Si $v_0(v_0-2J+1)>0$, el miembro derecho ya crece desde $v_0$.

## Dos lápices de unitarios

Quedan $n=U-f$ unitarios fuera de la recta compartida.
Sea $H$ la mayor cardinalidad exterior y $M$ el máximo tamaño permitido de parte.
La recta compartida pesa $f+4$.
Tanto $H$ como $f+4$ son hasta $K$, y su mínimo no supera $J+2$.
Las dos familias tienen partes de tamaño hasta $K-2$.
Si $K>J+2$ y una de aquellas dos rectas pesa $K$, ambas tienen techo $J$.
En cualquier caso, al menos uno de los lápices tiene todas sus partes de tamaño hasta $J$.
Definimos $M=J$ en aquel caso y $M=K-2$ en los demás.

Cada lápiz tiene al menos $s_0=\max(2,H-\mathbf1_{f>0})$ partes.
Una exterior de tamaño $H$ toma hasta un punto de cada parte y de la común.
Con un techo $a$ hacen falta $s=\max(s_0,\lceil n/a\rceil)$ partes.
Si $a<3$ o $n<s+4$, contradice el lema 1.
Repartir $n-s$ unidades extras concentrándolas en partes de tamaño hasta $a$ maximiza sus parejas.
Este máximo aumenta al permitir menos partes.
Si $n-s=l(a-1)+t$, con $0\le t<a-1$, resulta $F(a)=l\binom a2+\binom{1+t}2$.
La maximalidad sigue moviendo una unidad de una parte menor a otra mayor no saturada.

Sea $H'=J+2$ si $H=K>J+2$, y $H'=H$ en otro caso.
Las parejas entre unitarios deben repartirse entre exteriores y lápices, incluyendo la recta compartida.
Así
$$\binom U2-\binom f2-F(M)-F(J)\le\binom H2+(e-1)\binom{H'}2.$$
Fijemos una exterior máxima $L$.
Cada unitario fuera de ella ve al menos $H-2$ de sus puntos mediante exteriores.
Cada exterior distinta de $L$ cubre hasta $H'-1$ de estas incidencias.
Por tanto $(e-1)(H'-1)\ge(H-2)(U-H)$.
Escribamos $I$ para las incidencias en exteriores.
El mismo conteo da
$$I\ge I_0=H+e-1+(H-2)(U-H).\tag{4}$$
Las exteriores disjuntas de $L$ sólo agregan holgura en (4).

## Enumeración entera

El [segundo enumerador](enteros_dos_dobles.cpp) recorre los siguientes histogramas enteros.
Sean $E_l$ las exteriores de tamaño $l$, para $2\le l\le H$.
Sean $G_j$ las partes de tamaño $j$, agregando ambos lápices, para $1\le j\le M$.
Exigimos
$$\begin{aligned}
 &E_H\ge1,\quad \sum_l E_l=e,\quad I=\sum_l lE_l\ge I_0,\\
 &\sum_j jG_j=2n,\qquad
 \sum_l\binom l2 E_l+\sum_j\binom j2G_j=\binom U2-\binom f2.
\end{aligned}$$
El número total de partes $s=\sum G_j$ alcanza $2(H-\mathbf1_{f>0})$.
Al menos cuatro partes alcanzan tamaño tres.
También $e+s\ge U$.
Para verlo, consideremos la matriz $P$ de unitarios por exteriores.
Para cada parte $g$ sea $v_g$ su vector indicador, en $\mathbb R^U$.
Incluimos por separado el indicador $v_f$ de los unitarios compartidos.
Por unicidad de la recta por pareja,
$$PP^t=\mathbf1\mathbf1^t-\sum_gv_gv_g^t-v_fv_f^t+D.$$
La matriz diagonal $D$ tiene entradas positivas.
Fuera de la común, la entrada vale uno más el grado exterior.
Sobre la común vale ese grado exterior, positivo porque $n\ge6$.
Los indicadores suman lo mismo en ambos lápices.
El espacio generado por los $v_g$ y $v_f$ tiene dimensión hasta $s$.
En su complemento ortogonal la forma mostrada es definida positiva.
Así $e\ge\operatorname{rango}P\ge U-s$.

Mejoramos (4) contando unidades cuyos grupos no tocan $L$.
Cada grupo disjunto del lápiz correspondiente devuelve una conexión adicional por cada miembro.
Cada miembro del grupo común disjunto devuelve dos, una por lápiz.
Si $L$ toca la común, las partes restantes tocadas son hasta $2(H-1)$.
En ambos casos resulta $I\ge I_0+s+2\mathbf1_{f>0}-2H$.
Para cada entero $t\ge1$, las partes tocadas de ambos lápices pesan hasta
$$2Ht+\sum_j(j-t)^+G_j.$$
Al menos $2n$ menos esa cota queda en grupos disjuntos. Luego
$$I\ge I_0+2n-2Ht-\sum_j(j-t)^+G_j.$$

Sea $a$ el tamaño real de la mayor parte no compartida.
Sus $a$ puntos miran a los $f$ compartidos por $fa$ exteriores distintas.
Cada uno de los $n-a$ restantes produce al menos $a-1$ conexiones exteriores hacia esa parte.
Sólo puede perder una en su grupo del otro lápiz.
Cada exterior que toca la parte aporta hasta $l-1$ conexiones.
Entonces $e\ge fa$ y $I\ge e+fa+(n-a)(a-1)$.

El histograma total de masas es $t_m=E_m+G_{m-2}+\mathbf1_{m=f+4}$.
Exigimos primera y segunda masas $K,J+2$.
Quitamos una recta de masa $K$ y calculamos $R_b$ exactamente.
Se descartan los histogramas con $R_b<k$.
Durante la construcción podemos anticipar estas condiciones.
Si quedan masa $S$ y partes hasta tamaño $j$, aportan hasta $S(j-1)/2$ parejas.
Para $b\ge1$ aportan hasta $S(j+1-b)^+/j$ a la demanda.
Ambas cotas siguen porque las respectivas contribuciones por unidad crecen con el tamaño.
Al llegar al tamaño dos quedan determinadas las cantidades de individuales y pares.

El programa reproduce D″ sobre las demandas restantes de cada histograma aceptado.
Comprueba que existen las filas regulares y cada reserva.
Verifica también el orden estricto de pagos, con empates permitidos en $k$.
La prueba de vida citada garantiza que los tableros aceptados proporcionan el certificado puro.
Las ramas excluidas por (1) tienen igualmente tal certificado.
La [dilatación de cajas](../raiz/UNA_CLASE_DOBLE.md) permite el factor común. □

## Reproducción

Ejecutar desde el directorio de este documento:

```sh
g++ -std=c++17 -O3 barrido_dos_dobles.cpp -o /tmp/barrido_dobles
g++ -std=c++17 -O3 enteros_dos_dobles.cpp -o /tmp/enteros_dobles
/tmp/barrido_dobles estados > barrido_dos_dobles_estados.log
/tmp/enteros_dobles 1 6 entero respaldo_dobles36.dat > dobles_directo36.log
/tmp/enteros_dobles 7 16 entero respaldo_dobles79.dat > dobles_directo79.log
```

Las filas de respaldo contienen $J,k,K,e$, seguidos por $t_2,\ldots,t_{J+2}$ después del retiro.
El cálculo usa aritmética entera. El archivo de estados contiene 5.722 tuplas.
Tras el descuento inicial subsisten 5.382 estados.
Recorrieron 5.679.369.487 histogramas intermedios y 25.826 tableros completos, todos exitosos.
Los [registros inferiores](dobles_directo36.log) y [superiores](dobles_directo79.log) registran cada comprobación.
La [búsqueda inicial en espacios auténticos](sonda_dos_dobles.py) ensayó 4.000 elecciones. [Registro](sonda_dos_dobles.log)
Encontró nueve puntos unitarios colineales y dos dobles genéricos.
Ese espacio hace fallar D″ firmado. Queda cubierto por el lema 1.

Se recorrieron 5.679.369.487 histogramas intermedios. Todos los 25.826 tableros finales admitieron cadenas.
[Histogramas secundarios inferiores](respaldo_dobles36.dat) · [Superiores](respaldo_dobles79.dat)
Una [implementación independiente](../geometry/REVISION_DOS_DOBLES.md) construyó cadenas para 25.793 perfiles.
Su poda geométrica adicional explica la diferencia de recuentos.
El [tercer control](../raiz/contrastar_dos_dobles.cpp) cruzó independientemente las particiones desde los 5.722 escenarios.
[Registro](../raiz/contrastar_dos_dobles.log)

La [enumeración independiente](../geometry/rev_dos_dobles_hist.cpp) usó otras podas y otro orden.
Su [control macro](../geometry/rev_dos_dobles_macro.py) reconstruyó los parámetros iniciales.
Contrastó 43.964.852 histogramas y verificó 25.793 tableros completos.
Su cota adicional elimina histogramas incompatibles entre ambos lápices.
Hay registros [inferiores](../geometry/rev_dos_dobles_bajos.log) y [superiores](../geometry/rev_dos_dobles_altos.log).
