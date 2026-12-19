# Dos núcleos: la Conjetura P falla con 14 puntos

14 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resumen

Usamos el marco de [ULTIMO_PUNTO_LIBRE](ULTIMO_PUNTO_LIBRE.md), §2.

**Probado a mano.**

- Lema H. Un espacio pesado sin pila sigue sin pila si antes se insertan puntos mucho más livianos.
- Proposición N. Dos espacios malos a escalas separadas no dejan ningún último punto válido.
- Corolario K. Mover $k$ puntos al final tampoco alcanza. Fallan $k+1$ espacios malos.
- Lema U. La unión disjunta de dos espacios con pila anidada tiene pila anidada. El orden es libre.
- Lema G. Con pesos lacunares, el orden por peso tiene pila anidada.
- Lema F′. Con orden libre y a lo sumo una pareja nueva, toda disposición anterior tiene continuación. Pide una condición de pesos.
- Corolario D. Todo sistema de ternas acíclico admite pila anidada, con pesos arbitrarios.

**Asistido por cómputo.** Las conjeturas P y P\* de ULTIMO_PUNTO_LIBRE son falsas con 14 puntos. La prueba aplica la Proposición N a un espacio malo de 7 puntos. El [control](control_dos_nucleos.py) comprueba que ese espacio es malo. El ejemplo conexo usa otro espacio malo de 7 puntos, también comprobado por el control.

**Comprobado en ejemplos.** El control prueba los lemas H, U, G y F′ en muestras de hasta 12 puntos.

**No comprobado por cómputo.** El ejemplo de 14 puntos. El relevo fija un tope de 12 puntos para el cómputo.

Estos resultados no contradicen la conjetura de Stanley. El ejemplo de 14 puntos tiene pila anidada con otro orden (§5). No hay prueba general.

Las pruebas usan el Lema A y el Lema Z de ULTIMO_PUNTO_LIBRE. El Lema A dice: las palabras y las transiciones de un prefijo del orden solo dependen de ese prefijo. El Lema Z es el criterio de zonas.

## 2. Definiciones

Un espacio con pesos $a_0\le\dots\le a_{m-1}$ es *malo* si el orden de inserción $0,1,\dots,m-1$ no admite pila anidada. Es el orden por peso con el punto más pesado al final.

Sea $S$ un espacio y sea $H$ un conjunto de puntos. La *restricción* $S|H$ tiene los puntos de $H$ con sus pesos. Sus rectas son los conjuntos $R\cap H$ con tres puntos o más, para cada recta $R$ de $S$. Un orden de inserción de $S$ induce un orden en $H$.

**Hecho R.** Sea $c$ un punto de $H$. Sea $W_c$ su palabra en $S$. Sea $W_c^\circ$ su palabra en $S|H$ con el orden inducido. Quitamos de cada bloque de $W_c$ las letras fuera de $H$ y descartamos los bloques vacíos. Quedan exactamente los bloques de $W_c^\circ$.

*Prueba.* Las letras de $W_c^\circ$ son las letras de $W_c$ que están en $H$. Sea $h$ una de ellas. Sea $R$ la recta de $S$ por $c$ y $h$, si existe. El bloque de $h$ en $W_c$ es el conjunto de letras de $R$, o es $\{h\}$ si no hay recta. Si $R\cap H$ tiene tres puntos o más, es una recta de $S|H$ por $c$. El bloque de $h$ en $W_c^\circ$ es entonces el conjunto de letras de $R\cap H$. En otro caso, ninguna recta de $S|H$ contiene a $c$ y a $h$: una recta así vendría de una recta de $S$ por $c$ y $h$, que solo puede ser $R$. Entonces el bloque de $h$ en $W_c^\circ$ es $\{h\}$, y la parte en $H$ del bloque de $W_c$ también es $\{h\}$. En todos los casos coinciden. $\square$

## 3. Lema H: puntos livianos

