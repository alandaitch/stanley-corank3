# Una clase doble en cualquier geometría de rango tres

**Teorema.** Sea $S$ cualquier matroide simple de rango tres y sea $x$ cualquiera de sus puntos.
Reemplacemos $x$ por dos copias paralelas y tomemos el dual.
Su vector $h$ es una O-sucesión pura.
Más generalmente, se admiten pesos $2b$ en $x$ y $b$ en cualquier otro punto.
Las rectas tienen tamaños arbitrarios. Tampoco exigimos representabilidad.

Primero demostramos una mejora numérica del algoritmo de cadenas.
Denotamos con $n$ la masa total y con $K$ el mayor peso de una recta $L_0$.
Escribimos $k=n-K$. El segundo mayor peso de recta es $J+2$.
Para la primera parte admitimos cualquier número de puntos dobles, siendo unitarios todos los demás.
Si $d_v$ cuenta las rectas por $v$, definimos
$$b'=\#\{L:L\ne L_0\}-\sum_{w_v=2}(d_v-1),\qquad
R_i=\sum_{L\ne L_0}(w(L)-i-1)^+\quad(1\le i\le J).$$

**Lema.** Si $J<k$ y $b'\ge\lfloor k/2\rfloor+\binom J2$, existe un certificado puro.

**Prueba.** Usamos el tablero del [informe inicial, secciones 2 a 4](../../continuacion-2026-11-27/informe.md).
Tiene $K$ filas de longitud $k$ y una fila de cada longitud desde $1$ hasta $k-1$.
En cada ronda quitamos primero los niveles finales cuya necesidad sea cero.
Mientras siga alguna necesidad positiva, el último nivel activo tiene entonces necesidad positiva.
Llamemos $p$ al número de niveles activos, con necesidades $\nu_1,\ldots,\nu_p$.
Escribimos $f_i$ para las longitudes libres decrecientes, desde $f_0$.
Al existir $f_p$, las ofertas son $u_i=\min(k,f_p+p-i)$ para $0\le i\le p$.

Pagamos las ofertas en el mayor prefijo $1,\ldots,q$ que puede recibirlas.
Si $q>0$, consumimos las filas $f_0,\ldots,f_q$.
Para cada nivel posterior pagamos el resto y reservamos la menor fila suficiente.
El nivel uno utiliza dos filas para cualquier pago.
Los siguientes párrafos justifican estas operaciones por inducción.

**Diferencias de necesidades.** Inicialmente $R_{i-1}-R_i=\delta$, donde
$\delta=\#\{L\ne L_0:w(L)\ge i+1\}>0$ cuando $R_i>0$.
En rondas anteriores con el nivel $i$ todavía vigente, los dos niveles comparados fueron regulares.
Sus ofertas difirieron exactamente uno en las rondas con $u_i<k$, y cero en las demás.
Si hubo $c$ de las primeras, la diferencia actual es $\delta-c$.

La primera oferta en todo nivel fue $k$, porque $K\ge J+2$.
En cada ronda contada quedaron a lo sumo $p+f_p=i+u_i$ filas.
Esto usa $f_p<k$ y la unicidad de las longitudes menores.
Si faltaban $d$ rondas contadas, incluida ésa, necesitaron al menos $(i+1)d$ filas.
Por tanto $u_i\ge1+(i+1)(d-1)$.
Con necesidad actual positiva resulta
$$k+c+(i+1)\binom c2<R_i$$
cuando ya pasó la primera ronda.

Consideremos las $s$ rectas secundarias de peso al menos $i+2$.
Cada una comparte hasta dos elementos con $L_0$.
Dos secundarias comparten también hasta dos elementos.
Por la cota de unión mediante intersecciones por parejas,
$$R_i-k\le2\binom s2-(i-1)s\le2\binom\delta2.$$
Si $c\ge\delta$, esto contradice la desigualdad anterior, pues $i\ge2$.
En consecuencia $\nu_{i-1}>\nu_i$ siempre que $\nu_i>0$.
Los recortes sólo eliminan niveles ya pagados.
En particular, todas las necesidades activas son positivas después del recorte.

