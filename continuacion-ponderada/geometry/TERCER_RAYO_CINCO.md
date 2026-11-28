# Un centro arbitrario y tercer rayo de tamaño hasta cinco

**Teorema.** Sea $p$ un centro de peso libre, con $W$ exteriores de igual peso positivo.
Si el tercer rayo tiene hasta cinco exteriores, el dual admite un ideal puro.
El resultado cubre cualquier $W$ y cualquier longitud de recta exterior.
Además, se resuelve todo fallo lateral de tamaño cinco cuando $W\ge147$, aun con rayos mayores.

Primero presentamos una demostración geométrica para $W\ge352$.
Después afinamos el mosaico y completamos el recinto finito.

Con a lo sumo dos rayos ya existen las construcciones anteriores.
Usaremos las [reducciones laterales](TERCER_RAYO_FIJO.md) con $t=5$.
Los fallos de tamaños inferiores ya se cubrieron en el [caso cuatro](TERCER_RAYO_CUATRO.md).
Trabajamos con el fondo unitario y dilatamos la pared obtenida.
Podemos suponer $H\ge8$, por el [teorema de las exteriores cortas](../hall/SIETE_EXTERIORES.md).

Tomemos las dos mayores cardinalidades $r\ge B\ge5$ y $n\ge3$ rayos de tamaño al menos cinco.
Conservamos $Q=\max(r,H)$, $U=W-H$ y $V=W-r$.
Si $Q=H$, apartamos una exterior máxima. En otro caso conservamos todas.
Para las restantes, sea $T=\sum(\ell-4)^+$.
Las dos cotas de fallo lateral dan
$$
\begin{cases}
 T\le4n-r-5,\quad U\ge r+B+4n-10,&Q=H,\\
 T\le4n-9,\quad V\ge B+5(n-2),&Q=r>H .
\end{cases}
$$
En particular, la primera rama satisface $T\le U-2r$.
La segunda satisface $T\le V$.

## Reservar las longitudes superiores