**Lema H.** Sea $S$ un espacio con un orden de inserción. Sea $L\cup H$ una partición de sus puntos. Supongamos tres cosas.

1. El orden inserta todos los puntos de $L$ antes que los puntos de $H$.
2. Un entero $N$ divide a todos los pesos de $H$.
3. La suma de los pesos de $L$ es menor que $N$.

Si el orden de $S$ admite pila anidada, el orden inducido en $S|H$ también.

El lema admite rectas con puntos de $L$ y de $H$. Admite rectas de cualquier largo.

*Prueba.* Tomamos una pila anidada de $S$. Sea $D_c$ su disposición para cada centro $c$ de $H$. Quitamos de $D_c$ las letras de $L$ y conservamos el orden de los bloques. Por el Hecho R, resulta una disposición $D_c^\circ$ de $W_c^\circ$.

Sean $g$ y $f$ centros seguidos de $H$, con $g$ antes. Por la hipótesis 1 también son seguidos en $S$. La ventana es $a_g$ en los dos espacios. Supongamos que la transición de $D_g^\circ$ a $D_f^\circ$ no es compatible. Por el Lema Z, un corte $c^\circ$ de $D_g^\circ$ cae en la zona de un bloque $\beta^\circ$ de $D_f^\circ$. Ese bloque ocupa $[u^\circ,v^\circ)$ y vale $u^\circ<c^\circ<v^\circ-a_g$. Los números $c^\circ$, $u^\circ$, $v^\circ$ y $a_g$ son sumas de pesos de $H$. Por la hipótesis 2 son múltiplos de $N$. Entonces
$$c^\circ-u^\circ\ge N,\qquad v^\circ-a_g-c^\circ\ge N.$$

Pasamos a $S$. Vale $c^\circ>0$, porque $u^\circ\ge0$. El corte $c^\circ$ es la masa de los primeros $j$ bloques de $D_g^\circ$, con $j\ge1$. El bloque número $j$ es parte de un bloque de $D_g$. Sea $c$ el corte de $D_g$ al final de ese bloque. Vale $c=c^\circ+\delta$. Aquí $\delta$ es la masa de las letras de $L$ anteriores a ese corte.

Sea $\beta$ el bloque de $D_f$ que contiene a $\beta^\circ$. Ocupa $[u,v)$, con $u=u^\circ+\delta'$ y $v=v^\circ+\delta''$. Aquí $\delta'$ es la masa de las letras de $L$ anteriores a $\beta$. El número $\delta''$ suma a $\delta'$ las letras de $L$ dentro de $\beta$. Por la hipótesis 3, los números $\delta$, $\delta'$ y $\delta''$ están en $[0,N)$. Entonces
$$c-u\ \ge\ N+\delta-\delta'\ >\ 0,\qquad (v-a_g)-c\ \ge\ N+\delta''-\delta\ >\ 0.$$

El corte $c$ de $D_g$ cae en la zona $(u,\,v-a_g)$ de $\beta$. Por el Lema Z, la transición de $D_g$ a $D_f$ no es compatible. Contradicción. Luego las disposiciones $D_c^\circ$ forman una pila anidada de $S|H$. $\square$

## 4. Proposición N: dos núcleos

**Proposición N.** Sean $(S_1,a)$ y $(S_2,b)$ espacios malos con puntos disjuntos. Sea $N$ un entero mayor que la suma de los pesos $a$. Sea $S$ la unión: sus rectas son las de $S_1$ y las de $S_2$. Los puntos de $S_1$ conservan sus pesos $a$. Los puntos de $S_2$ reciben los pesos $N\,b$. Rotulamos primero los puntos de $S_1$ y después los de $S_2$, cada grupo en su orden. Entonces ningún punto de $S$ sirve como último punto: para todo $f$, el orden por peso con último punto $f$ no admite pila anidada.

*Prueba.* Los rótulos respetan el peso: todo peso de $S_1$ es menor que $N$, y todo peso de $S_2$ es al menos $N$. Sea $m_1$ la cantidad de puntos de $S_1$.

