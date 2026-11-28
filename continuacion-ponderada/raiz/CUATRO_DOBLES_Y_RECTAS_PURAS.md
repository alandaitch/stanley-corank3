# Cuatro clases dobles con rectas grandes o suficientes unidades

Sea $N$ un espacio lineal de rango tres con cuatro clases dobles.
Las demás $V$ clases son unitarias.
Sean $K,J+2$ las dos mayores masas en rectas distintas $A,B$.
Tomemos $k=V+8-K$. Sea $e$ la cantidad de rectas puras, sin dobles.

**Teorema.** El vector $h$ del dual es una O-sucesión pura si $J\ge22$ o $V\ge397$.
También podemos multiplicar todos los pesos por una misma constante entera positiva.

## Presupuesto y parejas

Los [regímenes generales](REGIMENES_PARA_CLASES_DOBLES.md) y la [cota lineal](COTA_POR_NUMERO_DE_DOBLES.md)
permiten suponer $1\le J<64$ y $J<k<40(J+2)^2$.
Con hasta cuatro puntos fuera de $A$ se aplica el [teorema de cuatro exteriores](../local/CUATRO_EXTERIORES.md).
En lo restante hay un unitario exterior.

El presupuesto firmado es $e+3-\Delta$, con $\Delta=\sum_L(|L\cap D|-1)^+$.
Aquí $D$ designa las cuatro clases dobles. Cada pareja de dobles pertenece a una sola recta.
Luego $\Delta\le6$. Un fallo impone $e\le T+\binom J2+2$.
La cota de rondas de [dos clases dobles](../local/DOS_CLASES_DOBLES.md) depende sólo de las demandas.
En pesos uno y dos, los niveles positivos sólo reciben aportes de rectas.
La misma prueba da $2T\le k$ y, con $D_j$ secundarias de masa al menos $j+2$,
$$
mT\le k+\sum_{j=1}^{m-2}(m-j-1)(1+h_j),\quad
h_j=\max\{h\ge0:h+(j+1)\binom h2\le D_j\}.
$$
Usamos $3\le m\le\min(12,J+2)$.
Hay hasta seis rectas con varios dobles. Una con un solo doble requiere al menos $j$ unitarios.
Sumando en los cuatro lápices y usando parejas en las puras obtenemos
$$D_j\le\min(e,\lfloor\tbinom V2/\tbinom{j+2}2\rfloor)+6+\lfloor4V/j\rfloor.$$
Otra cota es $(Kk+\binom k2+4(V+2))/\binom{j+2}2$.
Cada pareja de copias en un punto doble se repitió $d_p-1\le V+2$ veces.

Sean $a,b$ los números de dobles de $A,B$.
Sea $h$ el indicador de un doble compartido y $s$ el de un unitario compartido.
Valen $a+b-h\le4$ y $h+s\le1$.
Escribimos $G=K-2a$, $U=k-8+2a$, $x=G-s$, $y=J+2-2b-s$, $z=4-a-b+h$.
Las siguientes cinco cotas inferiores valen para $e$:
$$
\begin{gathered}
xy-z\min(x,y)+[a=0]+[b=0],\qquad
[a=0]+\lceil U(K-4-a)/(J+1)\rceil,\\
[a=0]+K-4-a,\qquad
[a=0]+G\lceil(U-(4-a)(J-1))^+/(J+1)\rceil,\\
\lceil U(U-1-4(J-1))/((J+1)(J+2))\rceil .
\end{gathered}
$$
En la segunda y quinta se puede truncar el numerador a cero.
Cada pareja cruzada entre lados exclusivos determina una recta diferente.
Un doble fuera de ambos lados bloquea un emparejamiento entre ellos. Esto prueba la primera cota.
Cada unitario exterior ve al menos $K-4-a$ puntos interiores por rectas puras distintas.
Cada una toca hasta $J+1$ unitarios exteriores. Esto da la segunda y tercera cotas.
Desde cada unitario interior, los $4-a$ dobles externos bloquean hasta $(4-a)(J-1)$ unitarios exteriores.
Las puras útiles de diferentes interiores son distintas. Eso prueba la cuarta.
Por último, un exterior pierde hasta $4(J-1)$ vecinos exteriores por los lápices.
Las puras restantes cubren hasta $(J+1)(J+2)$ pares ordenados cada una.

