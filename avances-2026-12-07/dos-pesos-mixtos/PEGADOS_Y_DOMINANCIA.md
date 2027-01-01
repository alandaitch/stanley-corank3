# Pegados, restricción pesada y dominancia con orden libre

14 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

Esta nota continúa a [DOS_NUCLEOS](DOS_NUCLEOS.md) y a [ULTIMO_PUNTO_LIBRE](ULTIMO_PUNTO_LIBRE.md). Usa su marco: puntos con pesos, orden de inserción, palabras, bloques, disposiciones, cortes y pila anidada.

## 1. Resumen

**Probado a mano.**

- Lema H′. La restricción a los puntos pesados hereda la pila anidada con cualquier orden de inserción. Quita una hipótesis del Lema H de DOS_NUCLEOS.
- Lema V. Dos espacios con pila anidada se pegan por un punto si el orden del segundo empieza en ese punto.
- Lema P3. Cada uno de los tres primeros puntos de un orden con pila puede ir primero.
- Lema R. Dos espacios con pila anidada se pegan por una recta, bajo dos hipótesis sobre sus órdenes.
- Lema W. Los puntos livianos van primero si cada recta mixta tiene un solo punto pesado.
- Lema T. Con escalas separadas y entre dos centros pesados seguidos, las letras livianas solo rompen las igualdades justas de la pila pesada.
- Ejemplo B6. Con una recta mixta de dos puntos pesados, la pila pesada no se extiende con el mismo orden.
- Lema N. En una pila de dominancia con orden libre, las letras más pesadas que el centro anterior quedan congeladas. Sale una condición necesaria sobre el orden.
- Lema S. Una pila de dominancia se restringe a los $k$ puntos más pesados, con el orden inducido.
- Proposición F. El plano de Fano admite pila anidada para todo peso, con un orden explícito.

**Asistido por cómputo.**

- La reparación local falla con 10 puntos. La reparación final sirve en ese ejemplo.
- El ejemplo de 14 puntos de DOS_NUCLEOS admite pila anidada con un solo punto movido. Sale del Lema V y de cómputos de 7 y 8 puntos. DOS_NUCLEOS ya daba otra pila, con dos puntos movidos.
- Dos planos de Fano con un punto común admiten pila anidada para todo peso. Son 13 puntos. Sale del Lema V, de la Proposición F y de un cómputo de 7 puntos.
- Teorema P8. En un sistema de ternas de a lo sumo 8 puntos, todo punto es el primero de algún orden con pila anidada, con todo peso. Sale un corolario: un árbol de piezas de a lo sumo 8 puntos admite pila anidada.
- Con 9 puntos hay un sistema rotulado donde el punto más pesado no puede ir primero por dominancia.
- Todos los sistemas de ternas rotulados de 6 a 9 puntos tienen pila de dominancia con orden libre. El [control](control_pegados.py) recorre los de 6, 7 y 8 puntos. Un [segundo programa](control_dominancia_ternas.py) recorre los de 9.
- Agregado del 19 de diciembre. Dos rotulados del sistema de Steiner de 13 puntos no tienen pila de dominancia con ningún último punto. Uno la tiene con un punto movido. El otro pide dos puntos movidos. Están en el §9.

**Comprobado en ejemplos.** El control comprueba los lemas H′, V, W y S en espacios al azar de hasta 11 puntos.

**Resultados previos que esta nota usa y no repite.** La dominancia es el §5 de [RESULTADO](../../RESULTADO.md) de la raíz. El Teorema 2 de ese documento ya cubre todos los espacios de hasta 9 puntos. La Conjetura B de su §8 es falsa con 10 puntos y rectas de 4 puntos ([OBSTRUCCION_DOMINANCIA](../../continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md)).

No hay prueba general.

## 2. Notación

Las rectas tienen tres puntos o más, salvo aviso. $W_c$ es la palabra del centro $c$. Una disposición es un orden de sus bloques. Un *prefijo* es la unión de los primeros bloques. Sus masas son los cortes. Sean $g$ y $f$ centros seguidos, con disposiciones $B$ y $A$. La transición es compatible si cada corte $c$ de $B$ tiene un corte de $A$ en $[c,\,c+a_g]$.

La *restricción* $S|H$ y el Hecho R están en DOS_NUCLEOS, §2. El Hecho R dice: los bloques de $W_c$ cortados con $H$ son los bloques de la palabra de $c$ en $S|H$.

## 3. Lema H′: restricción pesada con orden libre

**Lema H′.** Sea $S=L\cup H$ una partición de los puntos. Supongamos:

1. un entero $N\ge1$ divide el peso de cada punto de $H$;
2. la suma $\Sigma_L$ de los pesos de $L$ es menor que $N$.

Sea $\sigma$ un orden de inserción cualquiera de $S$ con pila anidada. Entonces $S|H$ admite pila anidada con el orden inducido $\sigma_H$.

El Lema H de DOS_NUCLEOS pedía además insertar todo $L$ antes que todo $H$.

*Prueba.* Sea $D_c$ la disposición de $W_c$ en la pila de $S$. Sea $D_c^\circ$ la misma lista sin las letras de $L$ y sin los bloques vacíos. Cada corte $c$ de $D_c$ se escribe $c=c^\circ+\delta$. Aquí $c^\circ$ es la masa pesada del prefijo y $\delta$ su masa liviana. Vale $N\mid c^\circ$ y $0\le\delta<N$. Los valores $c^\circ$ son los cortes de $D_c^\circ$.

Sean $g$ y $f$ centros seguidos en $\sigma$. Sea $c=c^\circ+\delta$ un corte de $D_g$. Existe un corte $c'=c'^\circ+\delta'$ de $D_f$ con $c\le c'\le c+a_g$. Entonces $c'^\circ-c^\circ=(c'-c)+\delta-\delta'$.

- Si $g\in H$: el valor está en $(-N,\,a_g+N)$. Es múltiplo de $N$, igual que $a_g$. Entonces $0\le c'^\circ-c^\circ\le a_g$.
- Si $g\in L$: la letra $g$ no está en $W_g$. Entonces $\delta\le\Sigma_L-a_g$. El valor está en $(-N,\,a_g+\delta]\subset(-N,N)$. Entonces $c'^\circ=c^\circ$.

