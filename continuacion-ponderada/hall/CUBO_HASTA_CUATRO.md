# Hasta tres clases independientes con pesos libres y rectas de cuatro puntos

Sea $N$ una matroide sin lazos de rango tres.
Toda recta de su simplificación contiene hasta cuatro puntos.
Un conjunto independiente $B$ de hasta tres puntos admite pesos enteros positivos arbitrarios.
Cada punto restante recibe un mismo peso entero positivo $b$.

**Teorema.** El vector $h$ del dual ponderado es una O-sucesión pura.

## Reducción a tres caras

Escribamos $Q$ para los puntos restantes y $m=|Q|$.
Si $Q$ tiene rango inferior a tres, aplicamos MARCO_SIN_INTERIOR.md, incluyendo sus casos degenerados.
Supongamos entonces que $Q$ tiene rango tres.
Trabajamos inicialmente con sus pesos unitarios.
El pegado cúbico de CUBO.md pide un certificado de $Q$ compatible con ciertas caras.
En cada cara especial se usa la escalera de los grupos exteriores correspondientes.
Las dos rectas hacia otros especiales determinan los grupos extremos, cuando existen.
Los grupos extremos prescritos tienen hasta dos puntos, pues la recta total tiene hasta cuatro.
Los demás grupos tienen hasta tres puntos.

Sea $D=m-3$, $t$ la cantidad de triples de $Q$, y $q$ la de cuádruples.
La relajación del uniforme simple da un déficit de $q$ en grado $D-1$.
El déficit de grado $D$ es $t+3q$. Los demás grados coinciden con el simplex.
En efecto, los polinomios inversos de las líneas triples y cuádruples son $1$ y $3+y$.
Escribiremos $S_d$ para las ternas de exponentes no negativos que suman $d$.
Los niveles negativos se toman vacíos.

Una escalera con partes hasta tres sólo exige huecos de la cara en grado $D$.
Un grupo triple con prefijo $u$ exige la posición de coordenadas $(u,D-u)$.
En efecto, la ventana de cortes en ese grado contiene exactamente dos enteros consecutivos.
Su ausencia simultánea necesita un grupo de tres. Grados menores tienen ventanas de longitud superior.
En cada cara los huecos correspondientes quedan separados por al menos tres posiciones.
Sea $F$ la unión de los huecos exigidos.
Cada exigencia corresponde a un triple de $Q$.
Ese triple contiene a lo sumo un especial en su recta original.
Por consiguiente, incluso la suma de exigencias faciales no supera $t$.

En cada escalera, agrupamos los triples consecutivamente, inmediatamente después del primer extremo obligatorio.
Si ese extremo está vacío, la lista empieza con los triples.
En una coordenada de esa cara los huecos tienen entonces la forma

$$g,\ g+3,\ldots,g+3(s-1),\qquad 0\le g\le2,\quad g+3s\le m.$$

Podemos escoger independientemente qué coordenada describe cada cara, ubicando sus extremos según CUBO.md.
El patrón usará las caras $x=0,y=0,z=0$, parametrizadas por $z,z,x$, respectivamente.
Una cara ausente tiene $s=0$. Los demás grupos se intercalan después del bloque triple.
La condición extrema final se mantiene, reservando ese grupo para el último lugar.
Cuando sólo hay un grupo extremo prescrito, puede ir al final de la lista.

## Construcción para $m\ge25$

La cuenta de pares de $Q$ da $6q+3t\le\binom m2$.
Tomemos $q$ centros distintos de $S_{D-1}$ con $x,y,z\ge1$ e $x,z$ impares.
Borrémoslos, junto con sus tres sucesores inmediatos en $S_D$.
Esos triples de sucesores son disjuntos.
En efecto, centros con igual $z$ tienen abscisas distintas separadas por al menos dos.
Los centros en otras filas difieren en $z$ por al menos dos.
Ningún sucesor está en las caras. Borremos también $F$.
Completemos el déficit superior con $t-|F|$ posiciones interiores de $S_D$ con $z$ impar.
En esa paridad sólo los dos sucesores horizontales por centro fueron borrados anteriormente.

Las capacidades disponibles para centros y posiciones superiores antes de borrados son

