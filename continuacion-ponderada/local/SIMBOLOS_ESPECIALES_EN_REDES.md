# Símbolos especiales en redes latinas

Usamos el [teorema de restauración](REDES_LATINAS_PONDERADAS.md) con su criterio de bordes.

## Dos símbolos dobles

Sea un cuadrado latino de orden $n\ge3$.
Hasta dos símbolos de $C$ pueden tener peso dos.
Los demás símbolos pesan uno.
Los pesos de $A$, $B$ y $p$ siguen siendo arbitrarios.

**Prueba.** Sin símbolos dobles se aplica el teorema inicial.
Con un único símbolo doble, ordenemos arbitrariamente las columnas de $B$.
Ordenemos las filas según el índice creciente de su socio.
Cada prefijo occidental contiene cero o una unidad más que el correspondiente oriental.
En la última banda sólo la última parte puede superar $b_*+1$.
Empieza en $w(C)+\sum_{j\ne n}b_j-2\ge w(C)$.
Por tanto toda marca antigua espera hasta $b_*$ y vale la soldadura.

Queda el caso de dos símbolos dobles.
Numeremos las columnas según el orden elegido en $B$.
Cada fila determina una arista entre las columnas correspondientes a los dos símbolos dobles.
Cada columna pertenece dos veces al conjunto de aristas, contando multiplicidad.
Nunca aparece un lazo.
Resulta una unión disjunta de ciclos, incluidos ciclos de dos aristas paralelas.

Fijemos primero un ciclo con vértices consecutivos $v_0,\ldots,v_{m-1}$.
Ordenémoslos como $v_0,v_1,v_{m-1},v_2,v_{m-2},\ldots$.
Ordenemos sus aristas lexicográficamente por los índices crecientes de sus extremos.
Las aristas son $(1,2),(1,3),(2,4),\ldots,(m-2,m),(m-1,m)$.
Para $m=2$ aparecen dos veces $(1,2)$.
Cada transición $(i,j)\to(i',j')$ cumple $i\le i'\le j\le j'$.
Así, cualquier prefijo contiene cero o un extremo adicional de la arista anterior.

Concatenemos los ciclos, tanto en columnas como en aristas.
En cada unión, intercambiemos las dos columnas fronterizas.
Estos intercambios usan posiciones disjuntas, incluso cuando hay ciclos dobles consecutivos.
Conservamos el orden interno de cada componente.
En cada unión, los extremos de las aristas fronterizas ahora se intercalan.
También allí vale la propiedad de los prefijos.

La fila correspondiente a la arista $e$ usa las partes $b_j+1+\mathbf1_{j\in e}$.
Después de cada columna, la diferencia entre los cortes occidentales y orientales vale cero o uno.
Toda banda tiene anchura al menos uno.
Por tanto, las distancias internas deseadas se conservan.

Supongamos primero que los pesos en $B$ tienen mínimo y máximo distintos.
Elegimos una arista incidente en una columna de peso mínimo y dejamos su ciclo último.
Rotando y reflejando ese ciclo, hacemos que dicha arista termine el orden.
Su extremo mínimo queda penúltimo dentro del ciclo.
Su compañero ocupa la última posición global.
En la última banda, el salto del mínimo es hasta $b_*+1$.
Los demás saltos también respetan esa cota, salvo quizá el último.
Éste empieza en $w(C)+\sum_{j\ne n}b_j-2\ge w(C)$.
En los sitios correspondientes a marcas antiguas, la altura $z+1$ nunca excede $w(C)$.
Por tanto, la espera vertical es hasta $b_*$.
La soldadura previa conserva todas las distancias.

Cuando $B$ tiene peso constante, todas las filas tienen las mismas masas.
Coloquemos un salto excepcional primero y el otro último, idénticamente en todas ellas.
En $C$ coloquemos primero un símbolo doble.
El primer salto espera hasta $b_*$ desde cualquier corte de $C$.
El último comienza después de todas las alturas relevantes, como antes.
Los demás saltos miden $b_*+1$. Esto concluye la prueba. □

El [verificador de dos símbolos](dos_simbolos_marcados.py) reconstruye los ideales completos.
El [registro](dos_simbolos_marcados.log) incluye cuadrados modificados mediante intercambios de intercalados.