*Caso $f\in S_2$.* Los primeros $m_1$ puntos del orden son los de $S_1$, en su orden por peso. Por el Lema A, sus palabras y sus transiciones son las de $S_1$. El espacio $S_1$ es malo. Luego el orden no admite pila anidada.

*Caso $f\in S_1$.* Sea $S'$ la restricción de $S$ a los puntos distintos de $f$. El orden empieza con todos los puntos de $S'$. Por el Lema A, basta ver que ese orden de $S'$ no admite pila anidada. Aplicamos el Lema H a $S'$ con $L=S_1\setminus\{f\}$ y $H=S_2$. Las tres hipótesis valen. La restricción $S'|H$ es $S_2$ con los pesos $N\,b$. El orden inducido es su orden por peso. Multiplicar todos los pesos por $N$ no cambia la compatibilidad. Entonces $(S_2,N\,b)$ es malo, porque $(S_2,b)$ lo es. Por el Lema H, el orden de $S'$ no admite pila anidada. $\square$

**Ejemplo de 14 puntos.** Sea $T_2$ el plano de Fano con las rectas $014$, $023$, $056$, $125$, $136$, $246$ y $345$. Con los pesos $w=(4,5,6,7,8,9,10)$ es malo. El control lo comprueba. Tomamos $S_1=S_2=T_2$, $a=b=w$ y $N=50$. La suma de $w$ es 49. La unión tiene 14 puntos y 14 rectas de tres puntos. Sus pesos son distintos: $4,\dots,10$ y $200,250,\dots,500$. Por la Proposición N no tiene último punto válido.

**Consecuencia.** La Conjetura P de ULTIMO_PUNTO_LIBRE es falsa con 14 puntos. La Conjetura P\* implica P. También es falsa. La prueba es la Proposición N más un cómputo de 7 puntos: $T_2$ con los pesos $w$ es malo.

**Corolario K.** Sea $k\ge1$. Existe un espacio con pesos, de $7(k+1)$ puntos y rectas de tres puntos, con esta propiedad. Sea $F$ un conjunto de $k$ puntos. Insertamos por peso los puntos fuera de $F$. Después insertamos los puntos de $F$ en cualquier orden. Ese orden no admite pila anidada.

*Prueba.* Tomamos $k+1$ copias disjuntas $C_0,\dots,C_k$ de $T_2$, sin rectas entre copias. La copia $C_i$ lleva los pesos $N_i\,w$. Elegimos $N_0=1$. Elegimos cada entero $N_i$ mayor que la suma de los pesos de las copias anteriores. Sea $F$ un conjunto de $k$ puntos. Alguna copia $C_j$ no tiene puntos de $F$. Sea $S'$ el espacio de los puntos fuera de $F$ con peso a lo sumo el máximo de $C_j$. El orden empieza con los puntos de $S'$, por peso. Aplicamos el Lema H a $S'$, con $H=C_j$ y $N=N_j$. El conjunto $L$ tiene puntos de copias anteriores. Su suma es menor que $N_j$. La restricción $S'|H$ es $C_j$, que es malo. Luego el orden de $S'$ no admite pila anidada. Por el Lema A, el orden completo tampoco. $\square$

**Observación (ejemplo conexo).** El Lema H admite rectas entre $L$ y $H$. Sea $V$ el plano de Fano sin una recta: $T_2$ sin la recta $023$. Con los mismos pesos $w$ es malo. El control lo comprueba. Los puntos 0 y 2 no son colineales en $V$. Tomamos $S_1=V$ con pesos $w$ y $S_2=T_2$ con pesos $50\,w$. Agregamos una recta con los puntos 0 y 2 de $S_1$ y un punto $h$ de $S_2$. Dos rectas siguen compartiendo a lo sumo un punto. El espacio es conexo: toda pareja de puntos se une por una cadena de rectas. La prueba de la Proposición N vale igual. El prefijo $S_1$ no cambia. La restricción a $S_2$ no cambia, porque la recta nueva tiene un solo punto en $S_2$. Luego pedir espacios conexos no salva la Conjetura P.