**Presupuesto.** El área inicial es $Kk+\binom k2$.
Contando parejas dentro de las rectas, cada pareja paralela se repite $d_v-1$ veces.
Por eso el área inicial es $b'+2R_1+R_2+\cdots+R_J$.
El desperdicio $D$ es la longitud retirada menos los pagos, contando doble el primero.
En cualquier momento se conserva la identidad
$$b'+2\nu_1+\nu_2+\cdots+\nu_p=\text{área libre}+D.$$

Justificamos la estimación de cargas incluso con el nuevo recorte.
Supongamos que faltara $f_p$ por primera vez. Quedan $m\le p$ filas.
Llamemos $z$ al número de reservas anteriores. Vale $z+p\le J$.
Cada reserva correspondió a la salida definitiva de un nivel.
La salida doble del primer nivel no pudo preceder a esta ronda activa.
Los niveles recortados nunca agregaron reservas.
Ninguna fila libre tiene longitud $k$.
De existir, sobrevivirían al menos $k-z>p$ filas, contando las menores.
Las longitudes ausentes por debajo de una fila libre sólo pudieron reservarse.
Así el área libre es $\binom{m+1}2+X$.
Aquí $X$ cuenta pares de una reserva y una fila libre estrictamente mayor.

Una ronda con prefijo regular desperdicia $(u_0-u_1)+\sum_{i=0}^q(f_i-u_i)$.
El primer término totaliza a lo sumo $\lfloor k/2\rfloor$.
En efecto, en su primer incremento quedan a lo sumo $p+f_p=u_1+1\le k$ filas.
Cada ronda que lo incrementa consume al menos dos.
Para $f_i>u_i$ había al menos $f_i-u_i$ longitudes reservadas estrictamente entre $f_p$ y $f_i$.
Asignamos un cargo a cada una, asociado con la fila retirada $f_i$.
Una salida con pago $v$ y fila $w$ también carga las reservas de longitudes en $[v,w)$.
Todas ellas habían desaparecido, porque $w$ era la menor fila suficiente.
Por cada reserva, sus cargos se asocian con filas distintas estrictamente mayores.