## Un símbolo de peso libre

Sea $d\ge1$ el peso de un símbolo de $C$.
Los demás pesan uno.
Ordenemos $B$ por pesos $b_1\ge\cdots\ge b_n$.
Sea $u_i$ la fila que empareja el símbolo distinguido con la columna $i$.
Se admite cualquier $d$, siempre que $w(u_{i+1})\ge b_i-b_{i+1}$ para $1\le i<n$.

**Prueba.** La fila $u_i$ empieza con la parte $d+b_i$.
Después colocamos $1+b_j$ en orden creciente de índice, omitiendo $i$.
Compare dos filas consecutivas después de $l$ partes.
Sus prefijos difieren exactamente en $b_i-b_{i+1}$ si $1\le l\le i$.
Después coinciden, pues ya incluyen ambas columnas.
La anchura $w(u_{i+1})$ admite todas esas diferencias.
En $C$ coloquemos primero el símbolo de peso $d$.
Todo corte antiguo mide al menos $d$.
En la última banda, la primera parte vale $d+b_n$.
La espera desde cualquier corte antiguo nunca supera $b_*$ dentro de esa parte.
Las partes restantes miden hasta $1+b_*$, donde también basta esa espera.
Esto prueba la soldadura planar para cualquier peso central. □


## Símbolos consecutivos en una red cíclica

Numeremos filas, columnas y símbolos en $\mathbb Z/n$, con entrada $j-i$.
Supongamos que los símbolos dobles forman un arco propio de longitud $l$.
Los restantes son unitarios. Los pesos de $A,B,p$ son libres.
Basta cualquiera de estas condiciones.

- Se cumple $n\ge3l$.
- Algún arco de $n-l$ columnas contiene todas las columnas de peso máximo.
  En particular, basta que ese máximo sea único.

**Prueba.** Ordenemos las columnas como $0,1,-1,2,-2,\ldots$, admitiendo rotar el origen.
Cada prefijo $S_s$ es un arco de $s$ elementos.
Su centro vale cero para $s$ impar y $1/2$ para $s$ par.
Representemos cada vértice mediante una celda circular de longitud uno centrada allí.
Dos arcos discretos de longitudes $l,s$ se superponen en exactamente su longitud continua común.

Para $d\in[0,n/2]$ igual a la distancia entre centros, esa longitud es
$$
f(d)=\max(0,\min(l,s,(l+s)/2-d))+\max(0,(l+s)/2+d-n).
$$
La primera contribución corresponde al encuentro directo y la segunda al encuentro por la vuelta.
Si la segunda crece, la primera decrece con pendiente menos uno:
en ese intervalo $|l-s|/2\le d\le(l+s)/2$.
Por consiguiente $f$ es no creciente y sus pendientes están entre menos uno y cero.

Los arcos de filas tienen centros en una sola retícula, entera o semientera.
Ordenémoslos desde el más cercano al punto $1/4$ hasta el más alejado circularmente.
Para centros enteros es el orden $0,1,-1,2,-2,\ldots$.
Sus distancias al cero forman $0,1,1,2,2,\ldots$ hasta llegar al antípoda.
Sus distancias al medio forman $1/2,1/2,3/2,3/2,\ldots$.
La retícula semientera da estas mismas dos listas intercambiadas, por reflexión respecto de $1/4$.
Por tanto, cada $|I\cap S_s|$ disminuye a lo sumo uno entre dos filas sucesivas.
La composición de la fila $I$ tiene partes $b_j+1+\mathbf1_{j\in I}$.
Sus cortes consecutivos cumplen todas las ventanas intermedias, incluso cuando la banda mide uno.

La última fila tiene como arco las $l$ columnas finales.
En efecto, el complemento de $S_{n-l}$ es un arco de longitud $l$.
Es el único con intersección cero respecto de dicho prefijo.
Por la monotonía, la última fila debe corresponder a ese complemento.

En la primera hipótesis, los $n-l$ grupos iniciales suman al menos $2(n-l)\ge n+l=w(C)$.
Toda altura del núcleo queda allí, bajo saltos hasta $b_*+1$.
En la segunda, una rotación sitúa todas las columnas máximas en el prefijo $S_{n-l}$.
Cada salto de la zona doble mide entonces hasta $(b_*-1)+2=b_*+1$.
Cualquiera de las hipótesis conserva el núcleo y su histograma para todo peso de $p$.
Queda probada la afirmación. □