## 5. Lema U: unión disjunta con orden libre

**Lema U.** Sean $S_1$ y $S_2$ espacios con puntos disjuntos. Sea $S$ la unión: sus rectas son las de $S_1$ y las de $S_2$. Supongamos que $S_1$ admite pila anidada con el orden $\sigma_1$, y $S_2$ con el orden $\sigma_2$. Entonces $S$ admite pila anidada con el orden $\sigma_1$ seguido de $\sigma_2$.

El lema vale para pesos arbitrarios y rectas de cualquier largo. No pide orden por peso.

*Prueba.* Sea $\sigma_1=p_1,\dots,p_r$, con disposiciones $D_2,\dots,D_r$. Sea $\sigma_2=q_1,\dots,q_s$, con disposiciones $E_2,\dots,E_s$. Sean $D_1$ y $E_1$ disposiciones vacías. Por el Lema A, las palabras de $p_1,\dots,p_r$ en $S$ son las de $S_1$. Conservamos $D_2,\dots,D_r$.

Ninguna recta de $S$ tiene puntos de $S_1$ y de $S_2$. Por eso la palabra de $q_j$ en $S$ tiene los bloques de su palabra en $S_2$ y cada punto de $S_1$ como bloque suelto. Sea $\rho$ esta lista de bloques sueltos: las letras de $D_r$ en el orden de sus bloques, y al final $p_r$. Las letras de un mismo bloque van en cualquier orden. Si $r=1$, la lista $\rho$ es $p_1$. Sea $F_j$ la disposición $E_j$ seguida de $\rho$.

*Transición de $p_r$ a $q_1$.* Todo corte de $D_r$ es un corte de $F_1=\rho$. Un corte está en su propia ventana.

*Transición de $q_j$ a $q_{j+1}$.* La ventana es $a_{q_j}$. Sea $T_j$ la masa de $E_j$. Vale $T_{j+1}=T_j+a_{q_j}$. Un corte de $F_j$ es de dos tipos. Primer tipo: un corte $c$ de $E_j$. La disposición $E_{j+1}$ tiene un corte en $[c,\,c+a_{q_j}]$, porque la pila de $S_2$ es anidada. Para $j=1$ el único corte es $0$. Segundo tipo: $T_j+s$, con $s$ un corte de $\rho$. Entonces $T_{j+1}+s$ es un corte de $F_{j+1}$. Es igual a $T_j+s+a_{q_j}$ y está en la ventana. $\square$

**El ejemplo de 14 puntos tiene pila anidada.** El espacio $T_2$ con los pesos $w$ tiene últimos puntos válidos: los puntos 0 a 5. El control lo comprueba. Sea $\sigma$ el orden por peso con uno de ellos al final. Por el Lema U, el ejemplo de 14 puntos admite pila anidada con el orden $\sigma$ en $S_1$ seguido de $\sigma$ en $S_2$. Ese orden repara cada núcleo en su lugar. No es un orden por peso con un último punto.

## 6. Lema G: pesos lacunares

**Lema G.** Supongamos rectas de tres puntos y pesos $a_0\le\dots\le a_{m-1}$. Supongamos $a_x+a_y\le a_{f-1}$ para toda terna $\{x,y,f\}$ con $x<y<f-1$. Entonces el orden por peso $0,1,\dots,m-1$ admite pila anidada. En cada palabra va primero el bloque de la letra de mayor índice. Los demás bloques van en cualquier orden.

La hipótesis vale si $a_c\ge a_{c-1}+a_{c-2}$ para todo $c\ge2$.

