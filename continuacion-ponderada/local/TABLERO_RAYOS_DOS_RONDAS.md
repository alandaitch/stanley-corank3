# Dos rondas en el tablero de rayos y reducción finita

Fijemos el punto distinguido. Los demás puntos tienen todos peso uno.
Sus rayos tienen tamaños $r=r_1\ge r_2\ge\cdots$.
Usamos $W=\sum r_i$ y $k=W-r$.
Llamamos exteriores a las rectas que evitan el punto distinguido.
En esta nota larga significa de tamaño al menos tres.

El tablero D″ tiene $r$ filas de tamaño $k$ y filas únicas inferiores.
Se omiten las longitudes $z_u=\sum_{j>1}(r_j-u)^+$, para $1\le u<r_2$.
Las necesidades son $E_i=\sum_L(|L|-i-1)^+$, con $i\ge1$.
Sea $K$ el tamaño exterior máximo, $J=K-2$, y $U=W-K$.
Escribimos $\delta$ para la cantidad de rectas exteriores largas.

Trabajamos en el núcleo donde cada punto exterior pertenece a alguna recta exterior larga.
El [lema de reinserción](../raiz/TABLERO_DE_RAYOS.md) permite restaurar los demás.
Los ensayos de esa reinserción también se documentan al final.

**Teorema.** Si $\delta\ge2$, cualquier fallo del tablero reducido satisface
$$
 W\le 2\binom{\delta}{2}+\binom{\delta-1}{2}.
$$
Fuera de esa cota, todas las necesidades se pagan en una o dos rondas.
El caso $\delta=1$ termina en una ronda.

## Primera ronda

Ordenemos las filas $f_0\ge\cdots\ge f_{N-1}$ y pongamos $h=J$.
La oferta del nivel $i$ es $u_i=\min(k,f_h+h-i)$, para $1\le i\le h$.
Como $N=W-r_2$, hay $h+1$ filas: $U\ge r_2-1$.
Si $f_h=k$, todas las ofertas iniciales valen $k$.
En otro caso, contando filas y huecos estrictamente encima de $f_h$,
$$ f_h+h=k+r-1-\#\{u:z_u>f_h\}\ \ge\ k. $$
Por tanto $u_i\ge k-i$.
Más exactamente, sea $s$ el número de rayos.
El mayor hueco, si existe, vale $k-(s-1)\le k-J-1$.
Ningún hueco alcanza entonces las primeras $J+1$ filas.
La oferta exacta resulta $u_i=k-(i+1-r)^+$.

Se pagan regularmente los primeros niveles mientras $E_i\ge u_i$.
Luego cada necesidad de salida es menor que su correspondiente oferta.
En efecto, las necesidades decrecen estrictamente y las ofertas bajan a lo sumo uno.
Cada salida puede tomar su propia fila $f_i$.
El nivel uno puede tomar además $f_0$, cuando sale.
La elección voraz de la menor fila suficiente conserva cualquier asignación factible por intercambio.
Así termina la primera ronda, consumiendo exactamente $h+1=K-1$ filas.
Quedan
$$ M=U-r_2+1 $$
filas. Escribamos $\nu_i$ para sus necesidades, incluyendo ceros finales.

Un nivel positivo posterior exige al menos dos exteriores largas aún aportando al nivel.
Con sólo una, $E_i=K-i-1\le k-i$, porque $K\le k+1$.
Las necesidades posteriores positivas decrecen estrictamente.
En efecto, si $\nu_{i+1}>0$, entran al menos dos rectas en $E_{i+1}$.
Entonces $E_i-E_{i+1}\ge2$, mientras $u_i-u_{i+1}\le1$.

Sea $c=\sum_{L\text{ larga}}|L|-W$. Cada punto está cubierto por hipótesis.
Su exceso de incidencias no supera las parejas de rectas que pasan por él.
Así $0\le c\le\binom{\delta}{2}$. Además $r\le\delta$, por transversalidad.
Como $E_1=W+c-2\delta$, resulta
$$
 \nu_1\le\max(0,r+c-2\delta+1)\le\binom{\delta-1}{2}=:H.
$$
Con $\delta=1$, todas las $E_i$ caben en sus ofertas iniciales.

## Cuántos niveles quedan

Sea $p$ el número de necesidades positivas posteriores.
Suponemos desde ahora $p>0$ y $\delta\ge2$, por lo que $U\ge2$.
La segunda recta más larga tiene tamaño $K_2\le U+1$.
La observación anterior da $p\le K_2-2$.
Vamos a probar que $p<M$ en todos los casos.

Para $r_2=1$, basta $K_2-2\le U-1<M$.
Si $r\ge3$, fuera de la máxima hay al menos $r+r_2-2$ puntos en dos rayos.
Una segunda recta exterior usa hasta dos de esos puntos y uno sobre la máxima.
Luego $K_2\le U-r-r_2+5$ y $p\le U-r_2=M-1$.

Queda $r=r_2=2$.
Aquí $M=U-1$, y sólo podría persistir el nivel $i=U-1$.
Para ello $K_2=U+1$, y esa segunda recta contiene todos los $U$ exteriores a la máxima.
Sólo una segunda recta puede hacerlo, pues $U\ge2$.
Así $E_i=K-U+1$ cuando ese nivel pueda persistir.
Tenemos $f_h\ge2$: si $f_h=1$, no quedaría fila después de aquella posición, dando $M=0$.
En general esto implicaría $U=r_2-1$ y $U\ge r+r_2-2$, luego $r=1$ y $U=0$.
Entonces $u_i\ge\min(k,K-U+1)=K-U+1$.
La supuesta necesidad no persiste. Esto concluye $p<M$.

