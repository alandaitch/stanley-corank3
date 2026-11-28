# Ocho puntos de peso común fuera de una recta arbitrariamente ponderada

**Teorema.** Sea $A$ una recta de una matroide simple de rango tres.
Supongamos que hay hasta ocho puntos en $Q$, su complemento.
Asignemos a los puntos de $A$ multiplicidades positivas arbitrarias e independientes.
Los puntos de $Q$ reciben cualquier multiplicidad positiva común $b$.
Entonces el vector $h$ del dual es una O-sucesión pura.

Para hasta siete puntos usamos la [prueba anterior](SEIS_EXTERIORES_COMUNES.md).
Si $Q$ es colineal, basta el [teorema para dos rectas](../raiz/DOS_RECTAS_COMPLETO.md).
Supongamos $k=|Q|=8$ y rango tres en $Q$.

## Los datos que hay que cubrir

Sea $Q_l$ el número de rectas de longitud $l$ en la restricción a $Q$.
Cada centro $p\in A$ determina una partición $\pi_p$ de ocho.
Sus partes son los grupos exteriores sobre las rectas por $p$, exceptuando $A$.
Escribamos $m_l(\pi)$ para la cantidad de partes de tamaño $l$.

Suprimimos temporalmente los centros que sólo tienen grupos individuales.
Al final pueden agregarse como refinamientos de cualquier lista.
Los demás forman un multiconjunto de tipos $I$, ahora incluyendo las repeticiones.
Dos centros distintos sobre $A$ nunca pueden contener el mismo par exterior en un grupo.
Así para $l\ge2$ pedimos
$$\sum_{\pi\in I}m_l(\pi)\le Q_l.$$
Además, $m_l(\pi)<Q_l$ obliga a que $\pi$ tenga al menos $l$ partes.
En efecto, esos $l$ puntos de una recta no usada ocupan grupos distintos.

Sea $K$ la longitud de una máxima del núcleo $Q$.
Cada otra longitud $l$ satisface $l\le k-K+1$.
Luego de retirar aquella máxima, pedimos $\sum\binom{l-1}2\le\binom{k-K}2$ por parejas exteriores.
También pedimos $\sum_lQ_l\binom l2=\binom k2$.
Enumeramos todos los inventarios enteros que cumplen estas condiciones, con $2\le K<k$.
Los centros no triviales consumen una pareja o más, así son siempre finitos.
Cada geometría real aparece en este dominio, que admite también inventarios virtuales.

## Cómo se comprueba cada testigo

El [certificado comprimido](ocho_exteriores_testigos.jsonl.gz) contiene 817 líneas JSON.
Cada línea declara las longitudes no ordinarias del núcleo y dos particiones de cabecera.
Las composiciones de ambas cabeceras tienen cortes propios $C_X,C_Y$.
Algunas entradas contienen también una lista ordenada de centros iniciales, denominada $P$.
Sus multiplicidades independientes se denotan por $a_p$. El peso total inicial sobre $A$ es $D=\sum_{p\in P}a_p$.

Una entrada cubre $I$ si sus centros iniciales pueden retirarse de $I$ con multiplicidad.
Los restantes tipos deben repartirse entre dos listas.
En cada lista el primer tipo refina su cabecera; cada tipo posterior refina el anterior.
El [lema de las dos paredes](../raiz/DOS_LISTAS_EN_UNA_RECTA.md) permite entonces agregar todos esos centros.
Basta certificar sobre la semilla inicial las paredes $XZ$ y $YZ$.
Con pesos exteriores $b$, cada parte exterior tiene sus cortes multiplicados por $b$.
El grupo común final tiene masa $D$. Cuando $D>0$ aporta también el corte $kb$.
Insertar posteriormente una clase no modifica las partes exteriores de las demás clases.

**Sin centros iniciales.** Las cajas explícitas tienen anchuras positivas $(x,y,z)$ de suma $k$.
Se enumeran los monomios de los rectángulos tridimensionales correspondientes.
En cada grado su cantidad debe igualar el $h$ de $Q$.
Se determina $h$ dividiendo $1-\sum_lQ_lz^{k-l}$ por $(1-z)^3$ hasta grado $k-3$.
Las cajas son puras por la suma de anchuras.
Las dos paredes exigen $z\le v\le k-x$ y $z\le u\le k-y$, respectivamente.
Aquí $v\in C_X$ y $u\in C_Y$. La dilatación por $b$ conserva ambas condiciones.

**Con centros iniciales.** Si $|P|\ge2$, elegimos como principal la recta $A$.
Hay $k$ pisos. Para $p\in P$ y $j\ge1$, definimos
$$z_j^p=\sum_{g\in\pi_p}(g-j)^+.\tag{1}$$
Si $P=\{p\}$, elegimos una sola parte principal $g_0$ de $\pi_p$.
Hay $k-g_0$ pisos y omitimos dicha parte de (1).
La recta principal contiene a $p$ y a sus $g_0$ puntos.
Con cualquier cantidad de centros, escribimos $d$ para el número de pisos.