Numeremos las reservas desde uno. Para la reserva $j$, tomemos la primera ronda posterior
con a lo sumo $p'$ filas superiores, siendo $p'$ sus niveles activos tras recortar.
La ronda hipotética garantiza que existe. Antes sólo pudieron cargarla reservas posteriores.
Un cargo regular anterior habría exigido $f_{p'}$ estrictamente menor que aquella reserva.
Si al comienzo de la ronda elegida ya había $z'$ reservas,
recibió antes hasta $z'-j$ cargos.
Después recibe hasta $p'$ cargos, incluyendo en esta cuenta sus parejas pendientes de $X$.
Así cada reserva recibe en total hasta $z'-j+p'\le J-j$.
Por tanto
$$D+X\le\lfloor k/2\rfloor+\binom J2-\binom p2.$$

Las necesidades activas decrecen estrictamente hasta una positiva.
Así $2\nu_1+\nu_2+\cdots+\nu_p\ge\binom{p+1}2+p$.
La identidad de área y $m\le p$ implicarían
$$b'\le\lfloor k/2\rfloor+\binom J2-\binom p2-p
<\lfloor k/2\rfloor+\binom J2.$$
Contradicción. Siempre existe la oferta.

Los restos del sufijo decrecen y comienzan bajo su respectiva oferta.
Como $u_i-u_{i+1}\le1$, cada uno cabe en su fila original.
El primer nivel dispone además de $f_0$.
Reemplazar esas filas por las menores suficientes preserva la asignación mediante intercambio.
Las etiquetas entre niveles decrecen estrictamente, salvo igualdades en $k$.
En particular, la frontera entre prefijo y sufijo también cumple esa propiedad.
Se gastan filas en cada ronda positiva. Así se obtienen las cadenas con todas las sumas $R_i$.

Para precisar su uso, el [informe, sección 4](../../continuacion-2026-11-27/informe.md)
transforma tales cadenas en composiciones anidadas cuyas cajas tienen grado maximal $n-3$.
Ese paso depende sólo de las tres propiedades recién verificadas.
El número total de partes de tamaño $c\ge2$ es $R_{c-1}-R_c$.
Para $3\le u\le n-1$, el coeficiente normalizado en grado $n-u$ resulta
$-\#\{L:w(L)=u\}$ por diferencia de esas cantidades y la recta terminal.
Los términos correctivos de puntos tienen grados $n-w_v\ge n-2$.
El numerador geométrico da entonces los mismos coeficientes hasta grado $n-3$.
Ambos polinomios de Hilbert tienen grado máximo $n-3$, y coinciden.
Con $J=0$ se utilizan solamente partes unitarias. Esto demuestra el lema.

**Geometría con un punto doble.** Escribamos $x$ para ese punto y $W=n-2$.
Sea $e$ el número de rectas que evitan $x$. Vale $b'=e$.
Si $H$ es la longitud máxima de esas rectas, se cumple $e\ge W-H+1$.
En efecto, fijemos una recta exterior de tamaño $H$.
Cada punto exterior fuera de ella determina al menos $H-1$ otras rectas exteriores que la tocan.
Sólo el punto de intersección con su propio rayo por $x$ podría dejar de contribuir.
Cada recta contada aporta hasta $H-1$ puntos ajenos a la recta elegida.
Como $H\ge2$, obtenemos $e-1\ge W-H$. Así $e\ge k-1$.

También vale $e\ge J(J-1)$. Tomemos dos rectas de pesos $K,J+2$.
Si ambas contienen $x$, sus grupos exteriores tienen al menos $J$ puntos cada uno.
Las parejas cruzadas dan rectas exteriores distintas.
Si exactamente una contiene $x$, su grupo tiene al menos $J$ puntos.
La otra recta tiene al menos $J+2$. Omitamos su posible intersección.
Hay al menos $(J-1)(J+1)$ parejas cruzadas, cada una sobre una recta exterior distinta.
Si ninguna contiene $x$, tras quitar su intersección ambas tienen al menos $J+1$ puntos.
Cada rayo por $x$ empareja a lo sumo un punto de cada recta.
Sean $a\le d$ sus tamaños restantes. Quedan al menos $a(d-1)\ge(J+1)J$ parejas útiles.
El caso $J=0$ es inmediato. Todo esto establece la segunda cota.

Como $k\le e+1$, se tiene $e-\lfloor k/2\rfloor\ge\lfloor e/2\rfloor\ge\binom J2$.
Además $J\le k$ porque la segunda recta comparte peso a lo sumo dos con la primera.
Ante igualdad, comparte necesariamente $x$ y contiene todos los puntos fuera de la primera.
El espacio consta entonces de dos rayos por $x$.
Si sus tamaños exteriores son $a,d$, la escalera de contracción es un rectángulo de anchos $a,d$.
Dentro de ese rectángulo cada pareja exterior forma una recta ordinaria.
Marcando cada celda se cumple la [identidad de contracción](MARCAS.md).
Alternativamente, los soportes generadores requieren ambas ramas y una tercera clase:
el ideal $u<a$, $v<d$, $u+v+z\le n-3$ realiza esos conteos por sus primeras clases de rama.
Se aplica el lema en todos los demás casos.

Finalmente, dilatar todas las anchuras por $b$ reemplaza cada punto por $b$ copias paralelas.
En tres variables cada celda produce $[b]^3$ y se sustituyen los grados por sus múltiplos de $b$.
La fórmula por soportes generadores da exactamente ese mismo polinomio.
Esto prueba el teorema. $\square$

[Control en geometrías auténticas](una_clase_doble.py) · [Registro](una_clase_doble.log)

[Revisión independiente por subconjuntos etiquetados](../geometry/rev_una_doble.py) · [Registro](../geometry/rev_una_doble.log)