## Dos certificados de terminación

Si $\nu_1\le\min(k,M-1)$, todas las necesidades caben en la segunda ronda.
En efecto, entre $M$ filas, la fila de índice $p$ mide al menos $\min(k,M-p)$.
Las longitudes inferiores a $k$ son distintas.
Cada nueva oferta cumple $u_i'\ge\min(k,M-i)\ge\nu_i$ por el decrecimiento estricto.
Una igualdad pagada regularmente agota esa necesidad.
Las salidas posteriores se asignan por el mismo intercambio de la primera ronda.

También alcanza $\nu_1\le D=K-U-1$.
Cuando $D>0$, los niveles $i=U,\ldots,K-2$ sólo reciben aportes de la máxima.
Sus pagos son exactamente $D,D-1,\ldots,1$.
Son salidas, pues $f_h\ge2$ y $k\ge K-1$.
Después de reservar esas cantidades, ninguna fila libre puede medir entre uno y $D$.
Una fila de tal longitud habría sido tomada, a más tardar, por su propia petición.
En efecto, esas longitudes son únicas y se elige la menor fila suficiente.
En la segunda ronda, todas las ofertas superan entonces $\nu_1$.
Los $p+1$ retiros están disponibles por $p<M$. La ronda termina.

Si $U\ge\binom\delta2+1$, la primera condición basta.
En efecto, $M-1=U-r_2\ge r+c-2\delta+1$ usando $r+r_2\le2\delta$.
También $k=U+K-r\ge r+c-2\delta+1$.
Si $K\ge U+H+1$, la segunda condición basta.
En el resto, $W=K+U\le2\binom\delta2+H$, como afirmamos. $\square$

## Control de perfiles

Para $q$ rayos mayores eliminados, toda recta exterior conserva al menos $(|L|-q)^+$ puntos.
Sus parejas requieren
$$
\sum_L\binom{(|L|-q)^+}{2}\le\sum_{i,j>q,\ i<j}r_ir_j .
$$
Además hay al menos $r_1r_2$ rectas exteriores y al menos $W-K+1$.
La primera cuenta las parejas de los dos rayos mayores.
La segunda es la [cota de incidencia](../geometry/RECTAS_QUE_EVITAN_EL_CENTRO.md).

Eliminemos también una recta exterior máxima.
Cada otra recta conserva al menos $(|L|-q-1)^+$ puntos.
Entre los rayos restantes se quita al menos un punto de $K-q$ rayos, si $q<K$.
La cota superior de parejas disponibles resulta restando uno a los $K-q$ mayores rayos restantes.
En efecto, quitar puntos de rayos grandes elimina menos parejas cruzadas.
El [programa independiente](rev_tablero_rayos.cpp) usa solamente estas condiciones necesarias.
Conserva también perfiles virtuales: esto no afecta la cobertura de espacios genuinos.
Entre $3\le W\le21$ retuvo 41.217.072 perfiles.
Todos terminaron correctamente. [Hasta 19](rev_tablero_perfiles.log) · [20 y 21](rev_tablero_20y21.log)

Los [controles geométricos](rev_tablero_rayos.log) incluyeron 30.000 sistemas auténticos.
También se comprobaron [235 diseños completos](rev_tablero_planos.log), hasta orden 256.
El [ensayo de reinserción](rev_quitar_rayospobres.py) reconstruyó los ideales de 120 espacios.
Contrastó 923.658 proyecciones y 1.498.325 monomios. [Registro](rev_quitar_rayospobres.log)

**Corolario.** Hasta cinco exteriores largas permiten cualquier peso central.
Para $\delta\le4$, el teorema reduce cualquier fallo a $W\le15$.
Para $\delta=5$ alcanza $W\le26$.
Dos cálculos agotaron este segundo caso con distintas condiciones necesarias.
El [primero](rev_tablero_delta5.log) ejecutó la asignación en los 56 perfiles residuales.
El [segundo](../hall/rev_cinco_largas.cpp) usó condiciones más débiles.
Sus 1.137.333 perfiles compatibles terminaron en hasta dos rondas.
[Registro independiente](../hall/rev_cinco_largas.log)

La [segunda implementación](../hall/rev_cinco_largas.cpp) recorrió 1.137.333 perfiles para cinco rectas exteriores largas.
Su dominio incluye los 56 perfiles restantes del cálculo local hasta $W=26$.
Todos terminaron en hasta dos rondas. [Registro independiente](../hall/rev_cinco_largas.log)
Por tanto se admiten cinco rectas exteriores largas sin limitar sus tamaños ni el peso central.

Para seis rectas exteriores largas, el [barrido local](rev_tablero_delta6.log) controló 8.734 perfiles residuales.
Un [segundo enumerador](../hall/rev_seis_largas.cpp) retuvo 825 tras sus sombras adicionales.
Todos terminaron en hasta dos rondas. [Registro independiente](../hall/rev_seis_largas.log)

Para siete exteriores largas, basta $W\le57$ y $U\le21$.
El [primer enumerador](../hall/exteriores_largas.cpp) resolvió los 306.038 inventarios restantes bajo sus sombras.
Nuestra [segunda enumeración](rev_siete_largas.cpp) fijó primero la máxima y acotó la incidencia total.
Visitó 13.793.410 inventarios intermedios y recuperó los mismos 306.038 tableros.
Uno precisó tres rondas. Todos terminaron. [Registro independiente](rev_siete_largas.log)