$$C_1=\binom{\lfloor(m-3)/2\rfloor}{2},\qquad C_0=\lfloor(m-4)^2/4\rfloor.$$

Se obtienen enumerando las abscisas y filas admitidas bajo $x+y+z=D-1$ o $D$.
Para $m\ge25$ valen $C_1\ge m(m-1)/12$ y $C_0\ge m(m-1)/6$.
Con $m=2r$, las diferencias, multiplicadas por seis y tres, son respectivamente
$r^2-14r+18$ y $r^2-11r+12$. Ambas son positivas para $r\ge13$.
Con $m=2r+1$, ambas diferencias así multiplicadas dan $r^2-10r+6>0$ para $r\ge12$.
Por las cotas de pares, alcanzan para $q$ y $2q+t$.

Todo sitio interior superviviente de $S_{D-1}$ con $z$ impar conserva su sucesor vertical.
En efecto, sólo perdería éste como consecuencia de haber sido elegido centro.
Si $z$ es par, al menos uno de sus dos sucesores horizontales sobrevive.
Perder ambos exigiría centros consecutivos en una fila de $z$ impar.
Un sitio en el interior de una cara tiene dos sucesores consecutivos en esa cara.
Ambos no pueden pertenecer a $F$.
Para un sitio axial, consideremos su sucesor sobre el mismo eje.
Si es obligatorio, alguna cara incidente lo exige y conserva su vecino inmediato.
Ese vecino no es axial, pues $D\ge2$.
Por tanto todos los sitios supervivientes de $S_{D-1}$ alcanzan $S_D$.
Todo sitio de $S_{D-2}$ conserva un sucesor, por la paridad de los centros borrados.
Así la construcción es un ideal puro con el polinomio y las paredes pedidos.

## Certificado finito para $3\le m\le24$

Usamos las dos cotas de incidencia siguientes:

$$q\le\left\lfloor m\lfloor(m-1)/3\rfloor/4\right\rfloor,\qquad t\le T=\lfloor m(m-1)/6\rfloor-2q.$$

Para la primera, cada punto aparece en hasta $\lfloor(m-1)/3\rfloor$ cuádruples.
La segunda resulta de la cuenta de pares.
Para cada $m,q$ admisible, el certificado lista máscaras $R\subseteq S_D$.
Cada máscara tiene exactamente $T+3q$ posiciones.
Exactamente $q$ sitios de $S_{D-1}$ tienen sus tres sucesores en $R$.
Llamemos $C$ a esos sitios. Ningún sitio de $S_{D-2}$ tiene todos sus sucesores en $C$.

Para cada patrón facial anterior, con hasta $T$ exigencias totales, alguna máscara contiene $F$.
La enumeración permite independientemente todos los valores de $s$ y los desplazamientos $g=0,1,2$.
Esto abarca todas las orientaciones de los extremos prescriptos.
Para recuperar cualquier $t$ real, conservemos dentro de $R$ los huecos de $F$.
Conservemos también las tres sombras de cada centro.
Quedan hasta $|F|+3q\le t+3q$ bajas obligatorias.
Conservemos otras bajas de $R$ hasta completar exactamente $t+3q$.
Devolver los demás sitios conserva exactamente los mismos $q$ centros sin sucesor.
Borrar esos centros completa el ideal puro exigido.
El mismo razonamiento cubre $D=0,1$, tomando vacíos los niveles negativos.
Los parámetros provenientes de $Q$ aseguran un último nivel no vacío.

`paredes_cuatro.py` generó las máscaras de `paredes_tres_pequeno.cert`.
`../local/rev_cubo_mascaras.py` las verificó aritméticamente, sin importar ese generador ni usar SAT.
Cubrió 2.002.510 perfiles con 7.266 máscaras en total.
`../local/rev_cubo_lineas4.py` construyó además ideales desde incidencias concretas.

Finalmente dilatamos el certificado de $Q$ y sus escaleras por el factor común $b$.
El polinomio se transforma en $[b]_y^3H_Q(y^b)$, como en CUBO.md.
Las inclusiones de caras se preservan. CUBO.md agrega los pesos especiales arbitrarios y prueba la pureza.