*Prueba.* Sean $g=f-1$ y $f$ centros seguidos, con $g\ge1$. Sea $B$ una disposición de $W_g$ cuyo primer bloque contiene a la letra $g-1$. Sea $A$ una disposición de $W_f$ cuyo primer bloque contiene a la letra $g$. Usamos el Lema Z. Una letra suelta no tiene zona, porque su peso es a lo sumo $a_g$. Una pareja $\{x,y\}$ sin $g$ cumple $x<y<f-1$. Su zona tiene largo $a_x+a_y-a_g\le0$. Es vacía. Queda la pareja $\{z,g\}$, si existe. Es el primer bloque de $A$. Su zona es $(0,a_z)$. El primer bloque de $B$ ocupa $[0,\mu)$ y contiene a la letra $g-1$. Vale $\mu\ge a_{g-1}\ge a_z$. Ningún corte de $B$ cae en $(0,a_z)$. La transición es compatible. $\square$

## 7. Lema F′: orden libre y a lo sumo una pareja

El Lema F de ULTIMO_PUNTO_LIBRE pide que $a_g$ sea el peso máximo. Aquí el orden es libre.

**Lema F′.** Supongamos rectas de tres puntos. Sean $g$ y $f$ centros seguidos de un orden de inserción cualquiera, con $g$ antes. Supongamos que $W_f$ tiene a lo sumo una pareja. Si tiene una pareja $\pi$, supongamos además una de estas dos cosas: $g$ está en $\pi$, o alguna letra de $\pi$ pesa a lo sumo $a_g$. Entonces toda disposición $B$ de $W_g$ tiene una disposición $A$ de $W_f$ compatible.

*Prueba.* Fijamos un orden de las letras dentro de cada bloque de $B$. Lo elegimos en cada caso. Cada letra $z$ de $B$ ocupa entonces un intervalo $[p_z,\,p_z+a_z)$ dentro de su bloque. Usamos el Lema Z: basta dar un anfitrión a cada zona no vacía de $A$. La letra suelta $g$ no tiene zona.

*Paso S.* Sea $z$ una letra suelta de $A$, distinta de $g$, que ocupa $[u,\,u+a_z)$ con $p_z\le u\le p_z+a_g$. Su zona es $(u,\,u+a_z-a_g)$. Está dentro de $[p_z,\,p_z+a_z]$. Luego el bloque de $z$ en $B$ es su anfitrión.

*Caso 0: $W_f$ no tiene parejas.* $A$ tiene las letras de $B$ en su orden y después $g$. Cada letra queda en su lugar. Vale el Paso S con $u=p_z$.

*Caso 1: $\pi=\{z,g\}$.* $A$ tiene las letras de $B$ en su orden, con $g$ justo después de $z$. El bloque $\pi$ ocupa $[p_z,\,p_z+a_z+a_g)$. Su zona es $(p_z,\,p_z+a_z)$. Su anfitrión es el bloque de $z$ en $B$. Las letras anteriores a $z$ quedan en su lugar. Las posteriores corren $a_g$. Vale el Paso S.

*Caso 2: $\pi=\{x,y\}$ sin $g$, con $a_y\le a_g$.* Las letras $x$ e $y$ están en bloques distintos de $B$. Si no, la recta por $g$ y la recta por $f$ compartirían dos puntos. Sea $M$ la lista de letras de los bloques que están entre esos dos bloques.

*Caso 2a: el bloque de $x$ está antes.* Ponemos $x$ al final de su bloque e $y$ al comienzo del suyo. $A$ repite las letras de $B$ con un cambio: $y$ va justo después de $x$. La letra $g$ va al final. La pareja ocupa $[p_x,\,p_x+a_x+a_y)$. Su zona es $(p_x,\,p_x+a_x+a_y-a_g)$. Está dentro de $[p_x,\,p_x+a_x]$, porque $a_y\le a_g$. Su anfitrión es el bloque de $x$. Las letras de $M$ corren $a_y$, que es a lo sumo $a_g$. Las demás letras quedan en su lugar. Vale el Paso S.