**Un límite de la palabra común.** En el cuadrado cíclico de orden seis, tomemos los símbolos dobles $0,1,3$.
Ensayemos todos los órdenes comunes de las seis columnas.
Para cada uno, ordenemos decrecientemente los seis perfiles de intersecciones prefijas.
Si existe una cadena de dominancia, ese orden lexicográfico debe realizarla, pues conserva toda desigualdad coordenada.
Ninguno de los $720$ órdenes produce una cadena.
Si los seis pesos de $B$ son $10,11,12,13,14,15$ y los de $A$ son uno o dos,
cualquier corte anterior de otro índice queda fuera de la ventana.
En efecto, los dos prefijos hasta igual índice difieren en hasta tres.
Saltar a otro índice paga al menos once.
Por tanto el esquema de una palabra fija fracasa en una incidencia auténtica.
El caso general permite composiciones diferentes por fila.

El [verificador](simbolos_en_un_intervalo.py) controla 945 tamaños y arcos, además de la obstrucción.
Reconstruye también el polinomio sobre 54 redes cíclicas y 54 redes con un símbolo libre.
Los conteos completos figuran en su [registro](simbolos_en_un_intervalo.log).

## Tres rayos completamente heterogéneos

Sean $A,B,C$ tres poblaciones no vacías en los rayos del centro.
Tomemos cualquier familia de triples transversales que preserve la unicidad de cada pareja.
Los pesos de cada punto pueden variar.
Sea $q$ un punto de peso máximo $c_*$ en $C$.
Sea $c_2$ el máximo peso restante, o uno cuando no reste ninguno.
Pongamos $b_*=\max_{j\in B} w_j$.

Supongamos que una fila $u\in A$ empareja $q$ con un punto $v\in B$.
Pidamos $w_v\ge w(C)-c_*$.
La fila $u$ queda última.
En las otras filas elijamos cualquier orden.
Cada fila, exceptuando la primera, debe tener anchura por lo menos $b_*+c_2-1$.
Entonces cualquier peso del centro admite una O-sucesión pura.

**Prueba.** En cada fila coloquemos primero el grupo que contiene $q$.
Su masa está entre $c_*$ y $c_*+b_*$.
Ningún otro grupo supera $c_2+b_*$.
Todo corte oriental alcanza altura por lo menos $c_*$.
Si todavía está debajo del primer corte occidental, espera hasta $b_*$.
Tras el primer corte espera hasta $c_2+b_*-1$.
Así quedan verificados todos los pasos entre bandas.

En el núcleo de dos rayos coloquemos primero $q$ en altura.
En anchura coloquemos primero un punto de peso $b_*$.
Toda altura antigua está entre $c_*$ y $w(C)$.
En la última fila, $c_*+w_v\ge w(C)$.
Desde cualquier marca antigua se espera a lo sumo $w_v\le b_*$ hasta ese corte.
La soldadura planar realiza toda multiplicidad central. □

También alcanza que, en la última fila, todos los grupos restantes pesen hasta $b_*+1$.
En ese caso el primer grupo protege hasta su corte, y después basta cualquier grupo.
Ninguna condición de dominancia en masa total resulta necesaria en esa variante.

El [control](tres_rayos_con_un_peso_dominante.py) genera emparejamientos parciales por incidencia.
En 59 de sus 60 espacios, los tres rayos tienen pesos heterogéneos.
Su [registro](tres_rayos_con_un_peso_dominante.log) incluye 31.174.232 monomios.

## Controles independientes

El [primer control](../geometry/rev_dos_simbolos_y_dominantes.py) reconstruyó 104 geometrías.
Calculó 29.315.192 monomios y buscó directamente los órdenes de las columnas.
Cubre tanto los símbolos dobles como la transversal dominante. [Registro](../geometry/rev_dos_simbolos_y_dominantes.log)

El [segundo control](../hall/rev_simbolos_latinos.py) comprobó 1.829 pares de parámetros.
Reconstruyó 94 redes y 9.884.788 monomios.
Cubre el arco de dobles y la columna con un símbolo libre. [Registro](../hall/rev_simbolos_latinos.log)