Estas cuentas también acotan $K\le e+8$.
Cuando $y>0$, la primera cota implica $K\le2a+s+z+\lfloor e/y\rfloor$.
El [barrido inicial](cuatro_dobles_parametros.cpp) conserva 202.266 cuádruplas con $J\le25,V\le643$.
La [enumeración independiente](../hall/rev_cuatro_dobles_parametros.cpp) reproduce los totales por $J$.
[Registro](cuatro_dobles_parametros.log) · [Segundo registro](../hall/rev_cuatro_dobles_parametros.log)

## Una pura máxima y cuatro lápices

Si $e=0$, conservamos el caso en este filtro.
Si $e>0$, sea $H$ la longitud de una pura máxima y $I$ la incidencia total de las puras.
Como dos puras comparten hasta un punto,
$ I(I-V)\le Ve(e-1) $ por Cauchy-Schwarz aplicado a sus grados.
También
$$
H+2(e-1)\le I\le H+(e-1)\min(H,J+2),\qquad
I\ge H+e-1+(H-4)^+(V-H).
$$
Cada unitario exterior a la pura máxima pierde hasta cuatro conexiones por los dobles.
Una pura distinta puede aportar hasta su longitud menos uno a las conexiones restantes.
La cota superior de parejas puras concentra $I$ incidencias en los tamaños máximos.
Se reserva la longitud $H$. El resto empieza en dos y se completa hasta $\min(H,J+2)$.
Mover una unidad del menor al mayor nunca reduce la suma de parejas.

Una secundaria por un doble contiene hasta $J$ unitarios.
Si contiene $g$ unitarios, cruzarla con la pura máxima impone
$e\ge1+(H-1)(g-1)-3\min(H-1,g-1)$ para $g\ge2$.
Se puede quitar un unitario de cada lado incluso si no se cruzan.
Los otros tres dobles bloquean hasta tres emparejamientos. Esto permite acotar $g$.

En cada lápiz no incidente en $A$, los $V$ unitarios forman al menos $H$ grupos.
Si el doble pertenece a $A$, retiramos sus $G$ unitarios.
Quedan al menos $H-[G>0]$ grupos. Las parejas sobre $A$ se agregan una sola vez.
La misma concentración convexa da la máxima cantidad de parejas de cada partición.
La suma de los máximos puros y de lápices debe alcanzar $\binom V2$.
Contar dos veces una pareja cubierta por varios lápices sólo afloja esta cota superior.

Dividimos además los unitarios en cuatro celdas según pertenezcan a $A,B$.
Para un punto con $p$ dobles sobre sus testigo incidentes, quedan hasta $4-p$ lápices.
Por cada testigo incidente retiramos sus demás unitarios y contamos uno si es pura.
Cada lápiz libre cubre hasta $J-1$ vecinos adicionales.
Las conexiones aún pendientes requieren puras con hasta $H-1$ vecinos.
Una testigo no incidente de soporte $v$ obliga además a grado puro al menos $v-4$.
Así obtenemos un mínimo $d$ por punto de cada celda.
La suma de esos mínimos no puede superar la cota superior de $I$.
La suma de sus $\binom d2$ no puede exceder $\binom e2$.

El [segundo barrido](cuatro_dobles_con_grados.cpp) prueba todas las alturas e intersecciones permitidas.
Su [registro](cuatro_dobles_con_grados.log) no contiene casos desde $J=22$.
El mayor $V$ conservado es 396. La dilatación común preserva cualquier ideal construido. $\square$

Para reproducir, compilar ambos programas en C++17 con optimización.
Ejecutar el primero sin argumentos para el conteo y con `datos` para emitir la tabla.
El segundo recibe la ruta de esa tabla.
El [control sobre 380 espacios racionales](../hall/rev_cuatro_dobles_geometrias.py) comparó 946 rondas.
[Registro](../hall/rev_cuatro_dobles_geometrias.log)

El [segundo recuento completo](../hall/rev_cuatro_dobles_grados.cpp) reproduce las 63 ternas del último barrido.
La [auditoría de celdas](../hall/rev_celdas_cuatro_dobles.py) verificó 13.589 grados en 424 espacios.
Treinta ejemplos racionales activaron el recorte adicional sobre los lápices.
[Segundo registro](../hall/rev_cuatro_dobles_grados.log) · [Registro de celdas](../hall/rev_celdas_cuatro_dobles.log)