*Caso 2b: el bloque de $y$ está antes.* Ponemos $y$ al final de su bloque y $x$ al comienzo del suyo. $A$ repite las letras de $B$ con dos cambios. La letra $g$ ocupa el lugar de $y$. La letra $y$ va justo antes de $x$. Las letras de $M$ corren $a_g-a_y$, que está en $[0,a_g]$. La pareja empieza en $p_x+a_g-a_y$ y termina en $p_x+a_g+a_x$. Su zona es $(p_x+a_g-a_y,\,p_x+a_x)$. Está dentro de $[p_x,\,p_x+a_x]$. Su anfitrión es el bloque de $x$. Las letras posteriores a $x$ corren $a_g$. Las anteriores a $y$ quedan en su lugar. Vale el Paso S. $\square$

**La condición de pesos hace falta.** Sean 4 puntos con la terna $013$ y pesos $5,5,1,1$. El orden $0,1,2,3$ no admite pila anidada. El centro anterior a 3 es el punto 2. Pesa menos que las dos letras de la pareja $\{0,1\}$ y no está en ella. El orden $2,0,1,3$ sí admite pila anidada. El control comprueba los dos hechos.

Un punto *cierra* una terna si es el último de sus tres puntos en el orden de inserción. Las parejas de $W_f$ son las ternas que $f$ cierra, sin $f$.

**Corolario C (orden de cierre simple).** Sea $p_1,\dots,p_m$ un orden de inserción de un espacio con rectas de tres puntos. Supongamos que cada punto cierra a lo sumo una terna. Supongamos además: si $p_i$ cierra la terna $\{x,y,p_i\}$, entonces $p_{i-1}$ es $x$ o $y$, o pesa al menos $\min(a_x,a_y)$. Entonces el orden admite pila anidada.

*Prueba.* La palabra de $p_i$ tiene a lo sumo una pareja. Por el Lema F′, toda disposición de la palabra de $p_{i-1}$ tiene continuación, para $i\ge3$. La palabra de $p_2$ tiene una letra. Inducción en $i$. $\square$

En el orden por peso, el Lema F′ da el Lema F y su Consecuencia.

Un sistema de ternas es *acíclico* si su grafo de incidencia no tiene ciclos. Los vértices de ese grafo son los puntos y las ternas. Una arista une cada terna con cada uno de sus puntos.

**Corolario D (sistemas acíclicos).** Todo sistema de ternas acíclico admite pila anidada, con pesos arbitrarios.

*Prueba.* Construimos un orden de cierre simple. Insertamos un punto cualquiera. Después repetimos dos pasos. Paso 1: si una terna $t=\{x,y,z\}$ tiene exactamente un punto insertado $x$, insertamos $y$ y enseguida $z$. Paso 2: si ninguna terna cumple eso y quedan puntos, insertamos un punto cualquiera.

Entre pasos, cada terna tiene 0, 1 o 3 puntos insertados. Lo probamos junto con otro hecho: los puntos insertados de una componente incompleta están unidos por ternas con sus tres puntos insertados. El Paso 2 solo ocurre cuando toda terna tiene 0 o 3 puntos insertados. Entonces empieza una componente nueva y los dos hechos siguen valiendo.

Miramos el Paso 1. Sea $t'$ otra terna por $y$. Supongamos que $t'$ tiene un punto insertado $u$. Vale $u\ne x$, porque $t$ y $t'$ comparten solo $y$. Los puntos $x$ y $u$ están en la componente de $y$. Un camino de ternas insertadas une $x$ con $u$. No usa $t$ ni $t'$. Con $t$, $y$ y $t'$ cierra un ciclo del grafo de incidencia. Contradicción. Luego $y$ no cierra ninguna terna. El mismo argumento vale para $z$: toda otra terna por $z$ carece de puntos insertados. Luego $z$ cierra solo $t$, y su centro anterior $y$ está en $t$. Después del paso, $t$ tiene 3 puntos insertados. Las otras ternas por $y$ o por $z$ tienen 1. Los dos hechos siguen valiendo.

