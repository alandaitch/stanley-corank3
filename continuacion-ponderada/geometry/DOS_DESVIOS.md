# Dos pesos exteriores libres y tres centros libres

Tomemos tres centros independientes y un núcleo uniforme exterior de rango tres.
Toda recta no ordinaria es una triple con exactamente un centro.
Todos los puntos exteriores, salvo dos, tienen un peso común $b$.
Las dos excepciones y los tres centros tienen pesos enteros positivos arbitrarios.
**Teorema.** El vector $h$ del dual admite un ideal puro.

**Preparación.** Denotemos por $a,c$ los pesos de las dos excepciones, con $a\le c$.
Sea $t$ la cantidad de exteriores de peso común $b$.
Si $a\ge b$, ambas excepciones son dominantes.
El resultado sigue de [TRES_PAREJAS.md](TRES_PAREJAS.md), pues todo otro peso vale $b$.
Supongamos entonces $a\le b$.
El rango del núcleo exige $t\ge1$.

Usamos las tres proyecciones cúbicas probadas en TRES_PAREJAS.md.
Para un orden exterior de pesos $w_1,\ldots,w_m$ ponemos $P_i=\sum_{j\le i}w_j$.
Vamos a conseguir tres composiciones, una por emparejamiento.
En $XZ$ exigimos cortes en cada intervalo $[P_i,P_{i+1}]$, para $1\le i\le m-2$.
En $XY$ exigimos cortes en cada intervalo $[P_i,P_i+w_m]$.
Para $ZY$ exigimos esta última condición en el orden exterior inverso.
La anchura de sus ventanas es así $w_1$.
Estas condiciones garantizan la inclusión de todas las cajas uniformes ponderadas.

## Eliminar dos puntos de peso común

Cada pared determina, independientemente, una lista de pesos de sus grupos.
Las proyecciones cúbicas sólo usan estas listas.
Por tanto las dos eliminaciones siguientes pueden suprimir puntos distintos en paredes distintas.
Lo reducido es una terna abstracta de listas.

Si $t\ge6$, cada pared tiene dos puntos comunes ajenos a las excepciones, como mínimo.
Podemos quitar uno de sus grupos $bb$ o dos grupos sueltos $b$.
En efecto, hasta dos puntos comunes pueden estar emparejados con las excepciones.
Todos los restantes son libres o participan por parejas entre sí.
Tras quitar dos, quedan tres firmas abstractas para $t-2$ puntos comunes.
La eventual pareja de excepciones aparece en no más de una firma, por unicidad de rectas.
Esta propiedad se conserva.

Supongamos que para esas firmas tenemos un núcleo con $w_1=b$ y $w_m\ge b$.
Recuperemos el núcleo mayor anteponiendo $b,b$.
En $XZ$ y $XY$ anteponemos los grupos quitados, en su respectiva pared.
En la orientación inversa de $ZY$ los añadimos al final.
El peso de esos grupos es siempre $2b$.
En las dos primeras paredes aparece un corte en $2b$.
Las antiguas ventanas se desplazan exactamente $2b$ y siguen cubiertas.
Las dos ventanas nuevas tienen prefijos $b,2b$.
El corte $2b$ cubre ambas, también en $XY$ porque $w_m\ge b$.

En $ZY$ no se desplazan las ventanas anteriores.
Las nuevas comienzan en $W-b$ y $W$, con $W$ el antiguo peso total.
La primera representa el prefijo de longitud $m-1$ del antiguo núcleo inverso.
El corte recién creado en $W$ alcanza ambas ventanas.
La anchura $b$ permanece, pues el núcleo extendido sigue empezando por $b$.
Los extremos requeridos se conservan.
Esto reduce cualquier $t\ge6$ a $t=4$ o $5$.

## Las firmas pequeñas

Una firma se codifica por $(z,u,v,n)$.
Aquí $z$ indica si las excepciones están emparejadas.
Los bits $u,v$ indican si cada excepción está emparejada con un punto común.
Por ello $u,v\le1-z$.
Se tienen además $n$ parejas $bb$.
Los $t-u-v-2n$ puntos comunes restantes quedan sueltos.
Las ternas de firmas se enumeran sin orden porque podemos permutar los centros.

Para $t=4,5$ comprobamos todas las ternas con $\sum z\le1$.
Esto incluye cualquier firma abstracta producida por la eliminación.
En esos tamaños requerimos primer peso $b$ y último peso al menos $b$.
Para $t=1,2,3$ tratamos directamente la incidencia original.
Allí agregamos $\sum u\le t$, $\sum v\le t$, $\sum n\le\binom t2$.
Cada desigualdad cuenta aristas distintas en los tres emparejamientos originales.
En estos tamaños finales se admite cualquier orden de los extremos.

## Cámaras racionales

Las ventanas comparan dos sumas de subconjuntos de las masas exteriores.
En particular, $P_i+w_m$ es suma de un subconjunto porque $i\le m-2$.
La diferencia de tales sumas tiene forma $h b+u'a+v'c$, con $|h|\le t$.
Los coeficientes $u',v'$ pertenecen a $\{-1,0,1\}$.
Por homogeneidad normalicemos $b=8$.
En $0<a<8$ las rectas no verticales son $c=8k+s a$ con $s=-1,0,1$.
Incluimos también la frontera $c=a$.
Los niveles verticales satisfacen $(s-s')a=8k$ cuando dos rectas intercambian orden.
El único valor interior posible es $a=4$.
Así bastan las secciones $a=2$ y $a=6$.
En cada sección elegimos el punto medio entre niveles consecutivos de $c>a$.
La cota artificial $8(t+3)$ supera todas las rectas de comparación.
Su último intervalo representa también el dominio no acotado.
No existen líneas adicionales de comparación en su interior.

Cada cámara abierta conserva los signos de todas las comparaciones relevantes.
Los testigos obtenidos allí también sirven en su clausura porque usan desigualdades débiles.
Para una firma existen sólo finitas órdenes de grupos y núcleo.
Por tanto las cámaras cubiertas proporcionan también sus fronteras, incluyendo $a=b$ y $a=c$.

Para cada terna y muestra, dos_desvios.cpp enumera los órdenes del núcleo.
En cada pared enumera las permutaciones distintas de sus pesos de grupos.
Calcula los cortes propios y comprueba las ventanas directamente.
Finalmente prueba las seis asignaciones posibles de colores a los ejes.
El registro dos_desvios.log contiene 25.831 combinaciones de firma y cámara.
Todas dieron un testigo.
El pegado cúbico concluye la demostración. $\square$

**Regeneración.**

```sh
g++ -std=c++17 -O3 dos_desvios.cpp -o dos_desvios
./dos_desvios 1 5
```

Las seis obstrucciones preliminares con dos puntos comunes desaparecieron al exigir aristas reales.
La reducción larga usa el dominio relajado sólo en tamaños cuatro y cinco.