Sean $h$ y $h'$ centros pesados seguidos en $\sigma_H$. Entre ellos solo hay centros livianos. Encadenamos: el primer paso mueve cada corte pesado entre $0$ y $a_h$. Los pasos siguientes no lo mueven. Entonces cada corte de $D_h^\circ$ tiene un corte de $D_{h'}^\circ$ en $[c^\circ,\,c^\circ+a_h]$.

Por el Hecho R, $D_h^\circ$ es una disposición de la palabra de $h$ en $S|H$ con el orden $\sigma_H$. Las disposiciones $D_h^\circ$ forman una pila anidada de $S|H$. $\square$

**Consecuencia.** Bajo las hipótesis 1 y 2, si $S|H$ no admite pila anidada con ningún orden, $S$ tampoco. Agregar esos puntos livianos no repara un espacio, con ningún orden.

La divisibilidad hace falta. La revisión dio este ejemplo. Rectas $014$, $035$, $125$, $234$. Pesos $4,201,105,203,203,1$. Tomamos $L=\{0,5\}$, con $\Sigma_L=5$. El máximo común divisor de los pesos pesados es $1$. Todos superan $20\,\Sigma_L$. El orden $0,5,3,4,1,2$ admite pila anidada. La restricción a $H=\{1,2,3,4\}$ con el orden $3,4,1,2$ no la admite. El control lo comprueba.

## 4. Lema V: pegado por un punto

**Lema V.** Sean $S_1$ y $S_2$ conjuntos de puntos de $S=S_1\cup S_2$ con $S_1\cap S_2=\{p\}$. Supongamos que toda recta de $S$ está contenida en $S_1$ o en $S_2$. Sea $\sigma_1$ un orden de $S_1$ con pila anidada. Sea $\sigma_2=p,q_1,\dots,q_s$ un orden de $S_2$ con pila anidada, que empieza en $p$. Entonces el orden $\sigma_1,q_1,\dots,q_s$ admite pila anidada en $S$.

Vale con pesos arbitrarios y rectas de cualquier largo. El punto $p$ ocupa cualquier lugar de $\sigma_1$.

*Prueba.* Sea $\sigma_1=p_1,\dots,p_r$, con disposiciones $D_i$. Sean $E_j$ las disposiciones de las palabras de $q_j$ en $S_2$. Vale $E_1=(p)$. Una recta de $S_2$ contiene a lo sumo un punto de $S_1$: el punto $p$. Por el Lema A, el prefijo $\sigma_1$ conserva sus palabras y su pila.

Sea $\rho$ la lista de las letras de $D_r$, bloque por bloque, con $p_r$ al final. Todas las letras de $S_1$ están en $\rho$. Los cortes de $D_r$ son cortes de $\rho$. Escribimos $\rho=\rho_a\cdot p\cdot\rho_b$.

La palabra de $q_j$ en $S$ tiene las letras de $S_1$ y las letras $q_1,\dots,q_{j-1}$. Sus rectas están en $S_2$. Las letras de $S_1\setminus\{p\}$ son sueltas. Las letras $p,q_1,\dots,q_{j-1}$ tienen los bloques de la palabra de $q_j$ en $S_2$. Usamos la disposición $\rho_a\cdot E_j\cdot\rho_b$. Para $j=1$ es $\rho$.

- Transición de $p_r$ a $q_1$. Cada corte de $D_r$ es corte de $\rho$.
- Transición de $q_j$ a $q_{j+1}$, con ventana $a_{q_j}$. Los cortes de $\rho_a$ no cambian. Los cortes dentro de $E_j$ tienen su corte en $E_{j+1}$, por la pila de $S_2$. Los cortes de $\rho_b$ se corren exactamente $a_{q_j}$. $\square$

El Lema U de DOS_NUCLEOS es el análogo sin punto común, con la misma prueba.

**Corolario (árbol de piezas).** Sean $S_1,\dots,S_r$ conjuntos de puntos. Supongamos que cada $S_k$, con $k\ge2$, corta a $S_1\cup\dots\cup S_{k-1}$ en un solo punto $p_k$. Supongamos que toda recta está contenida en una pieza. Si $S_1$ admite pila anidada y cada $S_k$ admite una pila anidada cuyo orden empieza en $p_k$, la unión admite pila anidada.

*Prueba.* Inducción en $k$ con el Lema V. $\square$

El Teorema P8, más abajo, da esa pila para toda pieza de a lo sumo 8 puntos con rectas de tres puntos. Con 9 puntos no hay prueba.

**Aplicación (asistida por cómputo).** Sean $F_1$ y $F_2$ dos planos de Fano con un solo punto común $p$, sin otras rectas de tres puntos. El espacio tiene 13 puntos. Admite pila anidada para todo peso.

*Prueba.* $F_1$ admite pila anidada por la Proposición F del §7. En los 30 rotulados del plano de Fano, cada punto es el primero de algún orden con pila de dominancia. El control lo comprueba en los 210 casos. Entonces $F_2$ admite, para todo peso, una pila anidada cuyo orden empieza en $p$. El Lema V da la pila del pegado. $\square$

El mismo argumento sirve para un árbol de planos de Fano. Ahí cada plano nuevo corta a la unión de los anteriores en un solo punto, y no hay otras rectas de tres puntos. La prueba usa el corolario del árbol de piezas. No usa ningún cómputo con más de 7 puntos. El Teorema P8, más abajo, extiende esta aplicación a piezas de hasta 8 puntos.

### Primer punto libre

**Lema P3 (los tres primeros puntos).** Supongamos rectas de tres puntos. Sea $\sigma=p_1,\dots,p_m$ un orden con pila anidada, con $m\ge4$. Si $\{p_1,p_3,p_4\}$ no es una recta, el orden $p_3,p_1,p_2,p_4,\dots,p_m$ admite pila anidada. Si lo es, la admite el orden $p_3,p_2,p_1,p_4,\dots,p_m$. El orden $p_2,p_1,p_3,\dots,p_m$ la admite siempre.