El orden cumple las hipótesis del Corolario C, sin condición sobre los pesos. $\square$

[COMPONENTES_HACIA_ATRAS](COMPONENTES_HACIA_ATRAS.md) da condiciones por componente para el orden por peso máximo. No comparamos su alcance con el del Corolario D.

## 8. Cómputo

El [control](control_dos_nucleos.py) usa a lo sumo 12 puntos. Su [registro](control_dos_nucleos.log) da estas cifras.

- Parte 1. $T_2$ con los pesos $w$ no admite pila en el orden por peso. Ningún prefijo propio es malo. Sus últimos puntos válidos son los puntos 0 a 5. El espacio $V$ con los pesos $w$ tampoco admite pila en el orden por peso. Sus puntos 0, 2 y 3 no son colineales de a dos.
- Parte 2, Lema H. La escala es $N=50$. Tomamos tres puntos livianos de $T_2$ con sus ternas y $T_2$ pesado: 35 espacios de 10 puntos. Ninguno admite pila. Con cuatro puntos livianos: 2 espacios de 11 puntos. Ninguno admite pila. Con rectas mixtas entre livianos y pesados: 40 espacios de 10 puntos, 37 con alguna recta mixta, 80 rectas mixtas en total. Ninguno admite pila. Con pesos pesados al azar: 150 espacios de 10 puntos. En 96 el espacio pesado y el completo admiten pila. En 54 ninguno de los dos admite pila. Ningún caso contradice el lema.
- Parte 3, Lema U. De 1500 pares de espacios con órdenes al azar, 1138 tienen pila en los dos órdenes. La unión admite pila con los dos órdenes seguidos en los 1138. Unimos además $T_2$ reparado con un prefijo pesado de $T_2$: 18 espacios de 10 a 12 puntos. Todos admiten pila.
- Parte 4, Lema G. Son 3000 espacios de 5 a 10 puntos, con 15 374 ternas. La regla del lema da transiciones compatibles en todos.
- Parte 5, Lema F′. Son 3900 transiciones dentro de la hipótesis y 16 477 disposiciones de la palabra anterior. La disposición de la prueba es compatible en todas. El ejemplo de 4 puntos se comporta como dice el §7. Los sistemas acíclicos salen de un generador que no usa el orden. El orden sale del algoritmo del Corolario D. Los 1500 sistemas de 6 a 10 puntos, con 4742 ternas, admiten pila con ese orden.

El control tarda menos de un minuto. No comprueba el ejemplo de 14 puntos. Tampoco comprueba sus prefijos de 13 puntos.

## 9. Lectura

- Las conjeturas P y P\* fallan en general. Siguen sin fallas en todo el cómputo de hasta 12 puntos. No sabemos si fallan con 13 puntos.
- El mecanismo es simple. Un último punto libre repara un solo núcleo malo. El otro núcleo queda como prefijo malo, o queda malo por el Lema H.
- El Corolario K descarta toda regla que mueva una cantidad acotada de puntos al final.
- Una regla general debe reparar cada núcleo. En el ejemplo de 14 puntos alcanza con reparar cada núcleo en su lugar (§5).
- Quedan dos familias de órdenes sin explorar. La primera pone cada punto movido justo después de su núcleo. Es el orden del §5 en el ejemplo de 14 puntos. La segunda pone todos los puntos movidos al final, del más pesado al más liviano. No probamos ninguna de las dos en general. Distinguirlas de P pide cómputo con 14 puntos o más.
- La Conjetura Q′ usa orden libre. Estos resultados no la afectan. Por el Lema U, basta hallar una pila anidada en cada componente. Corrección del 18 de diciembre: Q′ es falsa por otro motivo. Leé ULTIMO_PUNTO_LIBRE, §8.
- La Conjetura L′ habla del primer prefijo malo. Sigue abierta.

[Revisión independiente](REVISION_DOS_NUCLEOS.md).
