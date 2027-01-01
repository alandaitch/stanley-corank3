# Tipo L: tres pasos con dos parejas abajo

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Las parejas del tipo L](PAREJAS_TIPO_L.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

*Alcance del título.* Ventanas de tipo L con (K1) y (K2), con exactamente dos parejas en $W_{c-2}$. Las palabras son abstractas. La nota prueba el lema de tres pasos en dos casos. En el tercero da un contraejemplo con $c=14$: una $D$ con continuación y sin cadena. No descarta el cuadro.

## Resumen

- **Salidas (§2).** Cinco condiciones sobre el orden de pocos bloques de $C$. Una $C$ con una salida tiene cadena. Sale del Teorema del esqueleto, del Teorema L2 y del Complemento (c).
- **Paso con letras marcadas (§3; cómputo).** Un paso abstracto con 6 a 10 letras. Recorre toda disposición $D^*$ de las letras marcadas. Dice cuáles tienen una continuación con salida.
- **Teorema M (§4; a mano más cómputo).** Sea $W_{c-2}$ con exactamente dos parejas. Sea $D$ una disposición de cualquier palabra $W_{c-3}$. Si las parejas no están separadas por peso, $D$ tiene cadena $D\to C\to B\to E$. Si están separadas y $D$ no está en la excepción del Lema P, también.
- **Lema X (§5; a mano).** En la excepción, una continuación pide una pareja de $D$ o una letra de $D$ más pesada que las dos parejas.
- **Consecuencia 23 (§6).** El cuadro del [relevo](CONTINUAR_22.md) queda más chico: las dos parejas de $W_{c-2}$ están separadas, y $D$ está en la excepción.
- **Datos (§5).** Con $c=12$, toda $D$ con continuación tiene cadena. En la excepción, el paso con letras marcadas no alcanza: hay $D^*$ sin salida.
- **Contraejemplo (§5; cómputo).** Con $c=14$ hay una $D$ en la excepción, con continuación y sin cadena. Ninguna continuación suya tiene continuación.
- **Lo que queda (§8).** Parejas separadas y $D$ en la excepción, con una hipótesis más: $D\to C\to B$. Es el caso del cuadro.

## 1. Marco

Las definiciones son las de [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1 y §2, y las de [Las parejas del tipo L](PAREJAS_TIPO_L.md), §1: ventana, cadena, cerrada, letra especial, régimen, separa, lado, lado de afuera, forma (a), pesos de (a) y condición (c).

*La ventana de esta nota.* Es de tipo L, con (K1) y (K2).

- $W_c$ tiene las parejas $\{u,v\}$ y $\{x,y\}$, con $u<v<x<y$. Son la cima.
- $W_{c-1}$ tiene las parejas $\{p,h\}$ y $\{r,r'\}$, con $p<h<r<r'$ e $y<h$.
- $W_{c-2}$ tiene exactamente dos parejas, $Q_1=\{a_1,b_1\}$ y $Q_2=\{a_2,b_2\}$, con $a_i<b_i$ y $b_1<b_2$.
- $W_{c-3}$ es cualquier palabra con las letras 0 a $c-4$. $D$ es una disposición suya.
- La letra nueva de una transición $D\to C$ es $n'=c-3$. Es la más pesada de $W_{c-2}$.
- En los programas, $r'$ se llama $s$.

*Cadena de $D$.* $D$ *tiene cadena* si hay $C$, $B$ y $E$ con $D\to C\to B\to E$. O sea: $D$ tiene una continuación que no es cerrada.

*Separadas.* Las parejas $Q_1$ y $Q_2$ están *separadas* si $b_1<a_2$: las dos letras de $Q_1$ pesan menos que las dos de $Q_2$.

*Excepción.* Sean $Q_1$ y $Q_2$ separadas. $D$ está en la *excepción* si toda letra $z$ de $D$ con $a_2\le z\le b_2$ tiene su bloque estrictamente entre el bloque de $a_1$ y el de $b_1$. Es la excepción del Lema P.

**Lema P** ([Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7). Sea una palabra con exactamente dos parejas, y sea $g$ su letra más pesada. Sea $D$ una disposición de una palabra con las demás letras. Si las parejas no están separadas, $D$ tiene continuación. Si están separadas y $D$ no está en la excepción, $D$ tiene continuación. La prueba del lema usa solo que $g$ es la letra más pesada. Acá lo usamos con la palabra $W_{c-2}$ y con $g=n'$. El control publicado del lema recorre solo pares de parejas compatibles, hasta $c=8$. El revisor de esta nota lo recorrió con todo par de parejas: §10.

**Lema H** ([Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2). Sea $D\to C$ una transición con letra nueva $g$. Sea $z$ una letra distinta de las demás, más liviana que $g$. Sea $Q$ un prefijo de $D$ y sea $Q'$ un prefijo de $C$ que sirve a $Q$. Ponemos el bloque $z$ justo después de $Q$ en $D$ y justo después de $Q'$ en $C$. Las dos disposiciones nuevas forman una transición. $Q$ y $Q'$ pueden ser vacíos o totales.

## 2. Salidas

Sea $C$ una disposición de $W_{c-2}$. Supongamos que $Q_1$ y $Q_2$ tienen los pesos de (a): $b_i>r'$, y $a_i<r$ o $a_i>r'$. Entonces $r$ y $r'$ son sueltas en $C$. Una *letra especial libre* es una letra de la cima distinta de $p$ y fuera de las dos parejas.

$C$ tiene una *salida* si cumple alguna de estas cinco condiciones.

- (S1) $C$ está fuera del régimen.
- (S2) Alguna pareja separa.
- (S3) Ninguna pareja separa, y las dos tienen el mismo lado.
- (S4) Una pareja con $a_i<r$ no separa, y una letra especial libre está de su lado de afuera.
- (S5) $C$ está en el régimen, y una letra especial libre está en un bloque entre $p$ y $\rho$. Acá $\rho$ es la letra de $\{r,r'\}$ más lejana a $p$.

**Lema de salida (a mano, sobre la octava nota).** Una $C$ con una salida no es cerrada: tiene cadena $C\to B\to E$.

*Prueba.* Sea $C$ cerrada. Por el Teorema del esqueleto, $C$ está en el régimen: no vale (S1). Por el Teorema L2, las dos parejas cumplen la forma (a) y tienen lados opuestos. La parte (a2) dice que ninguna separa: no vale (S2). Los lados opuestos niegan (S3). La parte (a3) dice: con $a_i<r$, del lado de afuera no hay letras especiales. No vale (S4). Por el Complemento (c), ningún bloque entre $p$ y $\rho$ tiene una letra especial distinta de $r$ y de $r'$: no vale (S5). $\square$

**Lema de orden (a mano).** Sea $C^+$ una disposición de $W_{c-2}$. Sea $C^*$ una lista de bloques de $C^+$, en el mismo orden. Supongamos que $C^*$ incluye los bloques de $p$, $h$, $r$, $r'$, las dos parejas y el bloque de una letra especial libre $\sigma$. Si $C^*$ cumple una de las cinco condiciones, leída con $\sigma$ como única letra especial libre, $C^+$ tiene una salida.

*Prueba.* Cada condición habla del orden de los bloques de $p$, $h$, $r$, $r'$, de las dos parejas y de $\sigma$. Esos bloques están en $C^*$ y en $C^+$, en el mismo orden. En (S1), (S2) y (S3) no interviene otra letra. En (S4) y (S5) alcanza una letra especial libre: $\sigma$ lo es en la ventana. $\square$

Sin el bloque de $\sigma$ en $C^*$ vale lo mismo con (S1), (S2) y (S3).

*Sobre las cinco condiciones.* No son todas las que da el Teorema L2. La parte (a3) dice más: con $a_i>r'$, el lado de afuera admite una sola letra especial. La prueba del Teorema M no usa esa parte. El Cómputo K tampoco depende de (S3): sin ella no cambia ninguna cifra. Lo midió el revisor.

## 3. El paso con letras marcadas

*Instancia.* Es un paso abstracto. Sus letras son 0 a $k-1$, por peso. La letra nueva es $k-1$.

- Cuatro letras son $p<h<r<s$, todas menores que $k-1$.
- El destino tiene dos parejas $\{a_1,b_1\}$ y $\{a_2,b_2\}$, disjuntas, con $b_1<b_2$. Tienen los pesos de (a): $b_i>s$, y $a_i<r$ o $a_i>s$. Una letra $a_i$ puede ser $p$ o $h$.
- Toda letra de 0 a $k-2$ es $p$, $h$, $r$, $s$ o está en una pareja. Entonces $6\le k\le 9$.
- La letra $k-1$ es $b_2$ o es suelta.
- Son 88 instancias: 76 con parejas no separadas y 12 con parejas separadas.

*Instancia con una letra de más.* Agregamos una letra suelta. Es de uno de dos tipos. Una *letra especial libre* $\sigma$: cualquier peso menor que el de $h$. Una letra $z$ *de la pareja pesada*: $a_2<z<b_2$, con parejas separadas.

*Clases.* $D^*$ recorre toda permutación de las letras 0 a $k-2$. Es una disposición sin parejas. Una continuación es una disposición del destino. Su salida se lee con las condiciones del §2: $\sigma$ es la única letra especial libre, y sin $\sigma$ valen solo (S1), (S2) y (S3). $D^*$ es *muerta* si no tiene continuación. Es *con salida* si alguna continuación tiene salida. Es *atrapada* si tiene continuación y ninguna tiene salida.

**Cómputo K (asistido por cómputo).** El [control](control_tres_pasos_marcas.cpp) recorre toda instancia y toda $D^*$.

1. *No separadas, sin letra de más.* 76 instancias y 1 001 040 disposiciones. Ninguna es muerta. Hay 52 atrapadas, en cuatro instancias. En las cuatro, $a_1$ y $a_2$ son $p$ y $h$: las letras marcadas son $p<h<r<s<b_1<b_2$, y la letra nueva es $b_2$ o es suelta.
2. *Esas cuatro instancias con una letra especial libre.* 8 instancias y 23 040 disposiciones. Ninguna es muerta. Ninguna es atrapada.
3. *Separadas, sin letra de más.* 12 instancias y 192 960 disposiciones. Una disposición es muerta si y solo si está en la excepción: 35 760. Ninguna es atrapada.
4. *Separadas, con una letra $z$ de la pareja pesada.* 12 instancias y 1 703 520 disposiciones. Una disposición es muerta si y solo si está en la excepción: 181 776. Ninguna es atrapada.

Las cuatro instancias del punto 1, con sus letras por peso: $p\,h\,r\,s=0\,1\,2\,3$ y parejas $\{0,4\},\{1,5\}$ o $\{1,4\},\{0,5\}$, con $k=6$ y con $k=7$. Tienen 8, 8, 20 y 16 atrapadas.

*Ejemplo de atrapada.* $k=6$, parejas $\{0,4\}$ y $\{1,5\}$, $D^*=0\;1\;2\;3\;4$. Sus continuaciones son $[0\,4]\;2\;3\;[1\,5]$ y $[0\,4]\;3\;2\;[1\,5]$. Las dos están en el régimen, con una pareja en cada punta.

*Dato de más.* Con una letra especial libre en toda instancia no separada: 208 instancias y 26 029 440 disposiciones. Ninguna muerta y ninguna atrapada. La prueba no lo usa.

## 4. El Teorema M

**Lema de subida (a mano, sobre el Lema H).** Sea $D'$ una lista de las letras de $D$, bloque por bloque, con cualquier orden dentro de cada pareja. Sea $M$ un conjunto de letras de $D$ que contiene a las letras de $Q_1$ y de $Q_2$ menores que $n'$. Sea $D^*$ la lista $D'$ restringida a $M$. Sea $C^*$ una disposición de las letras de $M$ y de $n'$, con las parejas $Q_1$ y $Q_2$ y las demás letras sueltas. Supongamos $D^*\to C^*$, con letra nueva $n'$. Entonces hay una disposición $C^+$ de $W_{c-2}$ con $D\to C^+$. Los bloques de $C^*$ están en $C^+$, en el mismo orden.

*Prueba.* Agregamos las letras de $D'$ fuera de $M$, una por vez. Sea $z$ la letra que toca. Sea $Q$ el conjunto de las letras ya puestas que son anteriores a $z$ en $D'$. Es un prefijo de la lista actual. Sea $Q'$ un prefijo de la disposición actual de arriba que sirve a $Q$. Existe: hay una transición. Con $Q$ vacío tomamos $Q'$ vacío. Con $Q$ total tomamos $Q'$ total. El Lema H pone $z$ después de $Q$ abajo y después de $Q'$ arriba, y da una transición. La letra $z$ pesa menos que $n'$ y es suelta en $W_{c-2}$: está fuera de las parejas. Al final, la lista de abajo es $D'$. La disposición de arriba es una disposición $C^+$ de $W_{c-2}$. Las inserciones no cambian el orden de los bloques anteriores. Todo prefijo de $D$ es un prefijo de $D'$. Entonces $D'\to C^+$ da $D\to C^+$. $\square$

**Teorema M (a mano más cómputo).** Sea una ventana de tipo L con (K1) y (K2). Supongamos que $W_{c-2}$ tiene exactamente dos parejas. Sea $D$ una disposición de una palabra $W_{c-3}$ cualquiera.

1. Si las parejas de $W_{c-2}$ no están separadas, $D$ tiene cadena.
2. Si están separadas y $D$ no está en la excepción, $D$ tiene cadena.

*Prueba.* *Sin los pesos de (a).* Supongamos que alguna pareja no tiene los pesos de (a). El Lema P da una continuación $C$ de $D$. Por la Consecuencia 21, punto 3, toda disposición de $W_{c-2}$ tiene cadena. Entonces $D\to C\to B\to E$.

*Con los pesos de (a).* Las *marcas* son $p$, $h$, $r$, $r'$ y las letras de las dos parejas. Buscamos un conjunto $M$, una lista $D'$ y una continuación $C^*$ de $D^*$ con una de las cinco condiciones. El Lema de subida da $C^+$ con $D\to C^+$. El Lema de orden da una salida de $C^+$. El Lema de salida da $C^+\to B\to E$.

*Caso 1: no separadas.* Sea $D'$ cualquier lista de $D$. Sea $M$ el conjunto de las marcas menores que $n'$. Al renombrar las letras de $M$ y $n'$ por su orden de peso queda una instancia del §3. Por el Cómputo K, punto 1, $D^*$ no es muerta. Si es con salida, terminamos. Si es atrapada, la instancia es una de las cuatro: $a_1$ y $a_2$ son $p$ y $h$. La cima tiene cuatro letras más livianas que $h$. A lo sumo una es $p$. Ninguna otra es una marca. Sea $\sigma$ una letra de la cima distinta de $p$. Es una letra especial libre. Agregamos $\sigma$ a $M$. Queda una instancia del punto 2. Ahí $D^*$ es con salida.

*Caso 2: separadas, con $D$ fuera de la excepción.* Hay una letra $z$ de $D$ con $a_2\le z\le b_2$ cuyo bloque no está estrictamente entre los de $a_1$ y $b_1$. Elegimos la lista $D'$ con $z$ fuera del tramo entre $a_1$ y $b_1$. Si $z$ comparte bloque con una de ellas, elegimos el orden dentro de ese bloque. Sea $M$ el conjunto de las marcas menores que $n'$, más $z$. Si $z$ es $a_2$ o $b_2$, queda una instancia del punto 3. Si no, $z$ no es una marca: las demás marcas pesan menos que $a_2$. Queda una instancia del punto 4. En los dos casos $D^*$ está fuera de la excepción: $z$ sigue fuera del tramo. Entonces $D^*$ no es muerta ni atrapada: es con salida. $\square$

*Sobre el renombre.* Las condiciones de transición, los pesos de (a), «separadas», la excepción y las cinco condiciones dependen solo del orden de peso y del orden de los bloques. Renombrar por orden de peso no las cambia.

*Sobre el caso 2.* Acá no hace falta ninguna letra especial libre: valen (S1) o (S2). El revisor repitió los puntos 3 y 4 sin (S3): no queda ninguna atrapada.

## 5. La excepción

Queda un caso: parejas separadas y $D$ en la excepción. El Lema P no da continuación ahí. Esta sección dice qué pide una continuación y da datos.

**Lema X (a mano).** Sea una palabra con letra más pesada $g$ y con exactamente dos parejas separadas: $\{u,v\}$ liviana y $\{x,y\}$ pesada, $x<y$. Sea $D$ una disposición de una palabra con las demás letras, en la excepción. Sea $D\to C$. Sea $V$ el prefijo de $C$ anterior al bloque $[x\,y]$, y sea $k-1$ su tamaño. Supongamos que $D$ tiene un prefijo $P$ de tamaño $k-1$ y otro de tamaño $k$. Sea $d$ la letra de $D$ del lugar $k$. Entonces $d$ pesa más que $y$. Además $u$ y $v$ están las dos antes que $d$ o las dos después.

*Prueba.* $L_t(S)$ es la cantidad de letras de $S$ menores que $t$. $C$ no tiene prefijo de tamaño $k$. Si $k-1\ge 1$, $P$ es un prefijo propio. Lo sirve un prefijo de $C$ de tamaño $k-1$ o $k$: es $V$, por (i). Entonces $L_t(V)\le L_t(P)$ para todo $t$. Con $k-1=0$ vale con igualdad. Sea $k\le g-1$. El prefijo $P\cup\{d\}$ es propio. Lo sirve un prefijo de $C$ de tamaño $k$ o $k+1$: es $V\cup\{x,y\}$, por (ii). Entonces $L_t(V\cup\{x,y\})\ge L_t(P\cup\{d\})$ para $t\le g$. Con $t\le x$ queda $L_t(V)\ge L_t(P)+[d<t]$. Juntando: $L_t(V)=L_t(P)$ para $t\le x$, y $d\ge x$. Sea $k=g$. Entonces $V$ tiene todas las letras de $C$ salvo $x$ e $y$, y $P$ tiene todas las de $D$ salvo $d$. La desigualdad $L_t(V)\le L_t(P)$ da $d\ge x$, y la igualdad para $t\le x$. En los dos casos, $V$ y $P$ tienen las mismas letras menores que $x$. $V$ tiene a $u$ y a $v$, o a ninguna: forman un bloque. Entonces $P$ tiene a las dos o a ninguna. Si $d\le y$, la excepción pone el bloque de $d$ estrictamente entre los de $u$ y $v$. Entonces $P$ tiene exactamente una de las dos. Es una contradicción. Luego $d>y$. $\square$

**Corolario X.** Sea $D$ sin parejas, en la excepción y con continuación. Entonces $D$ tiene una letra más pesada que $y$, fuera del tramo entre $u$ y $v$. En particular: si $y\ge g-1$, toda $D$ sin parejas de la excepción es muerta.

- En los puntos 3 y 4 del Cómputo K ninguna letra de $D^*$ pesa más que $b_2$. Ahí «muerta si y solo si está en la excepción» sale a mano: fuera de la excepción vale el Lema P, y en la excepción vale este corolario. El cómputo aporta que ninguna es atrapada.
- Con parejas en $D$ no vale. Ejemplo con $c=12$: $W_{10}$ tiene $\{1,7\}$ y $\{8,9\}$, y $D=[0\,1]\;8\;5\;6\;2\;3\;4\;7$. $D$ está en la excepción y tiene 576 continuaciones. Una es $[8\,9]\;0\;2\;5\;3\;4\;6\;[1\,7]$. Sus dos partidas no tienen ninguna.

**El paso con letras marcadas no alcanza (dato).** Agregamos a una instancia separada una letra suelta $z$ de cualquier peso. Son 98 instancias y 15 069 600 disposiciones. Con $z$ más liviana que $b_2$, la excepción es exacta. Con $z$ más pesada que $b_2$ hay 248 atrapadas, en dos instancias.

- *Ejemplo.* $k=9$, $p\,h\,r\,s=0\,1\,2\,3$, parejas $\{0,4\}$ y $\{5,6\}$, $z=7$. $D^*=0\;2\;5\;6\;4\;3\;1\;7$ está en la excepción. Tiene cuatro continuaciones: $[0\,4]\;7\;8\;2\;3\;1\;[5\,6]$ y las que cambian 7 con 8 o 2 con 3. Ninguna cumple (S1), (S2) ni (S3).
- Este dato dice que las marcas y una letra no deciden el caso. El contraejemplo de abajo dice más: el lema de tres pasos falla ahí con $c=14$.

**Con $c=12$ (asistido por cómputo).** Sea una ventana de esta nota con $c=12$. Toda $D$ con alguna continuación tiene cadena.

*Prueba.* Si alguna pareja no tiene los pesos de (a), vale la Consecuencia 21. Con parejas no separadas vale el Teorema M. Con los pesos de (a) y parejas separadas, la ventana está fijada salvo dos letras: la cima es $\{0,1\},\{2,3\}$, $h=4$, $r=5$, $r'=6$, y las parejas son $\{a,7\}$ y $\{8,9\}$. Son 20 ventanas. El [programa de la octava nota](control_tres_pasos_l.cpp), con la letra `p`, las recorre. Junta las 832 cerradas. Recorre toda palabra $W_9$ y toda $D$ con una continuación cerrada: 587 126 580 pares $(C,D)$. Toda $D$ tiene otra continuación que no es cerrada. $\square$

- Con $c=11$ toda ventana con los pesos de (a) tiene las parejas no separadas. Ahí alcanza el Teorema M.
- Con $c=13$ el recorrido de las ventanas separadas pide horas de procesador. No se hizo.

**Contraejemplo con $c=14$ (asistido por cómputo).** En la excepción, «toda $D$ con continuación tiene cadena» es falso.

- $W_{14}$ tiene $\{0,1\}$ y $\{2,3\}$. $W_{13}$ tiene $\{3,4\}$ y $\{5,6\}$. $W_{12}$ tiene $\{4,7\}$ y $\{8,9\}$. $W_{11}$ no tiene parejas.
- La ventana es de tipo L, con (K1) y (K2): $p=3$, $h=4$, $r=5$ y $r'=6$. Las parejas de $W_{12}$ tienen los pesos de (a) y están separadas.
- $D=1\;10\;0\;2\;4\;5\;8\;9\;6\;3\;7$ está en la excepción: 8 y 9 quedan entre 4 y 7.
- $D$ tiene seis continuaciones y no otras: $1\;[8\,9]\;0\;2\;3\;5\;X\;Y\;Z\;[4\,7]$, con $X\,Y\,Z$ las permutaciones de 6, 10 y 11.
- Ninguna de las seis tiene continuación en $W_{13}$. Entonces $D$ no tiene cadena.

*Comprobación.* El [control](control_tres_pasos_excepcion.cpp) usa la definición literal, sin poda. Recorre las 3 628 800 disposiciones de $W_{12}$. Para cada continuación recorre las 39 916 800 disposiciones de $W_{13}$. El revisor lo comprobó con un programa propio: §10.

*Más ejemplos.* El control recorre seis ejemplos, en tres ventanas con $c=14$. Las otras cinco $D$ tienen 24, 48, 4, 24 y 72 continuaciones. Ninguna continuación tiene continuación en $W_{13}$. El revisor contó 1344 disposiciones así, sin parejas, en la ventana de arriba, y 768 en otra.

*De dónde sale.* De las 248 atrapadas. Agregamos las letras de la cima que faltan y armamos una ventana real.

*Por qué $c=14$.* Una ventana separada con los pesos de (a) tiene $b_2\ge 9$. Con $c\le 13$ vale $b_2\ge n'-1$. Por el Corolario X, toda $D$ sin parejas de la excepción es muerta. Con $c=13$ y parejas en $D$ no sabemos: una muestra del revisor no halló ningún ejemplo.

*Qué no dice.*

- No realiza el cuadro. En el cuadro, $D$ tiene una cadena $D\to C\to B$. Acá ninguna $C$ tiene continuación.
- No hace malo a ningún sistema: otras disposiciones de la misma palabra tienen cadena.
- No responde la Pregunta W. Las seis continuaciones son cerradas y no tienen continuación.

**Ventanas al azar (dato).** El [control en Python](control_tres_pasos_marcas.py), parte 5, corre la prueba del Teorema M paso a paso. Comprueba cada transición con la definición literal. En la excepción decide por búsqueda. Son dos semillas, con 20 000 casos cada una. Cada caso sortea $c$ entre 11 y 14, una ventana con $r'\le c-5$ y una $D$ con cero a tres parejas. El programa no cuenta los casos por $c$. Hay 1444 casos en la excepción: 574 no tienen continuación y 870 tienen cadena. Ninguno tiene continuación y carece de cadena. La muestra no vio el contraejemplo. Una muestra así no ve casos de esa frecuencia: el revisor midió 0,06 % de las $D$ sin parejas con continuación, en dos ventanas de $c=14$. Otra corrida, con $c=15$ a 17, no decide la excepción: solo cuenta 211 casos.

## 6. El cuadro

**Consecuencia 23 (el cuadro).** Sea un sistema de ternas, en el modelo de la nota. Sea $c$ la cima de un primer prefijo malo, con la cima en exactamente dos ternas. Sea una pila del prefijo anterior. Sean $D$, $C$ y $B$ sus tres últimas disposiciones. Valen los puntos del cuadro del [relevo](CONTINUAR_22.md). Además:

1. Las dos parejas de $W_{c-2}$ están separadas: $r'<b_1<a_2<b_2$.
2. $D$ está en la excepción: toda letra $z$ de $D$ con $a_2\le z\le b_2$ tiene su bloque estrictamente entre el de $a_1$ y el de $b_1$.
3. Sea $k-1$ el tamaño del prefijo de $C$ anterior al bloque $[a_2\,b_2]$. Entonces a $D$ le falta el prefijo de tamaño $k-1$ o el de tamaño $k$, o su letra del lugar $k$ pesa más que $b_2$.

*Prueba.* El cuadro da una ventana de tipo L con (K1) y (K2), y exactamente dos parejas en $W_{c-2}$, con los pesos de (a). $D$ no tiene cadena: una cadena $D\to C'\to B'\to E'$ daría una pila del prefijo malo. El Teorema M da los puntos 1 y 2. El Lema X, con $D\to C$, da el punto 3. $\square$

*Lectura en ternas.* El punto $c-2$ está en dos ternas con puntos menores: $\{a_1,b_1,c-2\}$ y $\{a_2,b_2,c-2\}$. Los cuatro puntos cumplen $a_1<b_1<a_2<b_2$. Tres de ellos pesan más que $r'$.

*Qué no dice.* No dice que el cuadro sea imposible. La octava nota da $c\ge 14$ en el cuadro, con cómputo. Con $c\ge 14$ falta descartar una $D$ de la excepción con una cadena $D\to C\to B$. Sin esa hipótesis hay un contraejemplo: §5.

## 7. Lo que no anduvo

- *Sin la cima.* El paso abstracto con las marcas solas tiene atrapadas: las 52 del Cómputo K. Hace falta una letra de la cima. Con ella no queda ninguna.
- *La excepción con una letra más.* Con una letra más pesada que $b_2$ hay atrapadas: las 248 del §5. Con una letra especial libre más, el revisor contó 1200 atrapadas. Con dos, contó 7680.
- *Restringir $D$ en la excepción.* La restricción de una $D$ con continuación puede ser muerta. Pasa con una pareja de $D$: el ejemplo del §5. Pasa con letras más pesadas que $b_2$: el Corolario X. Entonces el Lema de subida no tiene de dónde subir.
- *Quitar una letra genérica de $D$.* No conserva «toda continuación es cerrada». Por eso la prueba sube salidas, y no baja fallas.
- *El lema de tres pasos entero.* Es falso en la excepción con $c=14$: el contraejemplo del §5. Un lema de tres pasos con dos parejas en $W_{c-2}$ tiene que pedir una cadena $D\to C\to B$.

## 8. Lo que queda

- **El caso de la excepción.** Parejas de $W_{c-2}$ separadas, y $D$ en la excepción y con continuación. ¿$D$ tiene cadena? Con $c=12$, sí. Con $c=14$, no siempre: el contraejemplo del §5. Con $c=13$ no sabemos.
- **La pregunta que queda.** Sea $D$ en la excepción, con una cadena $D\to C\to B$. ¿Tiene $D$ una cadena $D\to C'\to B'\to E$? Es lo que pide el cuadro.
- **Un camino.** La Pregunta W en el tipo L: probar que una cerrada con dos parejas no tiene continuación. Alcanza: en el cuadro, $C$ es cerrada y tiene continuación. Vale con $c\le 13$, por cómputo. Con $c=14$, el revisor juntó las 48 128 cerradas de las 20 ventanas separadas con $b_2=9$: ninguna tiene continuación.
- **Un dato para ese camino.** El Lema X se aplica al paso $C\to B$, con las parejas $\{p,h\}$ y $\{r,r'\}$. Pide que toda letra de $C$ con peso entre $r$ y $r'$ tenga su bloque estrictamente entre el de $p$ y el de $h$. Sea $k$ el lugar del bloque $[r\,r']$ en $B$. Entonces a $C$ le falta el prefijo de tamaño $k-1$ o el de tamaño $k$, o su letra del lugar $k$ pesa más que $r'$ y está fuera del tramo entre $p$ y $h$. No lo desarrollamos acá.
- No hay prueba general. Esta nota no trata la cima llena, M0 ni T3-D.

## 9. Controles

- [control_tres_pasos_marcas.cpp](control_tres_pasos_marcas.cpp): `c++ -O2 -std=c++17 -o control_tres_pasos_marcas control_tres_pasos_marcas.cpp`. Uso: `./control_tres_pasos_marcas parte [amplia] [detalle]`. Usa la definición literal de servir y la búsqueda de [control_tres_pasos_l.cpp](control_tres_pasos_l.cpp).
- [control_tres_pasos_marcas.py](control_tres_pasos_marcas.py): `python3 -B control_tres_pasos_marcas.py parte [argumentos]`. Cruce en Python, con la búsqueda de [control_dos_parejas_medio.py](control_dos_parejas_medio.py).
- [control_tres_pasos_l.cpp](control_tres_pasos_l.cpp) con la letra `p`: el dato de $c=12$ del §5.
- [control_tres_pasos_excepcion.cpp](control_tres_pasos_excepcion.cpp): `c++ -O2 -std=c++17 -o control_tres_pasos_excepcion control_tres_pasos_excepcion.cpp`. Sin argumentos recorre los seis ejemplos del §5. Es una fuerza bruta con la definición literal. No usa la búsqueda de los otros controles.
- [control_tres_pasos_marcas.log](control_tres_pasos_marcas.log): el registro. Cada corrida lleva su orden.

En los programas, las condiciones (S1) a (S5) se llaman R, S, M, A y C.

| Parte | Programa | Qué recorre | Resultado |
|---|---|---|---|
| 1 | C++ | Las 88 instancias sin letra de más | Cómputo K, puntos 1 y 3 |
| 2 | C++ | Las cuatro instancias con atrapadas, con una letra especial libre | Cómputo K, punto 2 |
| 2 amplia | C++ | Toda instancia no separada con una letra especial libre | Ninguna muerta ni atrapada |
| 3 | C++ | Instancias separadas con $z$ de la pareja pesada | Cómputo K, punto 4 |
| 4 | C++ | Instancias separadas con $z$ de cualquier peso | Las 248 atrapadas del §5 |
| 1, 2 y 3 | Python | Las mismas instancias; la parte 3 con $k\le 9$ | Las mismas cifras, instancia por instancia |
| 1 | Python | Compara la búsqueda con la definición literal, con $k\le 8$ | Ninguna diferencia |
| 5 | Python | La prueba del Teorema M, en ventanas al azar | Ningún fallo |
| `12 p` | C++ | Las 20 ventanas separadas de $c=12$ | Ninguna excepción |
| Excepción | C++ | Seis ejemplos con $c=14$: toda $C$, y toda $B$ de cada continuación | Seis $D$ con continuación y sin cadena |

*Qué no cubre el control.* El Cómputo K depende de dos programas del mismo autor. La parte 3 en Python no recorre las instancias con $k=10$. La parte 5 es una muestra. Con $c$ de 15 a 17 no decide la excepción. Del contraejemplo, el revisor comprobó el primer ejemplo: los otros cinco dependen de un solo programa.

## 10. Revisión

Revisó otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión separada. Ningún humano revisó la nota ni la revisión. El informe es [REVISION_TRES_PASOS_TIPO_L.md](REVISION_TRES_PASOS_TIPO_L.md). Sus programas y registros están en [revision_tres_pasos_tipo_l](revision_tres_pasos_tipo_l/).

**Independencia.** El revisor no leyó los controles ni su registro. Escribió sus programas desde el texto de las notas. No leyó los programas de otras revisiones. Un límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.

**Veredicto.** No halló errores en los enunciados probados. Toda cifra que repitió coincide. Dio por probados, dadas las citas: el Lema de salida, el Lema de orden, el Lema de subida, el Teorema M, el Lema X, el Corolario X, «Con $c=12$» y la Consecuencia 23. Halló un asunto de gravedad media y seis detalles menores.

**Qué revisó a mano.** Las definiciones. El Lema H y sus bordes. Cada lema y los tres casos del Teorema M. Los bordes: $p$ o $h$ dentro de una pareja, $n'$ en la pareja pesada, $z$ en un bloque junto a $a_1$ o $b_1$, y $a_1$ y $b_1$ en el mismo bloque. Las cuentas del Lema X. Las citas, una por una.

**Qué corrió.** Usó unos 43 minutos de procesador.

- Repitió el Cómputo K entero y los datos del §5. Las cifras coinciden.
- Repitió el dato de $c=12$: 20 ventanas, 832 cerradas y 587 126 580 pares.
- Recorrió el Lema P con palabras abstractas y todo par de parejas: destinos de 5 a 9 letras enteros, y una muestra con 10.
- Recorrió el Lema X y el Corolario X con destinos de 5 a 8 letras.
- Atacó el Teorema M de frente, sin usar su prueba: $c=11$ entero, $c=12$ en parte, y muestras con $c=13$ y 14. Ninguna violación.
- Corrió la prueba del Teorema M paso por paso, con $c=11$ a 14: 3 895 211 cadenas armadas. Ningún fallo.
- Cruzó su núcleo con una fuerza bruta literal.

**Qué intentó romper.**

- *Quitar una salida.* (S1), (S2), (S4) y (S5) hacen falta. (S3) no.
- *El caso 1 sin la letra $\sigma$.* La prueba cae: quedan las 52 atrapadas. El teorema no cae.
- *El caso 2 con $z$ más pesada que $b_2$.* Es falso en tres niveles: un paso, letras marcadas y ventanas reales.
- *El Lema X sin la hipótesis de los dos prefijos.* Es falso.
- *La Consecuencia 23 contra el cuadro.* No halló contradicción.

**El contraejemplo.** El autor lo halló durante la revisión y pidió comprobarlo. El revisor lo comprobó con un programa propio: la ventana vale, $D$ tiene seis continuaciones y no otras, y ninguna tiene continuación. Contó además 1344 disposiciones así en esa ventana y 768 en otra. Ninguna de ellas tiene una cadena $D\to C\to B$.

**Hallazgos y correcciones.**

1. *Media.* El §8 preguntaba si toda $D$ de la excepción con continuación tiene cadena. Con $c=14$ la respuesta es no. Ahora lo dicen el alcance, el resumen y los §5, §6, §7 y §8. La pregunta que queda pide una cadena $D\to C\to B$.
2. *Menor.* «Ventanas al azar» no decía la composición de la muestra. Ahora la dice, y avisa que una muestra así no ve casos raros.
3. *Menor.* El Cómputo K no depende de (S3). El §2 y el §4 ahora lo dicen.
4. *Menor.* Las cinco salidas no agotan el Teorema L2. El §2 ahora lo dice.
5. *Menor.* En los puntos 3 y 4 del Cómputo K, «muerta si y solo si está en la excepción» sale a mano. El §5 ahora lo dice.
6. *Menor.* El control publicado del Lema P recorre solo pares compatibles. El §1 ahora lo dice.
7. *Menor.* El relevo anunciaba la revisión antes de existir. Esta sección la completa.

**Qué no revisó.** Los programas del autor y su registro. Las pruebas de los resultados citados. El dato «Ventanas al azar». Los recorridos enteros de $c=12$ no separado, de $c=13$ separado y de $c=14$. La Pregunta W con $c=13$.

**Después de la revisión.** El autor agregó el contraejemplo al §5, con su [control](control_tres_pasos_excepcion.cpp), y el dato del §8 sobre el paso $C\to B$. El revisor leyó la versión nueva: el alcance, el resumen y los §1 a §8. Dice que las frases que citan sus datos son fieles. Leyó a mano el dato del §8: es el Lema X, y cierra. No revisó los otros cinco ejemplos, el control del contraejemplo, los datos nuevos de «Ventanas al azar» ni la muestra del relevo para la Pregunta W.