*Prueba.* Una transición que sale de una palabra con un solo bloque es compatible. Sus cortes son $0$ y el total $T$. La palabra siguiente tiene los cortes $0$ y $T+a_g$. Entonces toda disposición de la palabra del tercer centro es alcanzable, con cualquier orden de los tres primeros puntos. Desde $p_4$ las palabras y sus bloques no cambian. Sea $D_4$ la disposición de la palabra de $p_4$ en la pila dada. Tiene la pareja $\{p_1,p_3\}$ si y solo si $\{p_1,p_3,p_4\}$ es una recta. Basta hallar una disposición $B$ de la palabra del tercer centro compatible con $D_4$. Para el orden $p_2,p_1,p_3$ sirve la disposición original.

Si $p_1,p_2,p_3$ son colineales, $B$ es un solo bloque y sirve. Supongamos que no. La palabra de $p_4$ tiene a lo sumo una pareja.

Caso sin la pareja $\{p_1,p_3\}$. El tercer centro es $p_2$. Su palabra tiene las letras sueltas $p_1$ y $p_3$. La ventana es $a_{p_2}$. Sea $x$ la primera de esas dos letras en $D_4$. Tomamos $B=(x,x')$. Su corte interior es $a_x$. El prefijo de $D_4$ que termina en el bloque de $x$ es $\{x\}$ o $\{x,p_2\}$. Su masa está en $[a_x,\,a_x+a_{p_2}]$.

Caso con la pareja $\{p_1,p_3\}$. El tercer centro es $p_1$. Su palabra tiene las letras sueltas $p_2$ y $p_3$. La ventana es $a_{p_1}$. Si $D_4=(p_2,\{p_1,p_3\})$, tomamos $B=(p_2,p_3)$: el corte $a_{p_2}$ es corte de $D_4$. Si $D_4=(\{p_1,p_3\},p_2)$, tomamos $B=(p_3,p_2)$: el corte $a_{p_1}+a_{p_3}$ está en la ventana de $a_{p_3}$. $\square$

Entonces cada uno de los tres primeros puntos de un orden con pila puede ir primero. Mover al frente un punto del lugar 4 o posterior puede fallar con el resto fijo. Un subagente dio este ejemplo: rectas $013$, $235$, $024$, $145$, pesos $139,103,104,131,106,113$, orden $5,3,2,0,1,4$ y punto $0$.

**Teorema P8 (asistido por cómputo).** Sea $S_2$ un sistema de ternas de a lo sumo 8 puntos, con pesos cualesquiera. Para cada punto $p$, algún orden que empieza en $p$ admite pila anidada.

*Prueba.* El control recorre todos los sistemas de ternas rotulados de 6, 7 y 8 puntos y todos sus puntos. En cada caso halla un orden que empieza en ese punto, con pila de dominancia. Con 6 puntos sirve siempre el orden que empieza en $p$ y sigue por peso. Un sistema de menos de 6 puntos se completa con puntos aislados más pesados. Esos puntos quedan al final de ese orden, y el Lema A da la pila del prefijo. $\square$

**Corolario (árbol de piezas chicas).** Sea $S_1$ un espacio con pila anidada. Sean $S_2,\dots,S_r$ sistemas de ternas de a lo sumo 8 puntos. Supongamos que cada $S_k$ corta a la unión de las piezas anteriores en un solo punto. Supongamos que toda recta de tres puntos o más está en una pieza. Entonces la unión admite pila anidada. La cantidad de puntos no está acotada.

*Prueba.* El corolario del árbol de piezas y el Teorema P8. $\square$

**Con 9 puntos el primer punto no es libre por dominancia.** Sea el sistema de Steiner de 9 puntos con las rectas $013$, $027$, $046$, $058$, $126$, $145$, $178$, $235$, $248$, $347$, $368$, $567$. Ningún orden que empieza en el punto más pesado, el $8$, admite pila de dominancia. Los otros ocho puntos sí pueden ir primeros. El control lo comprueba sobre los 40 320 órdenes. Un subagente halló el ejemplo. No hallamos pesos concretos donde el punto $8$ no pueda ir primero: ver el §10.

### Pegado por una recta

**Lema R.** Sean $S_1$ y $S_2$ conjuntos de puntos de $S=S_1\cup S_2$ con $S_1\cap S_2=\ell$, una recta de tres puntos $u,v,w$. Supongamos que toda recta de $S$ está contenida en $S_1$ o en $S_2$. Sea $\sigma_1$ un orden de $S_1$ con pila anidada que termina en $w$. Sea $\sigma_2$ un orden de $S_2$ con pila anidada que empieza con los tres puntos de $\ell$, y sigue con $q_1,\dots,q_s$. Entonces el orden $\sigma_1,q_1,\dots,q_s$ admite pila anidada en $S$.

*Prueba.* Una recta de $S_2$ con dos puntos de $S_1$ es $\ell$. Por el Lema A, el prefijo $\sigma_1$ conserva su pila. La última disposición de $S_1$ tiene el bloque $\{u,v\}$. La escribimos $X\cdot\{u,v\}\cdot Y$. Sean $\rho_X$ y $\rho_Y$ las letras de $X$ y de $Y$, bloque por bloque. En la palabra de $q_j$ las letras de $S_1\setminus\ell$ son sueltas. Las demás letras tienen los bloques de la palabra de $q_j$ en $S_2$. Sea $E_j$ su disposición en la pila de $S_2$. Usamos $\rho_X\cdot E_j\cdot\rho_Y$.

- Transición de $w$ a $q_1$, con ventana $a_w$. Ninguna recta por $q_1$ tiene dos puntos de $\ell$. Entonces $E_1$ ordena las letras sueltas $u,v,w$. Los cortes de $X$ no cambian. El corte del final de $\{u,v\}$ usa el final de $E_1$, que está $a_w$ más arriba. Los cortes de $Y$ se corren $a_w$.
- Transición de $q_j$ a $q_{j+1}$, con ventana $a_{q_j}$. Los cortes de $\rho_X$ no cambian. Los cortes de $E_j$ tienen su corte en $E_{j+1}$, por la pila de $S_2$. Los cortes de $\rho_Y$ se corren $a_{q_j}$. $\square$

El lema vale igual si $\ell$ tiene más de tres puntos. Ahí $\sigma_2$ empieza con todos los puntos de $\ell$ y el bloque es $\ell\setminus\{w\}$. La revisión lo comprobó con rectas de cuatro puntos.

La segunda hipótesis puede fallar. En el plano de Fano con rectas $012$, $035$, $046$, $136$, $145$, $234$, $256$ y pesos $3,3,10,1,10,2,30$, ningún orden que empieza con la recta $046$ admite pila anidada. El control revisa los 144 órdenes. Un subagente halló el ejemplo y el lema. En sus sorteos la unión siempre tuvo pila: ver el §10.

## 5. Lema W: livianos primero

**Lema W.** Sea $S=L\cup H$ una partición. Sea $\sigma_L$ un orden de $L$ y $\sigma_H=h_1,\dots,h_n$ un orden de $H$. Supongamos:

1. toda recta que toca a $L$ y a $H$ tiene un solo punto en $H$;
2. $a_{h_j}\ge\Sigma_L$ para $1\le j<n$;
3. $S|H$ admite pila anidada con el orden $\sigma_H$;
4. $S|(L\cup\{h_1\})$ admite pila anidada con el orden $\sigma_L,h_1$.

Entonces $S$ admite pila anidada con el orden $\sigma_L,\sigma_H$.

No pide divisibilidad. Admite rectas de cualquier largo. Sin rectas mixtas es una variante del Lema U con hipótesis de pesos.

*Prueba.* El prefijo $\sigma_L,h_1$ tiene pila por la hipótesis 4 y el Lema A. Sea $j\ge2$. Por la hipótesis 1, una recta por $h_j$ está contenida en $H$ o tiene sus demás puntos en $L$. Los bloques de $W_{h_j}$ son los bloques de la palabra de $h_j$ en $S|H$ y bloques de letras livianas. Sea $E_j$ la disposición de la pila de $S|H$. Usamos $E_j$ seguida de los bloques livianos en cualquier orden. Para $j=1$ usamos la disposición de la hipótesis 4. Ahí $E_1$ es vacía y todo corte positivo es liviano.

Transición de $h_j$ a $h_{j+1}$, con ventana $a_{h_j}$. Sea $T(E_j)$ la masa total de $E_j$. Los cortes de $E_j$ tienen su corte en $E_{j+1}$. Un corte liviano vale $T(E_j)+\lambda$ con $0<\lambda\le\Sigma_L$. El corte $T(E_{j+1})=T(E_j)+a_{h_j}$ está en su ventana, por la hipótesis 2. $\square$

Las rectas con dos puntos pesados y uno liviano quedan fuera. Ahí la letra liviana viaja pegada a una pesada y mueve los cortes pesados. El ejemplo que sigue muestra la falla.

**Ejemplo B6.** Puntos $0,\dots,5$ con pesos $1,4,6,4,2,2$. Rectas $135$ y $025$. Tomamos $L=\{0\}$ y $N=2$. La recta $025$ tiene dos puntos pesados.

- $S|H$ admite pila anidada con el orden $1,2,3,4,5$. Una pila: $(1)$, $(1,2)$, $(1,3,2)$, $(2,4,\{1,3\})$.
- $S$ no admite pila anidada con el orden $0,1,2,3,4,5$.
- $S$ admite pila anidada con los órdenes $1,2,3,4,5,0$ y $0,1,2,3,5,4$.

*Prueba de la falla.* La palabra de $4$ tiene las letras sueltas $0,1,2,3$, de masas $1,4,6,4$. La palabra de $5$ tiene los bloques $\{0,2\}$, $\{1,3\}$ y $\{4\}$, de masas $7$, $8$ y $2$. La ventana es $a_4=2$. Un bloque de masa $h$ que empieza en $s$ prohíbe los cortes viejos del intervalo abierto $(s,\,s+h-2)$. Los bloques $\{0,2\}$ y $\{1,3\}$ prohíben intervalos disjuntos de largos $5$ y $6$. Los cortes viejos son sumas parciales de $1,4,6,4$ en algún orden. Un intervalo abierto de largo $5$ o $6$ sin cortes viejos está dentro del tramo de una letra de masa al menos $5$. Solo la letra $2$ sirve, con un tramo de largo $6$. Dos intervalos disjuntos de largos $5$ y $6$ no caben ahí. Ninguna disposición de la palabra de $4$ tiene continuación. $\square$

En $S|H$ la letra $2$ es suelta y prohíbe un intervalo de largo $4$. La letra liviana $0$ lo alarga a $5$. Un subagente halló el ejemplo. El control lo comprueba.

**Lema T (igualdades justas).** Supongamos las hipótesis 1 y 2 del Lema H′. Sean $g$ y $f$ puntos de $H$ seguidos en el orden de $S$. Sean $D_g$ y $D_f$ disposiciones de sus palabras en $S$, y $D_g^\circ$, $D_f^\circ$ sus restricciones a $H$. Supongamos que la transición de $D_g^\circ$ a $D_f^\circ$ es compatible y la de $D_g$ a $D_f$ no. Entonces hay un corte $c^\circ$ de $D_g^\circ$ y un bloque de $D_f^\circ$, que ocupa $[u^\circ,v^\circ)$, con $c^\circ=u^\circ$ o $c^\circ=v^\circ-a_g$.

*Prueba.* Algún corte $c$ de $D_g$ no tiene corte de $D_f$ en $[c,\,c+a_g]$. Sea $\beta$ el bloque de $D_f$ que ocupa $[u,v)$ con $u<c$ y $c+a_g<v$. Su masa supera a $a_g\ge N$. Entonces $\beta$ tiene letras de $H$. Escribimos $c=c^\circ+\delta$, $u=u^\circ+\delta'$ y $v=v^\circ+\delta''$. Las partes livianas $\delta,\delta',\delta''$ están en $[0,N)$. Las partes pesadas y $a_g$ son múltiplos de $N$. De $u<c$ sale $u^\circ-c^\circ<N$, luego $c^\circ\ge u^\circ$. De $c+a_g<v$ sale $c^\circ-(v^\circ-a_g)<N$, luego $c^\circ\le v^\circ-a_g$. La parte pesada de $\beta$ es un bloque de $D_f^\circ$ en $[u^\circ,v^\circ)$. La transición pesada es compatible: $c^\circ$ no está en el intervalo abierto $(u^\circ,\,v^\circ-a_g)$. Queda $c^\circ=u^\circ$ o $c^\circ=v^\circ-a_g$. $\square$

Entre dos centros pesados seguidos, las desigualdades estrictas de la pila pesada sobreviven a las letras livianas. El Ejemplo B6 rompe la igualdad $c^\circ=v^\circ-a_g=4$ de la letra $2$. El Lema H′ y el Lema T se complementan. Las letras livianas no reparan la parte pesada. Entre dos centros pesados seguidos, solo la rompen en los bordes. El Lema T no trata las transiciones con un centro liviano.

## 6. Dominancia con orden libre

Rotulamos los puntos por peso: $0$ es el más liviano. Sea $U_k$ el conjunto de los $k$ puntos más pesados. Escribimos $X\preceq Y$ si $|X\cap U_k|\le|Y\cap U_k|$ para todo $k$. Una transición es *de dominancia* si cada prefijo $P$ de $B$ tiene un prefijo $P''$ de $A$ con
$$P\preceq P''\preceq P\cup\{g\}.$$
Es la definición del §5 de RESULTADO de la raíz, escrita con prefijos. Una pila de dominancia es anidada para todo peso compatible con el orden de los rótulos.

**Lema N (letras congeladas).** Vale $P\preceq P''\preceq P\cup\{g\}$ si y solo si se cumplen dos condiciones.

1. $P$ y $P''$ contienen los mismos puntos de rótulo mayor que $g$.
2. Para todo $k$ con $g\in U_k$: $|P\cap U_k|\le|P''\cap U_k|\le|P\cap U_k|+1$.

*Prueba.* Si $g\notin U_k$, la condición dice $|P\cap U_k|=|P''\cap U_k|$. Esos $U_k$ son los segmentos finales por encima de $g$. La igualdad para todos ellos equivale a tener los mismos puntos por encima de $g$. Si $g\in U_k$, la condición es la 2. $\square$

**Corolario (condición necesaria).** En una pila de dominancia, sean $g$ y $f$ centros seguidos. Sea $\{x,y,f\}$ una recta de tres puntos con $x$ e $y$ anteriores a $f$. Entonces $\min(x,y)\le g$.

*Prueba.* Supongamos $x>g$ e $y>g$. Las letras $x$ e $y$ están en $B$ y forman un bloque de $A$. No comparten bloque en $B$: una recta por $x$, $y$ y $g$ compartiría dos puntos con $\{x,y,f\}$. Algún prefijo $P$ de $B$ contiene una sola de las dos. Por la condición 1, $P''$ también. Pero todo prefijo de $A$ contiene las dos letras o ninguna. Contradicción. $\square$

La condición es vacía en el orden por peso: ahí $g$ es la letra máxima. Es la hipótesis del Lema F′ de DOS_NUCLEOS, pedida a toda pareja. Con orden libre, un punto liviano insertado tarde congela las letras más pesadas en la transición siguiente.

**Lema S (restricción a los más pesados).** Sea $\sigma$ un orden de inserción con pila de dominancia en $S$. Entonces, para todo $k$, el orden inducido en $U_k$ admite pila de dominancia en $S|U_k$.

*Prueba.* Sea $D_c$ la disposición de $W_c$. Sea $D_c^\circ$ la misma lista sin las letras de fuera de $U_k$ y sin los bloques vacíos. Sus prefijos son los conjuntos $P\cap U_k$, con $P$ prefijo de $D_c$. Sean $g$ y $f$ centros seguidos en $\sigma$. Sea $P$ un prefijo de $D_g$ y $P''$ su prefijo de $D_f$. Sea $j\le k$. Vale $U_j\subseteq U_k$. Si $g\in U_j$, el conteo $|P''\cap U_j|$ supera a $|P\cap U_j|$ en $0$ o en $1$. Si $g\notin U_j$, los dos conteos son iguales. Entonces, si $g\notin U_k$, vale $P''\cap U_k=P\cap U_k$. Si $g\in U_k$, vale $P\cap U_k\preceq P''\cap U_k\preceq(P\cap U_k)\cup\{g\}$ dentro de $U_k$.

Sean $h$ y $h'$ centros de $U_k$ seguidos en el orden inducido. Entre ellos solo hay centros de fuera de $U_k$. El primer paso cumple la condición de dominancia con centro $h$. Los pasos siguientes no cambian el prefijo restringido. Por el Hecho R, $D_h^\circ$ es una disposición de la palabra de $h$ en $S|U_k$. $\square$

Es el análogo del Lema H′ para la dominancia. No pide escalas.

**Consecuencia.** Sea $S'$ el sistema $S$ sin su punto más liviano. Todo orden con pila de dominancia en $S$ es un orden con pila de dominancia en $S'$, con el punto más liviano insertado en algún lugar. Es una condición necesaria. No toda inserción sirve. El orden por peso inserta siempre el punto nuevo al frente.

**Pregunta B₃.** ¿Todo sistema de ternas con un orden total de sus puntos admite una pila de dominancia, con orden de inserción libre? Es la Conjetura B de la raíz restringida a rectas de tres puntos. El contraejemplo conocido a B usa rectas de cuatro puntos. El Método 1 del §7 de la raíz responde que sí hasta 9 puntos. Corrección del 20 de diciembre: la respuesta es sí también con 10 puntos. Es la fase 1 de [diez clases](../../avances-2026-11-30/diez-clases/RESULTADO.md), §3.1, del 30 de noviembre; esta nota no la citaba. [B₃ con 10 puntos](B3_DIEZ_PUNTOS.md) lo comprueba con otro método. Los §9 y §10 dan datos hasta 12 puntos. Una respuesta afirmativa daría la Conjetura A para rectas de hasta tres puntos y todo peso.

Agregado del 19 de diciembre. La respuesta es sí en los sistemas de ternas acíclicos: ver [dominancia de un lado](DOMINANCIA_DE_UN_LADO.md), §6, corolarios C y D con dominancia.

## 7. Proposición F: el plano de Fano con todo peso

Sean $x_6$ y $x_7$ los dos puntos más pesados. Sea $\ell$ su recta y $t$ el tercer punto de $\ell$. Sea $Q$ el complemento de $\ell$. Tiene cuatro puntos $q_1,\dots,q_4$, con pesos $a_1\le a_2\le a_3\le a_4$. Ninguna recta tiene tres puntos en $Q$. Cada punto $l$ de $\ell$ está en dos rectas más. Esas rectas parten a $Q$ en dos pares: el emparejamiento $M_l$. Los tres emparejamientos son distintos. Sea $M_0=\{q_1q_2\mid q_3q_4\}$.

**Proposición F.** Nombramos $l_1$ y $l_2$ a los puntos $x_6$ y $x_7$ de modo que $M_{l_2}\ne M_0$. El orden $q_1,q_2,q_3,q_4,l_1,l_2,t$ admite pila anidada.

Ningún prefijo propio del plano es malo. Todo sistema de ternas de 6 puntos tiene pila de dominancia en el orden por peso (§9). Un prefijo de 3 a 5 puntos se completa hasta 6 con puntos aislados más pesados, y el Lema A da su pila. Entonces, si el orden por peso no admite pila, la regla estrella de ULTIMO_PUNTO_LIBRE da el orden $q_1,\dots,q_4,x_6,x_7,t$. La proposición agrega la elección entre los dos puntos más pesados. La elección hace falta en la prueba y en la dominancia. Con pesos al azar, el otro nombre también sirvió en los 9679 casos de la revisión.

*Prueba.* Sean $b_1$ y $b_2$ los pesos de $l_1$ y $l_2$. Los dos son al menos $a_4$. Sean $M_1,M_2,M_3$ los emparejamientos de $l_1,l_2,t$. Sea $T$ la masa de $Q$. Sea $\mu_i$ la menor masa de un par de $M_i$. La mayor es $T-\mu_i$. Dos pares de emparejamientos distintos comparten un solo punto. La diferencia de sus masas es una diferencia de dos pesos de $Q$. Es a lo sumo $a_4$.

*Paso 1.* Las palabras de $q_2,q_3,q_4$ solo tienen letras sueltas. Insertar la letra nueva en cualquier lugar es compatible. Toda permutación de $q_1,q_2,q_3$ es una disposición alcanzable de $W_{q_4}$.

*Paso 2, ventana $a_4$.* Sea $M_1=\{q_4q_\alpha\mid q_\beta q_\gamma\}$. La disposición $(q_\beta q_\gamma)(q_4q_\alpha)$ es compatible con $(q_\beta,q_\gamma,q_\alpha)$: el corte $a_\beta$ usa $a_\beta+a_\gamma$, porque $a_\gamma\le a_4$. La disposición $(q_4q_\alpha)(q_\beta q_\gamma)$ es compatible con $(q_\alpha,q_\beta,q_\gamma)$: los cortes $a_\alpha$ y $a_\alpha+a_\beta$ usan $a_4+a_\alpha$. Entonces el corte interior $c$ de $W_{l_1}$ es la masa de cualquiera de los dos pares de $M_1$, a elección.

*Paso 3, ventana $b_1$.* Usamos $(l_1,X,Y)$ con $\{X,Y\}=M_2$. Sus cortes interiores son $b_1$ y $b_1+m_X$. El corte $T$ usa el total. El corte $c$ usa $b_1+m_X$ si $m_X\le c\le m_X+b_1$. La segunda desigualdad vale siempre, porque $c-m_X\le a_4\le b_1$. Basta $c\ge m_X$.

*Paso 4, ventana $b_2$.* Usamos $(Z,U,V)$ con $Z=\{l_1,l_2\}$ y $\{U,V\}=M_3$. Sus cortes interiores son $b_1+b_2$ y $b_1+b_2+m_U$. El corte $b_1$ usa $b_1+b_2$. El corte $b_1+m_X$ usa $b_1+b_2+m_U$ si $m_U\le m_X\le m_U+b_2$. La segunda desigualdad vale siempre. Basta $m_X\ge m_U$.

*Paso 5, elección.* Tomamos $c=T-\mu_1$ y $m_U=\mu_3$. Vale $\mu_i\le T/2\le T-\mu_j$ para todo $i,j$.

- Si $\mu_1\le\mu_2$: tomamos $m_X=T-\mu_2$. Vale $c\ge m_X$ y $m_X\ge\mu_3$.
- Si $\mu_1>\mu_2$: la masa $a_1+a_2$ es la menor de todos los pares, así que $M_1\ne M_0$. Como $M_2\ne M_0$, resulta $M_3=M_0$ y $\mu_3\le\mu_2$. Tomamos $m_X=\mu_2$. Vale $c\ge T/2\ge m_X$ y $m_X\ge\mu_3$. $\square$

La prueba elige disposiciones según los pesos. El control comprueba algo más fuerte por cómputo exacto: el orden de la proposición admite pila de dominancia en los 30 rotulados del plano. El Teorema 2 de la raíz ya daba la existencia de alguna pila. Lo nuevo es el orden explícito y la prueba a mano.

## 8. La reparación local falla con 10 puntos

Sea $k$ el tamaño del primer prefijo malo del orden por peso. Sea $t$ el punto de la regla estrella. La *reparación final* inserta $t$ al final: es la regla estrella. La *reparación local* inserta $t$ justo después del prefijo y sigue por peso. La reparación local es el caso de un punto de la primera familia de DOS_NUCLEOS, §9.

**Ejemplo de 10 puntos.** Ternas $016$, $078$, $147$, $158$, $237$, $268$, $348$, $359$, $469$, $567$. Pesos $6,8,9,10,11,12,13,14,20,21$.

- El primer prefijo malo tiene 9 puntos. La regla estrella elige $t=0$, por la recta $078$.
- El orden local $1,\dots,8,0,9$ no admite pila anidada.
- El orden final $1,\dots,9,0$ sí. Los últimos puntos válidos son los puntos $0$ a $8$.
- Lo mismo pasa con los pesos $3,4,4,5,5,6,6,6,10,10$.

El orden local viola la condición necesaria del §6. El punto $9$ cierra las rectas $359$ y $469$. Sus parejas $\{3,5\}$ y $\{4,6\}$ son más pesadas que el centro anterior $t=0$. Por eso ese orden no admite pila de dominancia. La falla con estos pesos la da el cómputo. Un subagente halló el ejemplo por búsqueda dirigida. El control lo comprueba.

**El ejemplo de 14 puntos.** El ejemplo de DOS_NUCLEOS tiene dos planos de Fano disjuntos, con pesos $4,\dots,10$ y $200,\dots,500$. Ningún último punto sirve (Proposición N). La reparación local del primer prefijo malo tampoco sirve: deja el plano pesado en su orden por peso, sin pila (Lema H). Sirven estos dos órdenes.

- Reparar cada plano con la regla estrella y concatenar los dos órdenes. Mueve dos puntos. Es el orden de DOS_NUCLEOS, §5, por el Lema U. No es nuevo.
- Mover un solo punto hacia adelante. Sea $h$ el punto de peso $450$. El orden es: los seis puntos más livianos, después $h$, después el punto de peso $10$, después el resto del plano pesado por peso. Es nuevo.

*Prueba del segundo orden.* Sea $S_1$ el plano liviano más el punto $h$, sin rectas por $h$. El orden que termina en $h$ y en el punto de peso $10$ admite pila anidada en $S_1$. El plano pesado admite pila anidada con el orden que empieza en $h$ y sigue por peso. Las dos piezas comparten solo a $h$. El Lema V da la pila. El control comprueba las dos piezas, de 8 y 7 puntos. $\square$

La ventana $a_h=450$ cubre todos los cortes livianos. La revisión independiente halló este orden. Las dos reglas del comienzo de esta sección no son generales: la final falla con 14 puntos y la local con 10. Un solo punto movido a algún lugar alcanza en dos casos comprobados: los sistemas de ternas rotulados de hasta 9 puntos, por dominancia (§9), y este ejemplo de 14 puntos. Alcanzó también en los sorteos del §10, que son exploración sin control.

## 9. Cómputo

El [control](control_pegados.py) usa a lo sumo 12 puntos. Su [registro](control_pegados.log) da estas cifras.

- Lema H′. 400 órdenes al azar con pila, con livianos y pesados intercalados. La restricción pesada tiene pila en los 400.
- Lema V. 400 pegados de dos sistemas al azar de 3 a 6 puntos. Todos tienen pila con el orden del lema. Ninguna pieza quedó sin orden que empiece en el punto de pegado.
- Lema W. 300 espacios que cumplen las hipótesis, 292 con rectas mixtas. Todos tienen pila.
- Lema N. 4000 órdenes al azar en sistemas de 5 a 8 puntos. Los 1743 con pila de dominancia cumplen la condición necesaria. Dan pila real con 5229 vectores de pesos al azar.
- Lema S. Las 5143 restricciones de esos 1743 órdenes a los $k$ puntos más pesados tienen pila de dominancia.
- Proposición F. La regla da pila de dominancia en los 30 rotulados. El orden por peso la da en 22. La regla con los dos puntos pesados al revés la da en 10. Con 3000 vectores de pesos al azar la regla da pila real.
- Ejemplo de 10 puntos del §8, con los dos vectores de pesos.
- Ejemplo B6 del §5. El control comprueba las cuatro afirmaciones. Cuenta 566 órdenes con pila entre los 720.
- Primer punto libre en el plano de Fano. En los 210 pares de rotulado y punto hay un orden con pila de dominancia que empieza en ese punto.
- Ejemplo de 14 puntos del §8. El control comprueba las piezas de 7 y 8 puntos de los dos órdenes. Comprueba además el prefijo de 12 puntos del segundo orden.
- Ejemplo sin divisibilidad del §3, con su máximo común divisor.
- Teorema P8. Con 8 puntos hay 1 852 616 pares de sistema y primer punto. El orden por peso después del primer punto sirve en 1 850 564. Un último punto libre sirve en 2 050 más. Los 2 restantes tienen otro orden. Con 7 puntos: 39 026, 144 y 2. Con 6 puntos sirve siempre el orden por peso.
- Sistema de Steiner de 9 puntos del §4. Ninguno de los 40 320 órdenes que empiezan en el punto 8 tiene pila de dominancia.
- Lema P3 en 400 órdenes al azar con pila: sirve el orden que indica el lema. Lema R en 300 pegados al azar. El ejemplo del plano de Fano del Lema R.
- Todos los sistemas de ternas rotulados. Con 6 puntos: 271, todos con pila de dominancia en el orden por peso. Con 7 puntos: 5596; 5582 en el orden por peso y 14 con un último punto. Con 8 puntos: 231 577; 231 480 y 97. Ninguno queda sin pila de dominancia.

El control usa solo rectas de tres puntos. La revisión comprobó los lemas H′, V y W también con rectas de cuatro puntos. Ninguna parte del control comprueba el Lema T.

El [segundo programa](control_dominancia_ternas.py) recorre los 21 286 940 sistemas de ternas rotulados de 9 puntos. Su [registro](control_dominancia_ternas_9.log) da: 21 274 289 con pila de dominancia en el orden por peso, 12 564 con un último punto y 87 con un punto movido a otro lugar. Ninguno queda sin pila de dominancia. Tardó 529 segundos.

Estos recorridos son una comprobación cruzada del Método 1 de la raíz para rectas de tres puntos, con otro programa. Agregan un dato: un solo punto movido alcanza hasta 9 puntos. En 87 sistemas de 9 puntos, ese punto no va al final. Agregado del 20 de diciembre: alcanza también en los 4 392 750 641 sistemas de 10 puntos. En 797, ese punto no va al final ([B₃ con 10 puntos](B3_DIEZ_PUNTOS.md), Proposición U10).

**Agregado del 19 de diciembre de 2026.** Un [tercer programa](control_b3_sts13.py), con su [registro](control_b3_sts13.log), trata dos rotulados del sistema de Steiner cíclico de 13 puntos.

- Rotulado 1. Sale de un registro del 28 de noviembre, `cono_azar_sts13_2.json`, de la [segunda nota de rectas de tres puntos](../../avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §14.3. Ahí la regla R1 no tuvo certificado de una hoja con ningún primer centro. En el lenguaje de esta nota: ningún último punto da pila de dominancia en el orden por peso. El control lo confirma con búsqueda exacta. No es un efecto del tope de nodos de noviembre. Con un punto movido a otro lugar hay 10 órdenes con pila de dominancia. En 8 de ellos el punto de rótulo 8 va en algún lugar antes del 7.
- Rotulado 2. Lo halló una búsqueda local sobre los rotulados, sin control. Ningún último punto da pila de dominancia. Ninguno de los 144 órdenes con un solo punto movido la da. El orden $1\,2\,3\,4\,5\,6\,7\,9\,10\,11\,12\,8\,0$, con dos puntos movidos, sí la da.

Lectura. Un solo punto movido alcanza hasta 9 puntos y no alcanza con 13. Desde el 20 de diciembre alcanza hasta 10 puntos. La Pregunta B₃ sigue en pie en los dos rotulados. En los dos, los trece últimos puntos dan pila de un lado: con pesos casi iguales el orden por peso sirve. Son dos ejemplos. No deciden B₃.

El revisor de la tercera ronda de la [revisión de la dominancia de un lado](REVISION_DOMINANCIA_DE_UN_LADO.md) repitió el rotulado 1 con programa propio. El autor corrió ese mismo programa sobre el rotulado 2. Las respuestas coinciden.

## 10. Exploración sin control

- Primer y último punto prescritos. En 1200 sistemas de 6 a 8 puntos con pesos al azar, todo par (primero, último) tuvo un orden con pila. Un prefijo prescrito de dos puntos sirvió en 7200 casos. Un sufijo prescrito de dos puntos falló en 443 de 3600 casos de 7 puntos.
- Pregunta B₃ con 9 a 12 puntos. 400 sistemas al azar por tamaño. Con 9 puntos: 354 con pila de dominancia en el orden por peso, 44 con un último punto y 2 con un punto movido a otro lugar. Con 10: 397 y 3. Con 11: 388 y 12. Con 12: 391 y 9. Ninguno quedó sin pila de dominancia.
- Sistemas densos. Tomamos el sistema de Steiner cíclico de 13 puntos sin 1, 2 o 3 puntos, con 4000 rótulos al azar por tamaño. Con 12 puntos: 3846 con pila de dominancia en el orden por peso y 154 con un último punto. Con 11: 3979 y 21. Con 10: 3996 y 4. Ninguno quedó sin pila de dominancia.
- Primer punto libre con pesos. Un subagente sorteó 1 923 999 sistemas de 6 a 9 puntos. En los 14 623 164 pares de sistema y punto hubo un orden con pila que empieza en ese punto. En el sistema de Steiner del §4 probó 3 337 734 vectores de pesos compatibles con los cinco rótulos malos. Siempre hubo un orden con el punto 8 primero.
- Pegado por una recta. El mismo subagente sorteó 115 319 pares de piezas de 5 a 7 puntos con una recta común. La regla del Lema R sirvió en 115 308. En los otros 11 sirvió con los papeles cambiados. Ninguna unión quedó sin pila. Probó además dos planos de Fano con una recta común y pesos donde fallan las hipótesis: los 6 casos tuvieron pila con el orden del lema.
- Reparaciones. La búsqueda dirigida del subagente cubrió unos 3700 espacios de hasta 12 puntos. Halló 127 fallas de la reparación local y ninguna de la final.
- Rectas mixtas con escalas separadas. Otro subagente sorteó espacios de hasta 11 puntos con livianos primero. La pila pesada no se extendió en 25 de 17 931 casos con rectas de dos puntos pesados. Todos tuvieron pila con otro orden de los puntos pesados. Ningún espacio quedó sin pila en todos los órdenes: 197 559 casos exhaustivos de 6 puntos y 14 846 sorteados de hasta 10 puntos.

## 11. Lectura

- La dificultad de los pesos se separa en dos. Con escalas separadas, el Lema H′ obliga a resolver la parte pesada sola. Los lemas U, V y W arman pilas por piezas.
- Mover un punto al final no es general. Mover un punto a algún lugar alcanza en los sistemas de ternas rotulados de hasta 9 puntos y en el ejemplo de 14 puntos. Alcanza también con 10 puntos (agregado del 20 de diciembre). No alcanza en un rotulado del sistema de Steiner de 13 puntos: ahí hacen falta dos (agregado del 19 de diciembre, §9). La Pregunta B₃ queda como blanco combinatorio: no usa pesos.
- Con rectas mixtas de dos puntos pesados hay que elegir el orden pesado según la parte liviana. El Lema T dice dónde mirar: los cortes pesados justos en el borde de un bloque.
- El pegado por un punto reduce el problema a espacios sin punto de corte, si el primer punto es libre. Con pesos, esa libertad está abierta desde 9 puntos.
- Un intento de prueba de B₃ debe elegir el orden de inserción. La condición necesaria del §6 limita los puntos livianos insertados tarde.
- Cómputo que decide Alan. El recorrido de todos los sistemas de ternas rotulados de 10 puntos pide horas de procesador. El ejemplo de 14 puntos no tiene comprobación directa por cómputo. Su pila está probada por piezas en el §8.

La revisión independiente está en [REVISION_PEGADOS_Y_DOMINANCIA](REVISION_PEGADOS_Y_DOMINANCIA.md).