Sea $T'=\sum_{\ell\ge7}(\ell-4)$ sobre las mismas exteriores.
Para cada una, debemos colocar un triángulo $D_{h+2}$ con $h=\ell-4\ge3$.
Tres entradas se reúnen en una entrada igual a su suma.
Los triángulos de las tres caben en los vértices del nuevo triángulo.
En efecto, cada suma de dos grados es estrictamente menor que el grado total.
Tras repetir quedan dos entradas, o menos. Los últimos caben en $D_{T'+5}$.
Si quedan dos, los ubicamos en vértices opuestos; sus grados suman $T'+4$.

Cuando $Q=H$, la principal se sitúa en el origen.
Después cabe un triángulo adicional de grado $U-r$.
Este grado alcanza $T'+5$ porque $T\le U-2r$ y $r\ge5$.
Cuando $Q=r$, la escalera completa contiene $D_{V-1}$.
Por las cotas iniciales, $V-1-T\ge B+n-2\ge6$.
Así quedan colocadas todas las exteriores de tamaño al menos siete.

## Cuadrados para las exteriores restantes

Sea $F$ el resto de la escalera tras extraer estos triángulos, y $S=|F|$.
Para una triple basta un dominó horizontal, marcando su sitio derecho.
Para $4\le\ell\le6$, sea $w=\ell-2$.
Tomemos un cuadrado de lado $w$. Marquemos todos sus sitios con $x+y\ge w$.
La distancia de cualquier sitio es $(w-x-y)^+$.
En efecto, un camino sale del cuadrado luego de al menos $w-x-y$ pasos.
También puede alcanzar la diagonal marcada sin salir.
Esto último usa $w\ge2$, incluso si el sitio inicial pertenece al techo.
Los histogramas positivos coinciden exactamente con los de la exterior correspondiente.

En un cuadrado de lado cuatro caben ocho dominós, cuatro cuádruples, una quíntuple o una séxtuple.
Sea $A$ la cantidad de cuadrados de ese lado contenidos en $F$, contando todos sus orígenes.
Alguna de las dieciséis fases de la cuadrícula contiene $\lceil A/16\rceil$ de ellos.
Todos los cuadrados elegidos son disjuntos.

Dentro de la escalera inicial, un origen sirve si también sirve su trasladado $(3,3)$.
Ambos desplazamientos coordenados descartan hasta $6W$ sitios.
Un triángulo extraído de grado $\ell-2$ elimina hasta $\binom\ell2+6\ell+3$ orígenes.
En efecto, dilatar tres sitios hacia la izquierda agrega $3(\ell-1)$ sitios.
Luego dilatar tres hacia abajo agrega $3(\ell+2)$.
Para $\ell\ge7$, vale $6\ell+3\le15(\ell-4)$.
Llamando $I=1$ si $Q=H$, y cero si $Q=r>H$, obtenemos
$$A\ge S-6W-15T'-(6H+3)I.$$

Denotemos por $e_i$ los residuos de longitud $i$.
Necesitamos $\lceil e_3/8\rceil+\lceil e_4/4\rceil+e_5+e_6$ cuadrados disjuntos.
Los redondeos muestran que basta
$$ A\ge2e_3+4e_4+16e_5+16e_6+11. $$
En efecto, multiplicar por dieciséis cuesta hasta catorce y doce sitios adicionales respectivamente.
Un entero supera el umbral del techo cuando excede en uno el múltiplo anterior.

Ahora $S=e_2+3e_3+6e_4+10e_5+15e_6$ y $T-T'=e_5+2e_6$.
Luego el lado derecho anterior vale hasta $2S/3+15(T-T')+11$.
Así es suficiente
$$ S\ge18W+45T+(18H+9)I+33.\tag{1}$$
Marcamos todo el resto libre. El comportamiento de cada pieza es independiente de sus vecinas.
Las distancias positivas pagan todas las exteriores, y la cantidad total de sitios fija los ceros.
Por el [teorema de la pared marcada](../raiz/MARCAS.md), obtenemos el ideal deseado.

## Comprobación de (1)

Para $7\le\ell\le H$, se cumple $\ell(\ell-1)/(\ell-4)=\ell+3+12/(\ell-4)\le H+7$.
Por eso las largas secundarias consumen hasta $(H+7)T/2$ parejas.

Si $Q=H$, la cuenta de parejas del [teorema asintótico](TERCER_RAYO_FIJO.md) da
$$ S\ge(H-1)U+U(U-r)/2-(H+7)T/2.$$
Como $T\le U-2r$, resulta
$$ 2S\ge U(W-9)+(2H+14-U)r.$$
Ya está cubierto $H\ge3U$ por la [exterior dominante](../local/DIAGONALES.md).
En otro caso $U>W/4\ge88$.
El lado derecho de (1) vale hasta $36H+63U+42$.
Si $2H+14\ge U$, tenemos $2S\ge343U\ge342U+84\ge72H+126U+84$.
Cuando $2H+14<U$, usamos $r\le H$ y $2S\ge U(U-9)$.
Ahora $H\le(U-15)/2$ y $U>2W/3\ge234$.
Por consiguiente $S\ge81U-228\ge36H+63U+42$.

Si $Q=r>H$, el tablero tiene al menos $VW/2$ sitios antes de las extracciones.
Usando $T\le V$ y $H<r$, queda $S\ge V(V-7)/2$.
Ya está cubierto $7r\ge3W$ por el [rayo dominante](RAYO_DE_TRES_SEPTIMOS.md).
En otro caso $V>4W/7\ge201$.
La cota anterior supera $(153/2)V+33\ge18W+45T+33$.
Queda probado (1) en todos los casos. $\square$

El [programa de control](tercer_rayo_cinco.py) generó veinte espacios apuntados.
Ambas posiciones principales aparecieron diez veces.
Verificó 1.572.261 sitios y 34.559 distancias positivas. [Registro](tercer_rayo_cinco.log)
La [segunda implementación](../hall/rev_tercer_rayo_cinco.py) verificó 829 triángulos y 2.883.024 umbrales enteros.
También controló 2.400 fases y 70.626 distancias positivas. [Registro](../hall/rev_tercer_rayo_cinco.log)

## Dos escalas de cuadrados

Conservemos los triángulos ya colocados. Sea $P'$ el área inicial, menos la principal cuando fue apartada.
Llamaremos secundarias largas a las restantes exteriores con $\ell\ge7$.
Entonces $S=P'-\sum_{\ell\ge7}\binom\ell2$, sumando sólo esas secundarias.
Elijamos una composición con los dos rayos mayores en sus extremos.
Resulta $d=2W-r-B$ para la suma de anchura y altura de la escalera.
Esta elección mantiene dentro el triángulo $D_{W-r-1}$.

Los cuadrados $2\times2$ contenidos en $F$ tienen al menos
$$ A_2=S-d-\sum_{\ell\ge7}(2\ell-1)$$
orígenes. En efecto, trasladar el origen por $(1,1)$ comprueba la inclusión en la escalera.
Los desplazamientos por ambos ejes cuestan hasta $d$ sitios.
Cada triángulo secundario pierde adicionalmente hasta $2\ell-1$ por la dilatación hacia el sudoeste.
El triángulo principal, cuando existe, está en el origen.
Un cuadrado del primer cuadrante sólo lo alcanza si su propio origen pertenece al triángulo.
Por tanto, ese triángulo no pierde ningún sitio adicional.

Elijamos la mejor fase módulo dos. Conserva $a\ge\lceil A_2/4\rceil$ cuadrados disjuntos.
Considerémoslos como sitios de una rejilla de paso doble.
La escalera inicial induce otra escalera, cuya anchura más altura es hasta $(d+2)/2$.
Cada triángulo secundario quita una escalera trasladada de esa rejilla.
En efecto, los bloques que tocan el triángulo disminuyen por filas desde su primer bloque.
Esto también se ve evaluando el mínimo de $x+y$ en cada intersección.
Cada dimensión usa hasta $\lceil\ell/2\rceil$ bloques.
Dilatar un sitio hacia el sudoeste de cada eje cuesta hasta anchura, más altura, más uno.
Así los sitios adicionales perdidos son hasta $2\lceil\ell/2\rceil+1\le\ell+2$.
La principal nuevamente carece de pérdida adicional en el cuadrante.
Sea
$$ D=(d+2)/2+\sum_{\ell\ge7}(\ell+2).$$
Promediando las cuatro fases restantes aparecen al menos $\lceil(a-D)/4\rceil$ macrocuadrados completos.

Reservemos $z=e_5+e_6$ macrocuadrados para las quíntuples y séxtuples.
Usan cuatro bloques cada uno.
Entre los cuadrados menores restantes, bastan $e_4+\lceil e_3/2\rceil$ bloques.
Las condiciones suficientes son
$$ a\ge4z+e_4+\lceil e_3/2\rceil,\qquad \lceil(a-D)/4\rceil\ge z.\tag{2}$$
En los cálculos enteros puede redondearse $D$ hacia abajo, pues las pérdidas son enteras.

**Cota agregada.** Basta
$$ P'\ge3d+28e_5+18e_6+\sum_{\ell\ge7}\left(\binom\ell2+6\ell+7\right).\tag{3}$$
Para la primera condición de (2), alcanza $A_2\ge16z+4e_4+2e_3-1$.
Usamos $4e_4+2e_3\le(2/3)(S-10e_5-15e_6)$.
Se obtiene como requisito, luego de multiplicar por tres,
$$S\ge3d+\sum_{\ell\ge7}(6\ell-3)+28e_5+18e_6-3.$$
Para la segunda, alcanza $A_2\ge16z+4D-12$.
Se obtiene $S\ge3d+\sum_{\ell\ge7}(6\ell+7)+16z-8$.
Ambos requisitos resultan de (3), sustituyendo la definición de $S$.

Por consiguiente alcanza $S\ge6W+28T$.
En efecto, $6\ell+7\le28(\ell-4)$ para $\ell\ge7$.
Para $W\ge147$, las siguientes estimaciones verifican esa condición.
Si $Q=H$ y $U\le2H+14$, tenemos $H<3U$ fuera de dominancia.
Entonces $6W+28T<52U\le U(W-9)/2$.
Si $U>2H+14$, resulta $W<3U/2$ y $U>98$.
Basta $U(U-9)/2\ge37U>6W+28T$.
Cuando $Q=r$, fuera de dominancia $W<7V/4$ implica $V\ge85$.
Por tanto $V(V-7)/2\ge38{,}5V\ge6W+28T$.
Esto resuelve toda falla lateral de tamaño cinco con $W\ge147$.

## Reducción finita para el tercer rayo cinco

Ahora quedan $1\le W\le146$ y tercer rayo exactamente cinco.
Los rayos de tamaño al menos cinco son $r,B,5,\ldots,5$, en total $n$.
El primer rayo de la prueba lateral es $B$ y dejamos $r$ para el final.
Las posiciones iniciales posibles de los intermedios de cinco son $B+5j+1$, con $0\le j\le n-3$.
Sólo importan las posiciones hasta $W-Q$.
El mayor $j$ admisible es
$$ j_*=\min\{n-3,\lfloor(W-Q-B-1)/5\rfloor\}.$$
Si $j_*<0$, ninguno falla. En los demás casos, la demanda debe ser estrictamente inferior.
Por la fórmula del [criterio lateral](TERCER_RAYO_FIJO.md), esto implica
$$ T\le T_*=B+5j_*-(r+B+n-10)+(r-4)\mathbf1_{Q=r>H}.$$
En la rama $Q=r>H$ también necesitamos $T_*\ge H-4$.

Enumeremos $5\le B\le r$, $7r<3W$ y $n\ge3$.
Sea $u=W-r-B-5(n-2)\ge0$. Los restantes rayos tienen tamaños hasta cuatro.
Como $H$ puntos de una exterior usan rayos distintos, necesitamos $H-n$ rayos adicionales.
Recorremos $8\le H\le n+u$, con $4H<3W$ por dominancia exterior.
Los rayos pequeños ocupan al menos $v=\max\{H-n,\lceil u/4\rceil\}$ grupos.
Si $v>u$, quedan descartados.
Su máximo aporte de parejas internas concentra $u-v$ unidades, después de dar una por grupo.
Esto da $6\lfloor(u-v)/3\rfloor+\binom{1+((u-v)\bmod3)}2$.
Restamos ese máximo, las parejas de $r,B$ y $10(n-2)$ a $\binom W2$.
Si $Q=H$, restamos también $\binom H2$. Sea $P_*$ la cota inferior resultante para $P'$.

La mayor secundaria posible pesa hasta $L=\min\{H,T_*+4\}$.
Si $Q=H$ y $H\ge W-H+2(L-2)$, ya sirve la exterior dominante.
Para probar (3), cada secundaria consume su costo indicado dividido por $\ell-4$.
Los costos relativos para cinco y seis son 28 y 9, respectivamente.
Para $\ell\ge7$ el cociente es $\ell/2+15/2+37/(\ell-4)$.
Es convexo y en siete vale menos de 28.
Así su máximo general aparece en cinco o en $L$.
Si $L<5$, el costo total es cero.
En otro caso multiplicamos el mayor cociente por $T_*$ y redondeamos hacia abajo.
Si $P_*$ alcanza $3d$ más ese costo, aplicamos (3).

Probamos también el [presupuesto de la banda](BANDA_DE_RAYOS.md).
Las exteriores de hasta cuatro consumen hasta seis pares cada una.
Para $\ell\ge5$ los pares por encima de seis son $(\ell-4)(\ell+3)/2$.
Su suma es hasta $T_*(L+3)/2$ cuando $L\ge5$, y cero en otro caso.
Restando esta cantidad entera de $P_*$ y dividiendo por seis acotamos inferiormente $e$.
Agregamos la principal si fue apartada y redondeamos hacia arriba.
Si esto ya da $e+\binom B2+10(n-2)-V(B-1)\ge\lfloor V/2\rfloor+\binom{H-2}2+H-3$, alcanza la banda.

El [primer verificador](cinco_candidatos.cpp) aplica estos filtros usando únicamente enteros.
Conserva 231 [macrotuplas](cinco_candidatos.dat), con $W\le48$. [Registro](cinco_candidatos.log)

**Enumeración de los histogramas.** Para cada macrotupla recorremos todas las particiones restantes de $u$.
Conocemos entonces el área exacta por parejas de rayos distintos.
Enumeramos las secundarias de longitudes $\ell\ge5$, en orden decreciente, con $T\le T_*$.
En la rama $Q=r>H$ preasignamos una exterior de longitud $H$.
Descartamos áreas negativas y dominancia exterior comprobada con el nuevo máximo.

Sea $P_0$ el área restante para ordinarias, triples y cuádruples.
Entonces $e_2+3e_3+6e_4=P_0$.
De aquí $e_4+\lceil e_3/2\rceil\le\lceil P_0/6\rceil$.
También $e_2+e_3+e_4\ge\lceil P_0/6\rceil$.
Usamos ambas cotas para aplicar (2) o el presupuesto de la banda.
Si no alcanzan, recorremos $e_4$ y $e_3$ dejando $e_2=P_0-3e_3-6e_4\ge0$.
Volvemos a probar (2) y el presupuesto con los conteos exactos.

Para los histogramas restantes construimos el [tablero de rayos](../raiz/TABLERO_DE_RAYOS.md).
Tiene $r$ copias de $V$ y una copia de cada entero positivo inferior.
Se borran las longitudes $\sum_{g\ne r}(g-j)^+$, para $1\le j<B$, omitiendo sólo el rayo elegido.
Las necesidades de nivel $i$ son $\sum_L(|L|-i-1)^+$ sobre todas las exteriores reales.
El verificador ejecuta D″. Revisa todas las reservas, las ofertas y el orden de cada cadena.
Si entrega cadenas completas, el teorema del tablero produce la pared para todos los pesos pedidos.

El [segundo verificador](cinco_histogramas.cpp) encontró 568 particiones de rayos y 310.466 histogramas largos.
Examinó 13.578.138 perfiles de triples y cuádruples. Ejecutó 269.427 tableros sin fallas. [Registro](cinco_histogramas.log)
Los filtros sólo descartan familias que ya tienen prueba.
Las multiplicidades enumeradas contienen todas las incidencias genuinas dentro del recinto.
Esto completa el caso del tercer rayo de tamaño hasta cinco. $\square$

Para reproducir el tramo finito, desde esta carpeta:

```sh
g++ -O3 -std=c++17 cinco_candidatos.cpp -o /tmp/stanley_cinco_candidatos
/tmp/stanley_cinco_candidatos datos >/tmp/stanley_cinco.dat
g++ -O3 -std=c++17 cinco_histogramas.cpp -o /tmp/stanley_cinco_hist
/tmp/stanley_cinco_hist /tmp/stanley_cinco.dat
```

La [auditoría independiente de histogramas](../local/rev_tercer_rayo_cinco.cpp) recorrió las mismas 231 macrotuplas.
Usó capacidad de parejas exteriores y otra implementación del tablero, sin los recortes del mosaico.
Sus 50.817 tableros restantes terminaron en hasta nueve rondas. [Registro](../local/rev_tercer_rayo_cinco_todos.log)
La [revisión independiente de parámetros](../hall/rev_macro_rayo_cinco.cpp) usó programación dinámica para los rayos menores.
Examinó 32.251.357 macrotuplas y recuperó exactamente las 231 candidatas. [Registro](../hall/rev_macro_rayo_cinco.log)