Cada piso $s$, desde uno hasta $d$, es una composición de $D+b(k-s)$.
El testigo escribe $v>0$ por una parte ordinaria de peso $bv$.
También contiene un símbolo negativo por cada centro inicial, siempre en el mismo orden.
El símbolo $-1-h$, con $h\ge0$, indica una parte de peso $a_p+bh$.
Sólo se exige el siguiente multiconjunto de alturas $h$ para el centro $p$:
$$
\left\{\#\{j\ge1:z_j^p\ge s\}:1\le s\le d\right\}.
\tag{2}$$
Se puede permutar su orden entre pisos.
El control de cortes que sigue comprueba el anidamiento resultante.

Para cada $l\ge2$, restemos de $Q_l$ los grupos usados por los centros iniciales.
Sea $B_l=Q_l-\sum_{p\in P}m_l(\pi_p)$.
Son las rectas exteriores a los centros iniciales en la geometría de la semilla.
Pedimos exactamente $\sum_{l>v}B_l$ partes ordinarias de tamaño $v$ para cada $v\ge2$, sumando todos los pisos.
Las partes unitarias quedan determinadas piso por piso por la suma total.

Un corte se representa por $(j,t)$.
Éste tiene $j$ centros iniciales a la izquierda y $t$ unidades ordinarias antes del corte.
Su posición efectiva es $a_1+\cdots+a_j+tb$.
Todo corte $(j,t)$ del piso superior debe tener abajo $(j,t)$ o $(j,t+1)$.
Así los dos rectángulos correspondientes se contienen en la dirección necesaria.
Cada piso ocupa $b$ alturas consecutivas. Sus cajas tienen grado maximal común $D+kb-3$.

Las pruebas de pertenencia a las paredes se reducen a
$$s\le v\le k-t,\qquad s\le u\le s+t.$$
Aquí $v\in C_X\cup\{k\}$ y $u\in C_Y\cup\{k\}$.
En efecto, la anchura $X$ del corte es $tb$ más algunos pesos iniciales.
La altura $Z$ vale $sb$.
La mayor $X$ permitida por $v$ es $(k-v)b+D$.
Los pesos iniciales anteriores al corte suman hasta $D$.
El mismo argumento con los pesos restantes prueba la segunda condición para $Y$.

## Verificación del polinomio de la semilla

Con $b=1$, sea $T_r$ la cantidad total de partes de longitud $r\ge2$.
El [numerador por pisos](../raiz/PARTES_DISTINGUIDAS_EN_RECTA.md) depende sólo de estos conteos.
Después de multiplicar por $(1-z)^3$, las constantes telescopan a $1-z^d$.
Así queda registrada la recta principal, de masa total $D+k-d$.
El término de partes en grado $D+k-r$, para $r\ge3$, es $T_r-T_{r-1}$.

Los términos ordinarios producen $-B_r$ por la condición anterior.
El centro $p$ aporta la cantidad de sus grupos secundarios de tamaño $g$ con $a_p+g\ge r+1$.
Debe restarse su cantidad total de grupos secundarios si $a_p\ge r+1$.
Esto sigue restando dos valores consecutivos de (1), con $z_0^p=d$.
La diferencia $T_r-T_{r-1}$ recupera sus rectas y la corrección puntual del numerador.
Hay $\deg(p)-1$ grupos secundarios, tanto con uno como con varios centros.
En el caso unitario se omite la recta principal.
En el caso múltiple se omite $A$.
Los otros puntos tienen peso uno; sus correcciones empiezan después del grado $D+k-3$.
Se obtiene exactamente el polinomio $h$ requerido, pues ambos polinomios terminan en ese grado.

El argumento sólo utilizó las multiplicidades en (2), sin exigir orden decreciente.
Para escalar las unidades por $b$ usamos el mismo argumento de polinomios formales.
El numerador de las losas y el de incidencias son polinomios en $z^b,z^{a_1},\ldots,z^{a_{|P|}}$.
Coinciden para $b=1$ y todos los enteros positivos independientes $a_i$.
Elegir los $a_i$ como potencias suficientemente separadas fuerza igualdad coeficiente por coeficiente.
Por tanto coinciden también para cualquier entero $b>0$.

## Resultado computacional

| Vía encontrada | Inventarios |
| --- | ---: |
| Ideal del núcleo sin centros iniciales | 125.925 |
| Pisos con alturas distinguidas decrecientes | 8.451 |
| Pisos que admiten permutar esas alturas | 140 |
| Total | 134.516 |

La tabla cubre todos los inventarios anteriores. Así queda probado el teorema. □

El [generador](certificar_ocho_exteriores.py) emplea las rutinas de [particiones](exteriores_en_dos_listas.py),
[pisos ordenados](sembrar_partes_y_listas.py) y [permutaciones de alturas](permutar_alturas.py).
**Reproducción:** ejecutar `python3 certificar_ocho_exteriores.py` desde este directorio. [Registro](certificar_ocho_exteriores.log)

El [verificador independiente](../geometry/rev_ocho_exteriores.py) regenera los 134.516 inventarios.
Comprobó 663 ideales explícitos y 154 semillas mediante numeradores multivariados.
Verificó 754 pisos y 2.704 cortes. [Registro independiente](../geometry/rev_ocho_exteriores.log)

El [ensayo geométrico](ocho_exteriores_reales.py) materializa las contracciones y las cajas con pesos positivos.
Incluye núcleos con cuádruple y varias triples, así como inversiones de alturas entre pisos.
El [registro](ocho_exteriores_reales.log) cuenta sus ventanas y monomios.
