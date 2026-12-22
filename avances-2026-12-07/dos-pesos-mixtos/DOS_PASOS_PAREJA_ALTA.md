# Dos pasos con la pareja pesada alta: el lema de intercambio

*21 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7, y a [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Lema I (§2; a mano).** Sea $C\to B$ una transición. Una letra suelta de $B$ que pesa más que todas las anteriores cambia de lugar con la más pesada de ellas. Hace falta que esa otra letra sea suelta. La transición se conserva. El lema no pide compatibilidad.
- **Hipótesis (H) (§1).** Es una condición sobre $W_{c-1}$ y la pareja pesada de $W_c$. La cumple toda palabra de un sistema de ternas. La piden el Lema E, la Proposición K, el Teorema A y la Consecuencia 12.
- **Lema E (§3; a mano).** Sea $W_c$ con exactamente dos parejas separadas, con (H). Una disposición $B$ sin continuación tiene una estructura precisa. Las letras del intervalo de la pareja pesada son sueltas. Las parejas livianas de $B$ están en la zona y pesan menos que su borde. El lema refina el punto 2 del Lema P con diez construcciones.
- **Proposición K (§4; a mano).** Supongamos (H). Sea $B$ una continuación de $C$ sin continuación. Si una letra del intervalo está antes de todas las letras pesadas, o después de todas, $C$ tiene otra continuación, y esa sí continúa.
- **Teorema A (§4; a mano).** Sea $\{x,y\}$ la pareja pesada de $W_c$, con $y\ge c-3$ y con (H). Entonces toda disposición de $W_{c-2}$ con continuación llega a $W_c$ en dos pasos.
- **Consecuencia 11 (§5).** En un primer prefijo malo con la cima en exactamente dos ternas, esas ternas no usan ninguno de los tres puntos anteriores a la cima.
- **Consecuencia 12 (§5).** En una falla de dos pasos con dos parejas arriba y con (H), toda continuación está *rodeada*: tiene letras pesadas antes y después de todo el intervalo.
- **Límites (§6; datos).** El Lema I no permite ningún cambio en las fallas de la familia $F$, hasta $c=10$. Sus dos condiciones hacen falta. La estructura del Lema E no es suficiente. Con palabras abstractas hay fallas de dos pasos con una pareja en $W_{c-2}$.
- **Revisión (§8).** Otra instancia de IA revisó las pruebas a mano y repitió las cuentas con programas propios. Ninguna cifra difiere. Hizo 7 objeciones: dos medias y cinco menores. Ninguna toca un teorema. Están aplicadas.

**Alcance.** No prueba el lema de tres pasos con dos parejas. No prueba que la cima de un primer prefijo malo esté en tres ternas o más. Tampoco la cima llena ni T3-D.

## 1. Marco

Las definiciones son las de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §1: palabra, bloque, disposición, prefijo, orden de Gale, servir y transición. Las palabras son *abstractas*, salvo aviso. Repetimos dos.

- *Servir.* Sea $g$ la letra nueva. Un prefijo nuevo $V$ sirve a un prefijo viejo $P$ si (i) $|V|=|P|$ y $P\preceq V$, o (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.
- *Transición.* $D\to E$ si cada prefijo de $D$ tiene un servidor entre los prefijos de $E$.

Fijamos la ventana de toda la nota.

- *Ventana.* $C$ es una disposición de $W_{c-2}$, $B$ una de $W_{c-1}$ y $E$ una de $W_c$. La letra nueva de $C\to B$ es $n=c-2$. La letra nueva de $B\to E$ es $g=c-1$.
- *Cima.* $W_c$ tiene exactamente dos parejas. Están *separadas* si las dos letras de una pesan menos que las dos de la otra. Entonces $\{u,v\}$ es la liviana y $\{x,y\}$ la pesada, con $x<y$.
- *Caso G:* $y=g$. *Caso L:* $y\le n$. En el caso L la letra $g$ es suelta en $W_c$.
- *Hipótesis (H).* Sea $y$ la más pesada de las cuatro letras de las parejas de $W_c$ y sea $x$ su compañera. Si $y=g$, $x$ es suelta en $W_{c-1}$. Si $y\le n$, $\{x,y\}$ no es una pareja de $W_{c-1}$. La definición no pide parejas separadas. Las palabras de un sistema de ternas cumplen (H): dos ternas comparten a lo sumo un punto.
- *Intervalo.* $I$ es el conjunto de las letras $z$ de $B$ con $x\le z\le y$. En el caso G son las letras de $x$ a $n$. Siempre $x\in I$.
- *Letra pesada.* Es una letra de $B$ mayor que $y$. En el caso G no hay. Con $y=n$ tampoco. Con $y<n$, la letra $n$ es pesada.
- *Pareja liviana.* Es una pareja de $B$ con sus dos letras menores que $x$.
- *Zona.* Supongamos que $u$ y $v$ están en bloques distintos de $B$. Sea $\ell_1$ la de bloque anterior y $\ell_2$ la otra. La zona es el conjunto de los bloques estrictamente entre el de $\ell_1$ y el de $\ell_2$.
- *$h_1$ y $h_2$.* En el caso L son las letras $x$ e $y$, en el orden de sus bloques en $B$. En el caso G, $h_1=h_2=x$.
- *Viva y muerta.* $B$ es *viva* si tiene continuación en $W_c$. Si no, es *muerta*.
- *Falla de dos pasos.* Es una $C$ con continuación en $W_{c-1}$ y sin continuación viva.

Citamos tres resultados.

- *Lema P, punto 1* (Once puntos, §7). Si las dos parejas de $W_c$ no están separadas, toda $B$ es viva.
- *Lema P, punto 2.* Si están separadas y $B$ es muerta, toda letra de $I$ tiene su bloque en la zona. En particular $u$ y $v$ están en bloques distintos.
- *Inversión* ([puente](DOMINANCIA_DE_UN_LADO.md), §3). Invertir las dos disposiciones de una transición da una transición. Entonces $B$ es viva si y solo si su inversa lo es.

Usamos tres hechos del orden de Gale.

- (O1) Sea $z$ una letra fuera de $X$ y de $Y$. Entonces $X\preceq Y$ equivale a $X\cup\{z\}\preceq Y\cup\{z\}$.
- (O2) Si hay una función inyectiva de $X$ en $Y$ que lleva cada letra a una letra igual o más pesada, entonces $X\preceq Y$.
- (O3) Sea $m$ una letra más pesada que todas las de $V$ y de $P$, con $|V|=|P|+1$. Entonces $V\preceq P\cup\{m\}$ equivale a $V\setminus\{\max V\}\preceq P$.

*Prueba de (O3).* Sea $t$ un umbral. Si $t\le\max V$, cada lado de la segunda comparación tiene una letra menos sobre $t$ que el lado respectivo de la primera. Si $t>\max V$, $V$ no tiene letras sobre $t$: las dos comparaciones valen en ese umbral. $\square$

Escribimos $P+z$ por $P\cup\{z\}$ y $P-s$ por $P\setminus\{s\}$.

## 2. El Lema I: intercambio con la letra más pesada anterior

**Lema I (intercambio; a mano).** Sea $C\to B$ una transición, con letra nueva $n$. Sean $a$ y $b$ dos letras sueltas de $B$, con $a$ antes que $b$. Supongamos dos cosas.

1. $b$ pesa más que toda letra de $B$ anterior a $b$.
2. $a$ es la más pesada de las letras anteriores a $b$.

Sea $B'$ la disposición $B$ con $a$ y $b$ cambiadas de lugar. Entonces $C\to B'$.

*Forma invertida.* Vale lo mismo con «posterior» en lugar de «anterior» y con $a$ después de $b$.

*La letra nueva.* La condición 1 da: $b=n$, o el bloque de $n$ está después de $b$. En efecto, sea $b\ne n$. La letra $n$ es la más pesada de $B$: pesa más que $b$. Por la condición 1 no está antes de $b$. No comparte bloque con $b$, porque $b$ es suelta. En la forma invertida, el bloque de $n$ está antes de $b$.

Las palabras son cualesquiera: pueden tener parejas, y $n$ puede estar en una pareja. El lema no pide compatibilidad.

*Prueba.* Los prefijos de $B$ sin $a$, o con $a$ y con $b$, son prefijos de $B'$. Los demás tienen $a$ y no tienen $b$. Sea $V$ uno de ellos. En $B'$ su lugar lo ocupa $V'=V-a+b$. Alcanza con ver que $V'$ sirve a todo prefijo $P$ de $C$ servido por $V$.

Todas las letras de $V$ son anteriores a $b$. Entonces $a=\max V$, por la condición 2. Además $n\notin V$: la letra $n$ es $b$ o está después de $b$, por la condición 1. Y $b=\max V'$, por la condición 1.

- *$V$ sirve por (i).* Entonces $P\preceq V$. Como $a<b$, vale $V\preceq V'$ por (O2). Luego $P\preceq V'$.
- *$V$ sirve por (ii).* Entonces $V\preceq P+n$. Por (O3), con $m=n$, vale $V-a\preceq P$. Si $b=n$, entonces $V'=(V-a)+n\preceq P+n$ por (O1). Si $b\ne n$, entonces $V'-\max V'=V-a\preceq P$, y (O3) da $V'\preceq P+n$.

La forma invertida sale de la inversión: se invierten $C$ y $B$, se aplica el lema y se invierte otra vez. $\square$

*Lectura.* El lema mueve $b$ hacia el principio. Después del cambio, $b$ sigue antes de $n$ y pesa más que todo lo anterior. El lema se puede repetir mientras la letra más pesada anterior sea suelta. El caso $b=n$ dice: la letra nueva cambia de lugar con la más pesada anterior, o con la más pesada posterior.

*Ejemplo de uso.* Supongamos que $n$ es suelta y que todo bloque anterior a $n$ es una letra suelta. Repetir el lema lleva a $n$ al primer lugar. En particular, si $W_{c-1}$ no tiene parejas, toda $C$ con continuación tiene una continuación que empieza con $n$ y otra que termina con $n$. Ese caso particular ya sale de la Proposición U de Once puntos, §7, que da más: sin parejas en $W_{c-1}$, toda $C$ continúa en la lista creciente con $n$ en cualquier lugar.

*Antecedente.* El Lema S de Once puntos mueve dos letras de otra manera. Una letra $w$ sale de su lugar, la letra nueva ocupa ese lugar y $w$ va justo después de $x$. No es un intercambio de dos letras. Pide una condición sobre $C$. El Lema I no mira $C$. El revisor no halló antecedentes del Lema I ni del Teorema A en el repositorio.

## 3. El Lema E: estructura de una disposición muerta

**Lema E (estructura; a mano).** Supongamos que las parejas de $W_c$ están separadas y que vale (H). Sea $B$ una disposición muerta de $W_{c-1}$. Entonces:

- (E0) $u$ y $v$ están en bloques distintos y toda letra de $I$ tiene su bloque en la zona;
- (E1) toda letra de $I$ es suelta en $B$;
- (E2) toda pareja liviana de $B$ está en la zona;
- (E3) sea $[a\,b]$ una pareja liviana. Si su bloque está antes que el de $h_1$, entonces $a,b<\ell_1$. Si está después que el de $h_2$, entonces $a,b<\ell_2$. Si está entre los dos, $a,b<\min(u,v)$.

(E0) es el punto 2 del Lema P. Lo nuevo es (E1), (E2) y (E3).

*Lectura.* Por (E1), una pareja de una $B$ muerta es liviana o tiene una letra pesada. En el caso G, y en el caso L con $y=n$, no hay letras pesadas: toda pareja es liviana. Ahí $u$ y $v$ son sueltas, por (E2). En general, $u$ y $v$ son sueltas o tienen una compañera pesada.

*Prueba.* Usamos el método del Lema P. Armamos $E$ desde $B$. Quitamos las letras de las dos parejas de $W_c$ que están en $B$. Ponemos bloques nuevos en los lugares de algunas letras: lo dice una tabla. Toda otra letra queda en su lugar, como bloque de una letra. El orden entre las dos letras de una pareja de $B$ es cualquiera.

Sea $P$ un prefijo de $B$. Sea $V$ el conjunto de las letras de $E$ puestas en los lugares de las letras de $P$. $V$ es un prefijo de $E$. Escribimos $V=P-S+T$: $S$ son las letras quitadas y $T$ las agregadas.

- *Regla.* $V$ sirve a $P$ si (i) $|T|=|S|$ y $S\preceq T$, o (ii) $|T|=|S|+1$ y $T\preceq S+g$. Sale de (O1).

Las tablas nombran algunos bloques de $B$, en su orden. Un *tramo* es el conjunto de los prefijos que contienen un bloque nombrado y no el siguiente. Antes del primer bloque nombrado, $V=P$. Las tablas dan $V$ en cada tramo. Si una letra nombrada comparte bloque con una letra no nombrada, esa otra letra queda en su lugar.

*Caso G.* Los bloques nombrados son los de $\ell_1$, $x$, $\ell_2$ y una pareja. La letra $x$ es suelta por (H).

| Caso | Orden en $B$ y condición | Lugar de cada bloque nuevo | $V$ en cada tramo |
|---|---|---|---|
| G6 | $[\ell_1\,w],\,x,\,\ell_2$ | $[x\,g]$ en el bloque $[\ell_1\,w]$; $w$ en el de $x$; $[u\,v]$ en el de $\ell_2$ | $P-\ell_1-w+x+g$ (i); $P-\ell_1+g$ (i); $P+g$ (ii) |
| G7 | $\ell_1,\,x,\,[a\,b],\,\ell_2$ con $a<b$ y $\ell_2<b$ | $[u\,v]$ en el de $\ell_1$; $a$ en el de $x$; $[x\,g]$ en el bloque $[a\,b]$; $b$ en el de $\ell_2$ | $P+\ell_2$ (ii); $P-x+\ell_2+a$ (ii); $P-b+\ell_2+g$ (ii); $P+g$ (ii) |
| G8 | $[a\,b],\,\ell_1,\,x,\,\ell_2$ con $a<b<x$ | $[x\,g]$ en el bloque $[a\,b]$; $b$ en el de $\ell_1$; $a$ en el de $x$; $[u\,v]$ en el de $\ell_2$ | $P-a-b+x+g$ (i); $P-a-\ell_1+x+g$ (i); $P-\ell_1+g$ (i); $P+g$ (ii) |

Las comparaciones salen de (O2), con $u,v<x<g$:

- G6: $\{\ell_1,w\}\preceq\{x,g\}$, porque $\ell_1<x$ y $w<g$.
- G7: $\{\ell_2,a\}\preceq\{x,g\}$, porque $\ell_2<x$. Y $\{\ell_2,g\}\preceq\{b,g\}$, porque $\ell_2<b$.
- G8: $\{a,b\}\preceq\{x,g\}$ y $\{a,\ell_1\}\preceq\{x,g\}$, porque $a<x$ y $\ell_1<x$.

*Cierre del caso G.* Sea $B$ una disposición muerta. Vale (E0). Ninguna tabla sirve, ni en $B$ ni en su inversa. En el caso G toda letra desde $x$ está en $I$.

- *$u$ y $v$ son sueltas.* Si no, invertimos $B$ si hace falta: $\ell_1$ está en una pareja $[\ell_1\,w]$. Por (E0), $w\ne\ell_2$. Sirve G6.
- *Toda pareja está en la zona.* Si no, invertimos si hace falta: una pareja $[a\,b]$ está antes de $\ell_1$. Por (E0), sus letras no están en $I$: son menores que $x$. Sirve G8.
- *Sea $[a\,b]$ una pareja, con $a<b$. Si está antes de $x$, $b<\ell_1$. Si está después, $b<\ell_2$.* La pareja está en la zona y no es el bloque de $x$. Si está después de $x$ con $b>\ell_2$, sirve G7. Si está antes con $b>\ell_1$, invertimos y sirve G7.

Entonces toda pareja de $B$ tiene sus dos letras menores que $u$ o que $v$: es liviana. Vale (E1), porque ninguna pareja tiene letras de $I$. Los puntos segundo y tercero son (E2) y (E3).

*Caso L.* Sean $h_1$ y $h_2$ las letras $x$ e $y$, en el orden de sus bloques en $B$. Por (H) están en bloques distintos. Los bloques nombrados son los de $\ell_1$, $h_1$, $h_2$, $\ell_2$ y una pareja.

| Caso | Orden en $B$ y condición | Lugar de cada bloque nuevo | $V$ en cada tramo |
|---|---|---|---|
| L6a | $\ell_1,\,h_1,\,[h_2\,q],\,\ell_2$ | $[u\,v]$ en el de $\ell_1$; $q$ en el de $h_1$; $[x\,y]$ en el bloque $[h_2\,q]$; $g$ en el de $\ell_2$ | $P+\ell_2$; $P-h_1+\ell_2+q$; $P+\ell_2$; $P+g$ |
| L6b | $\ell_1,\,h_1,\,h_2,\,[z\,q],\,\ell_2$ con $x<z<y$ | $[u\,v]$ en el de $\ell_1$; $q$ en el de $h_1$; $z$ en el de $h_2$; $[x\,y]$ en el bloque $[z\,q]$; $g$ en el de $\ell_2$ | $P+\ell_2$; $P-h_1+\ell_2+q$; $P-x-y+\ell_2+q+z$; $P+\ell_2$; $P+g$ |
| L6c | $\ell_1,\,h_1,\,[z\,q],\,h_2,\,\ell_2$ con $x<z<y$ | $[u\,v]$ en el de $\ell_1$; $q$ en el de $h_1$; $[x\,y]$ en el bloque $[z\,q]$; $z$ en el de $h_2$; $g$ en el de $\ell_2$ | $P+\ell_2$; $P-h_1+\ell_2+q$; $P-z+\ell_2+h_2$; $P+\ell_2$; $P+g$ |
| L7 | $[\ell_1\,w],\,h_1,\,h_2,\,\ell_2$ con $w<x$ | $[x\,y]$ en el bloque $[\ell_1\,w]$; $w$ en el de $h_1$; $g$ en el de $h_2$; $[u\,v]$ en el de $\ell_2$ | $P-\ell_1-w+x+y$; $P-\ell_1+h_2$; $P-\ell_1+g$; $P+g$ |
| L8 | $[a\,b],\,\ell_1,\,h_1,\,h_2,\,\ell_2$ con $a<b<x$ | $[x\,y]$ en el bloque $[a\,b]$; $b$ en el de $\ell_1$; $a$ en el de $h_1$; $g$ en el de $h_2$; $[u\,v]$ en el de $\ell_2$ | $P-a-b+x+y$; $P-a-\ell_1+x+y$; $P-\ell_1+h_2$; $P-\ell_1+g$; $P+g$ |
| L9a | $\ell_1,\,h_1,\,h_2,\,[a\,b],\,\ell_2$ con $a<b<x$ y $\ell_2<b$ | $[u\,v]$ en el de $\ell_1$; $a$ en el de $h_1$; $g$ en el de $h_2$; $[x\,y]$ en el bloque $[a\,b]$; $b$ en el de $\ell_2$ | $P+\ell_2$; $P-h_1+\ell_2+a$; $P-x-y+\ell_2+a+g$; $P-b+\ell_2+g$; $P+g$ |
| L9b | $\ell_1,\,h_1,\,[a\,b],\,h_2,\,\ell_2$ con $a<b<x$ y $\ell_2<b$ | $[u\,v]$ en el de $\ell_1$; $a$ en el de $h_1$; $[x\,y]$ en el bloque $[a\,b]$; $g$ en el de $h_2$; $b$ en el de $\ell_2$ | $P+\ell_2$; $P-h_1+\ell_2+a$; $P-b+\ell_2+h_2$; $P-b+\ell_2+g$; $P+g$ |

En L6a, L6b, L6c, L9a y L9b todo tramo sirve por (ii). En L7 y L8 el último tramo sirve por (ii) y los demás por (i). Las comparaciones salen de (O2), con $u,v<x\le h_1,h_2\le y<g$:

- $P+\ell_2$ y $P+g$: una letra agregada, menor o igual que $g$.
- $P-h_1+\ell_2+q$: $\{\ell_2,q\}\preceq\{h_1,g\}$, porque $\ell_2<h_1$ y $q<g$. Lo mismo con $a$ en lugar de $q$.
- $P-x-y+\ell_2+q+z$: $\{\ell_2,z,q\}\preceq\{x,y,g\}$, porque $\ell_2<x$, $z<y$ y $q<g$.
- $P-z+\ell_2+h_2$: $\{\ell_2,h_2\}\preceq\{z,g\}$, porque $\ell_2<z$ y $h_2<g$.
- $P-x-y+\ell_2+a+g$: $\{\ell_2,a,g\}\preceq\{x,y,g\}$, porque $\ell_2<x$ y $a<y$.
- $P-b+\ell_2+g$: $\{\ell_2,g\}\preceq\{b,g\}$, porque $\ell_2<b$.
- $P-b+\ell_2+h_2$: $\{\ell_2,h_2\}\preceq\{b,g\}$, porque $\ell_2<b$ y $h_2<g$.
- L7: $\{\ell_1,w\}\preceq\{x,y\}$, porque las dos son menores que $x$. Después $\ell_1<h_2$ y $\ell_1<g$.
- L8: $\{a,b\}\preceq\{x,y\}$ y $\{a,\ell_1\}\preceq\{x,y\}$, por la misma razón. Después, como en L7.

*Cierre del caso L.* Sea $B$ con (E0). Mostramos: si falla (E1), (E2) o (E3), $B$ es viva.

- *Falla (E1) y $x$ o $y$ está en una pareja.* Invertimos si hace falta: $h_2$ está en una pareja $[h_2\,q]$. Por (H), $q\ne h_1$. Por (E0), el bloque está en la zona: $q$ no es $u$ ni $v$. Sirve L6a.
- *Falla (E1) y $x$ e $y$ son sueltas.* Hay una letra $z$ de $I$, distinta de $x$ y de $y$, en una pareja $[z\,q]$. Por (E0), su bloque está en la zona. Si está después de $h_2$, sirve L6b. Si está entre $h_1$ y $h_2$, sirve L6c. Si está antes de $h_1$, invertimos y sirve L6b.
- *Vale (E1) y falla (E2).* Hay una pareja liviana fuera de la zona. Si contiene a $u$ o a $v$, invertimos si hace falta: es $[\ell_1\,w]$ con $w<x$. Por (E0), $w\ne\ell_2$. Sirve L7. Si no contiene a ninguna, está antes de $\ell_1$ o después de $\ell_2$. Invertimos si hace falta y sirve L8.
- *Valen (E1) y (E2) y falla (E3).* Hay una pareja liviana $[a\,b]$ en la zona, con $a<b$. Si está después de $h_2$, entonces $b>\ell_2$: sirve L9a. Si está antes de $h_1$, $b>\ell_1$: invertimos y sirve L9a. Si está entre las dos, $b>\ell_2$ o $b>\ell_1$: sirve L9b, sin invertir o invirtiendo.

En cada tabla, $E$ es una disposición de $W_c$: tiene los bloques $[u\,v]$ y $[x\,y]$, o $[x\,g]$, y cada otra letra una vez, suelta. En el caso L, $g$ está puesta una vez. $\square$

*Lo que el lema no dice.* La estructura es necesaria, no suficiente: el §6 da ejemplos de disposiciones vivas con (E0) a (E3). El lema no limita las parejas con una letra pesada.

*Dónde hace falta (H) (observación del revisor).* En el caso L, (H) sobra: si $[x\,y]$ es un bloque de $B$, entonces $B$ es viva. Prueba. Si $u$ y $v$ comparten bloque, $E$ es $B$ con las otras parejas abiertas y $g$ al final: todo prefijo de $B$ es prefijo de $E$. Si no, $E$ tiene $[u\,v]$ en el lugar de $\ell_1$ y $g$ en el de $\ell_2$. El bloque $[x\,y]$ y las demás letras quedan en su lugar. Los tramos dan $V=P$, $V=P+\ell_2$ y $V=P+g$. Los dos últimos sirven por (ii). $\square$ El argumento es del revisor. El autor lo repitió a mano. El revisor lo comprobó en 79 800 pares con $c=8$. En el caso G, (H) hace falta. Ejemplo del revisor con $c=5$: $W_4$ con $\{0,3\}$, la cima $\{1,2\},\{3,4\}$ y $B=1\;[0\,3]\;2$. $B$ es muerta y la letra 3 no es suelta: falla (E1).

## 4. La Proposición K y el Teorema A

**Proposición K (criterio de salida; a mano).** Supongamos que las parejas de $W_c$ están separadas y que vale (H). Sea $B$ una continuación de $C$, muerta. Supongamos que alguna letra de $I$ está antes de todo bloque con una letra pesada. Entonces $C$ tiene una continuación viva. Lo mismo vale si alguna letra de $I$ está después de todo bloque con una letra pesada.

Si $B$ no tiene letras pesadas, la hipótesis vale siempre.

*Prueba.* Sea $A$ el conjunto de los bloques de $B$ anteriores a todo bloque con una letra pesada. Si no hay letras pesadas, $A$ tiene todos los bloques. Sea $b$ la letra más pesada de $A$.

- *$b\in I$.* $A$ tiene una letra de $I$, así que $b\ge x$. Si hay letras pesadas, $b$ no lo es: $b\le y$. Si no las hay, $b$ es la letra más pesada de $B$: es $n$, y $n\le y$ o estamos en el caso G. En los dos casos $b\in I$.
- *$b$ cumple la condición 1 del Lema I.* $b$ es suelta por (E1). Toda letra anterior a $b$ está en $A$: pesa menos.
- *Hay letras antes de $b$.* Por (E0), el bloque de $b$ está en la zona: $\ell_1$ está antes.
- *La letra más pesada anterior a $b$ es suelta.* Sea $a$ esa letra. Supongamos que está en una pareja. Esa pareja está en $A$: no tiene letras pesadas. Por (E1) es liviana. Por (E2) está en la zona. Sea $h$ la primera de las letras $x$ e $y$ en $B$; en el caso G, $h=x$. Si la pareja está antes de $h$, sus letras pesan menos que $\ell_1$, por (E3). Pero $\ell_1$ está antes de $b$: contradice que $a$ sea la más pesada. Si la pareja está después de $h$, entonces $h$ está antes de $b$, y $h\ge x>a$: otra contradicción.

El Lema I da $B'$, con $a$ y $b$ cambiadas de lugar, y $C\to B'$. Si $B'$ es viva, terminamos. Si no, $B'$ es una continuación muerta de $C$. Sus bloques con letras pesadas no cambiaron de lugar: el conjunto $A$ de $B'$ ocupa los mismos lugares y tiene las mismas letras. Entonces $b$ es otra vez la letra de la prueba, y está en un bloque anterior al de antes. Repetimos. La cantidad de bloques anteriores a $b$ baja en cada paso. El proceso termina, y solo termina en una continuación viva.

La segunda forma sale de la inversión: invertimos $C$ y $B$, aplicamos la primera forma e invertimos la continuación hallada. $\square$

**Teorema A (pareja pesada alta; a mano).** Sea $c\ge4$. Supongamos que $W_c$ tiene exactamente dos parejas. Sea $y$ la más pesada de sus cuatro letras y $x$ su compañera. Supongamos que $y\ge c-3$ y que vale (H). Entonces toda disposición $C$ de $W_{c-2}$ con continuación en $W_{c-1}$ tiene una cadena $C\to B\to E$.

*Prueba.* Sea $B$ una continuación de $C$. Si es viva, terminamos. Si es muerta, las parejas están separadas, por el punto 1 del Lema P, y $\{x,y\}$ es la pesada.

- *$y=c-1$ o $y=c-2$.* $B$ no tiene letras pesadas. Vale la hipótesis de la Proposición K, porque $x\in I$.
- *$y=c-3$.* La única letra pesada es $n$. La letra $y$ es suelta, por (E1). Su bloque está antes o después del bloque de $n$. Vale una de las dos formas de la hipótesis.

La Proposición K da una continuación viva. $\square$

*Dos ejemplos.* El [control](control_pareja_alta.py) los comprueba dentro de sus recorridos.

- *Caso G, $c=8$.* $W_6$ y $W_7$ no tienen parejas. $W_8$ tiene $\{1,3\}$ y $\{6,7\}$. Sea $C=1\;2\;0\;5\;3\;4$. La continuación $B=0\;4\;1\;6\;3\;5\;2$ es muerta: la letra 6 está entre 1 y 3. La letra más pesada anterior a 6 es 4. El cambio da $B'=0\;6\;1\;4\;3\;5\;2$. Es viva: sigue $E=0\;[6\,7]\;[1\,3]\;2\;4\;5$.
- *$y=c-3$ con $n$ en una pareja, $c=7$.* $W_5$ no tiene parejas. $W_6$ tiene $\{2,5\}$. $W_7$ tiene $\{0,1\}$ y $\{3,4\}$. Sea $C=0\;1\;2\;3\;4$. La continuación $B=0\;3\;4\;1\;[2\,5]$ es muerta. La letra $b=4$ está antes del bloque de $n=5$. Dos cambios dan $0\;4\;3\;1\;[2\,5]$ y $4\;0\;3\;1\;[2\,5]$. La última es viva: sigue $E=[3\,4]\;[0\,1]\;2\;5\;6$.

## 5. Consecuencias

Usamos las palabras de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1: pila, sistema bueno, primer prefijo malo. La numeración sigue la de las notas anteriores.

**Consecuencia 11.** Sea un prefijo del orden puro con cima $c$ en exactamente dos ternas. Sea $y$ el punto más pesado de esas ternas, sin contar a $c$. Supongamos $y\ge c-3$. Si el prefijo anterior admite pila, el prefijo admite pila.

*Prueba.* La pila del prefijo anterior termina en $C$, $B$. Entonces $C$ tiene continuación. Las palabras cumplen (H). El Teorema A da una cadena $C\to B'\to E$. Cambiamos $B$ por $B'$ y agregamos $E$. Las transiciones anteriores no cambian. $\square$

Entonces, en un primer prefijo malo con la cima en exactamente dos ternas, esas ternas no usan los puntos $c-1$, $c-2$ ni $c-3$. Antes se sabía que las parejas están separadas (Lema P).

**Consecuencia 12 (forma de una falla de dos pasos).** Supongamos que $W_c$ tiene exactamente dos parejas. Sea $y$ la más pesada de sus cuatro letras y $x$ su compañera, como en el Teorema A. Supongamos (H). Sea $C$ una falla de dos pasos. Entonces las parejas están separadas, $y\le c-4$, y toda continuación $B$ de $C$ cumple (E0) a (E3) y está *rodeada*: tiene una letra pesada antes de toda letra de $I$ y otra después de toda letra de $I$.

Sale del Lema P, del Lema E, de la Proposición K y del Teorema A.

**Qué queda para «la cima en tres ternas o más».** Juntamos las consecuencias 6, 9, 11 y 12. Sea un primer prefijo malo con la cima en exactamente dos ternas $\{u,v,c\}$ y $\{x,y,c\}$. Entonces:

- las parejas están separadas, y sus cuatro puntos son menores o iguales que $c-4$;
- $W_{c-1}$ tiene tres parejas o más, o tiene dos y $W_{c-2}$ tiene alguna;
- toda pila del prefijo anterior termina en $C$, $B$, con $C$ una falla de dos pasos: toda continuación de $C$ es muerta y está rodeada.

No sabemos si ese caso existe. El lema de tres pasos lo excluiría.

## 6. Límites, datos e intentos descartados

**El Lema I no permite cambios en las fallas de la familia $F$ (dato hasta $c=10$).** Ejemplo con $c=7$: $W_6$ tiene $\{0,4\}$ y $\{1,5\}$, $W_7$ tiene $\{0,1\}$ y $\{2,3\}$, y $B=[0\,4]\;2\;3\;[1\,5]$. Las letras pesadas son 4 y 5. La 4 está antes de 2 y 3; la 5, después. $B$ está rodeada. Ninguna letra suelta de $B$ pesa más que todas las anteriores, ni más que todas las posteriores: el Lema I no permite ningún cambio. El revisor lo comprobó en toda continuación de toda falla publicada de $F$: 48, 1296, 40 320 y 1 587 840 continuaciones con $c=7$, 8, 9 y 10. No está probado para todo $c$. Fuera de $F$ es distinto. Las 144 fallas nuevas de $c=10$ tienen 1304 continuaciones, y el Lema I permite un cambio en cada una. El cambio lleva a otra continuación muerta.

**Un cambio conserva «rodeada» (a mano; argumento del revisor, repetido por el autor).** Todo cambio del Lema I lleva una disposición rodeada a una disposición rodeada. Prueba. Sea $B$ rodeada. Sea $Q$ el primer bloque de $B$ con una letra pesada. $Q$ está antes de toda letra de $I$. Sea $(a,b)$ un cambio de la forma directa.

- *$b$ está después de $Q$.* Entonces $b$ pesa más que una letra pesada: es pesada. La letra $a$ también: es la más pesada anterior. El cambio cambia dos letras pesadas entre sí. Los lugares con letras pesadas no cambian. Las letras de $I$ no se mueven.
- *$b$ es el bloque $Q$.* Toda letra anterior está antes de toda letra de $I$ y no es pesada. Entonces $a<x$. La letra pesada $b$ pasa a un lugar anterior. Las letras de $I$ no se mueven.
- *$b$ está antes de $Q$.* Entonces $a$ y $b$ son menores que $x$. El cambio no mueve letras de $I$ ni letras pesadas.

En los casos segundo y tercero no se mueve la letra pesada posterior a $I$. La forma invertida es simétrica. $\square$

**El Lema I salva algunas disposiciones rodeadas (dato del revisor).** Una disposición rodeada puede ser viva. Un cambio del Lema I puede llevar una $B$ muerta y rodeada a una $B'$ viva y rodeada. Ejemplo con $c=8$: $W_6$ y $W_7$ sin parejas, $W_8$ con $\{1,2\}$ y $\{3,4\}$, $C=0\;1\;5\;3\;4\;2$ y $B=0\;1\;5\;3\;4\;2\;6$. $B$ es muerta y está rodeada. La letra 1 pesa más que la anterior, 0. El cambio da $B'=1\;0\;5\;3\;4\;2\;6$. Es viva: sigue $E=[1\,2]\;5\;6\;7\;0\;[3\,4]$. Los pares de $B$ muerta y rodeada y cima, con (H), son 72, 2080 y 41 988 con $c=7$, 8 y 9. Llegan a una viva por cadenas de cambios del Lema I: 0, 208 y 7452. La Proposición K no cubre las disposiciones rodeadas. En una falla de dos pasos el Lema I no salva ninguna: ahí toda continuación es muerta.

**Las dos condiciones del Lema I hacen falta (ejemplos hallados por cómputo, comprobados a mano).**

- *Condición 2.* $C=0\;1\;2$ y $B=0\;[1\,2]\;3$, con $n=3$. La letra más pesada anterior a 3 es 2, que está en una pareja. Cambiar 3 con 0 da $3\;[1\,2]\;0$. El prefijo $\{0,1\}$ de $C$ queda sin servidor: $\{1,2,3\}\not\preceq\{0,1,3\}$.
- *Condición 1.* $C=0\;3\;1\;2$ y $B=1\;3\;2\;0\;4$, con $n=4$. La letra 2 no pesa más que la 3, anterior. Cambiarlas da $1\;2\;3\;0\;4$. El prefijo $\{0,3\}$ queda sin servidor.
- *Letras en parejas (datos del revisor, $c=7$).* El lema no vale si $a$ está en una pareja y se cambia el bloque entero: $C=0\;1\;2$, $B=3\;0\;[1\,2]$, forma invertida, $B'=[1\,2]\;0\;3$. Tampoco si $b$ está en una pareja: $C=0\;1$, $B=0\;[1\,2]$, $B'=[1\,2]\;0$.

**La estructura del Lema E no es suficiente (dato del control).** Con $c=7$ hay 3608 pares de una disposición y una cima con (E0) a (E3) en el caso G, y 72 son vivas. En el caso L son 1868 y 160 vivas. Dos ejemplos: $B=1\;5\;[2\,3]\;0\;4$ con la cima $\{1,4\},\{5,6\}$ sigue en $E=0\;2\;3\;[5\,6]\;[1\,4]$; y $B=0\;1\;3\;4\;2\;5$ con la cima $\{0,2\},\{3,4\}$ sigue en $E=[0\,2]\;5\;6\;1\;[3\,4]$. Con $c\le6$ la estructura es exacta: ninguna disposición con (E0) a (E3) es viva.

**Disposiciones rodeadas y fallas (dato del control, $c=7$).** El control recorre toda $C$ con toda palabra, sin pedir compatibilidad con $W_{c-2}$. Cuenta ternas: una $C$, una continuación muerta $B$ y una cima. Halla 2 122 920. En 29 628 la $B$ está rodeada, siempre con $y=3$. Halla 24 fallas de dos pasos, contadas por $C$, palabra $W_{c-1}$ y cima, todas con $y=3=c-4$. Los pares distintos de $C$ y cima son 12: cada uno aparece con dos palabras $W_6$.

- 16 vienen de sistemas de ternas. Son la familia $F$ de Once puntos, §7.
- 8 tienen la pareja $\{0,1\}$ en $W_5$ y en $W_7$. No vienen de un sistema de ternas: dos ternas compartirían dos puntos. Ejemplo: $W_5$ con $\{0,1\}$, $W_6$ con $\{0,4\},\{1,5\}$, $W_7$ con $\{0,1\},\{2,3\}$ y $C=[0\,1]\;2\;3\;4$.

Entonces el enunciado «toda falla de dos pasos tiene $W_{c-2}$ sin parejas» es falso con palabras abstractas. En sistemas de ternas vale hasta $c=10$ (Once puntos, §7; dato). Una prueba tendría que usar la compatibilidad de $W_{c-2}$ con $W_c$.

**Intentos descartados (exploración sin control público).**

- *Sacar a $n$ de la zona.* Enunciado: si $n$, $u$ y $v$ son sueltas en $W_{c-1}$ y $C$ tiene continuación, hay una continuación con $n$ fuera de la zona. No halló fallas hasta $c=8$. Falla con $c=9$ (dato del revisor: 64 casos, todos con dos parejas en $W_8$). El Teorema A no lo contradice: su continuación viva puede tener a $n$ dentro de la zona.
- *Mover un solo bloque vecino.* El ejemplo del caso G del §4 lo descarta. $C$ tiene 4208 continuaciones y 2764 son vivas. Ninguna viva está a uno o dos cambios de bloques vecinos de $B$. Hay cuatro a tres cambios; $B'$ es una.
- *La letra nueva en una punta.* Enunciado: si $n$ es suelta, alguna continuación tiene a $n$ primera o última. No falla hasta $c=7$. Falla con $c=8$, con dos o tres parejas en $W_{c-1}$ (dato del revisor: 3552 casos). Sin parejas en $W_{c-1}$ vale siempre: es el ejemplo de uso del §2. Con exactamente una pareja y $n$ suelta también vale. Si la pareja está después de $n$, el ejemplo de uso lleva a $n$ al primer lugar. Si está antes, la forma invertida la lleva al último. El argumento es del revisor.

## 7. Controles

- [control_pareja_alta.py](control_pareja_alta.py): `python3 -B control_pareja_alta.py`. No importa otros controles. Pide Python 3.10 o posterior. Tiene cuatro partes.
  - *Parte 0.* Compara su búsqueda de continuaciones con la definición literal de transición, hasta $c=6$.
  - *Parte 1.* Lema I. Recorre toda transición $C\to B$, con todo emparejamiento en las dos palabras. Aplica cada cambio que el lema permite, en las dos formas. Comprueba $C\to B'$ con la definición literal.
  - *Parte 2.* Lema E. Recorre toda $B$ con (E0) y toda cima con (H). Comprueba que hay construcción si y solo si falla (E1), (E2) o (E3). Arma la $E$ de la tabla y comprueba $B\to E$ con la definición literal. Hasta $c=7$ busca además si las $B$ con la estructura son vivas.
  - *Parte 3.* Proposición K y Teorema A. Recorre toda $C$, toda continuación muerta y toda cima con (H). Comprueba (E0) a (E3). Si vale la hipótesis de la Proposición K, corre el proceso en cada forma que valga. Cada paso tiene que ser un cambio del Lema I, dar una continuación de $C$ y terminar en una viva. Con $y\ge c-3$ la hipótesis tiene que valer siempre. Cuenta las rodeadas y las fallas de dos pasos.
- [Registro](control_pareja_alta.log). Sin argumentos, las partes 1 y 3 llegan a $c=7$ y la parte 2 a $c=8$. Tarda algo más de un minuto.

| Parte | $c$ | Casos | Fallas |
|---|---|---|---|
| 1 | 7 | 957 332 transiciones y 1 573 092 cambios | 0 |
| 2, caso G | 8 | 141 288 con (E0); 98 908 con construcción; 42 380 con la estructura | 0 |
| 2, caso L | 8 | 100 896 con (E0); 68 424 con construcción; 32 472 con la estructura | 0 |
| 3 | 7 | 2 122 920 ternas de $C$, $B$ muerta y cima; 3 975 138 procesos | 0 |

En la parte 3, una terna con las dos formas de la hipótesis cuenta dos procesos. El más largo tiene 4 cambios.

## 8. Revisión

Revisó otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión separada. Ningún humano revisó la nota ni la revisión. El informe es [REVISION_DOS_PASOS_PAREJA_ALTA.md](REVISION_DOS_PASOS_PAREJA_ALTA.md). Sus programas y registros están en [revision_dos_pasos_pareja_alta](revision_dos_pasos_pareja_alta/).

**Independencia.** El revisor no leyó el control ni su registro. Escribió sus programas desde el texto de la nota: varios en Python y un motor en C++. Programó las diez construcciones del Lema E desde las tablas. Límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.

**Qué revisó a mano.** Los hechos (O1) a (O3), el Lema I, las diez filas del Lema E y sus dos cierres, la Proposición K, el Teorema A y las Consecuencias 11 y 12. No halló errores en los enunciados del cuerpo ni en las pruebas.

**Qué repitió por cómputo.**

- Todas las cifras de los §4, §6 y §7. Ninguna difiere.
- Lema I: sin fallas hasta $c=9$. Con $c=9$ son 4 412 837 164 transiciones y 8 838 004 956 cambios.
- Lema E: las diez construcciones hasta $c=8$, con la definición literal. Por fuerza bruta, toda $B$ muerta con (H) cumple (E0) a (E3) hasta $c=9$.
- Proposición K: sin errores con $c=8$ por ternas y con $c=9$ por pares de $B$ y cima. El proceso más largo tiene 6 cambios.
- Teorema A por búsqueda directa: sin fallas hasta $c=9$. Son 4 756 024 322 casos con $c=9$.
- Fallas de dos pasos: 24, 216 y 1728 con $c=7$, 8 y 9, con palabras abstractas. De sistemas de ternas son 16, 144 y 1152. Coinciden línea por línea con la lista publicada.
- Las fallas publicadas, hasta $c=10$, cumplen la Consecuencia 12.

**Objeciones.** Hizo 7: dos de gravedad media y cinco menores. Ninguna toca un teorema. Están aplicadas.

1. *Media.* La tercera condición del Lema I salía de la primera. El lema quedó con dos condiciones. El tercer ejemplo del §6 no aislaba esa condición: quedó borrado.
2. *Media.* El Resumen enunciaba el Lema E, la Proposición K, el Teorema A y la Consecuencia 12 sin (H). Sin (H) el Lema E es falso. El cuerpo siempre pidió (H).
3. *Menor.* (H) sobra en el caso L: está en el §3. La definición de (H) ya no supone parejas separadas.
4. *Menor.* La frase «para las disposiciones rodeadas hace falta otra idea» decía más que los datos. El §6 da ahora el enunciado preciso y el ejemplo del revisor.
5. *Menor.* «El Lema I no mueve nada en la familia $F$» se mostraba en una sola disposición. Ahora dice su alcance: dato hasta $c=10$.
6. *Menor.* El antecedente describía mal el Lema S. Faltaba citar la Proposición U.
7. *Menor.* Las 24 fallas estaban mal nombradas: son ternas de $C$, palabra $W_{c-1}$ y cima.

**Datos del revisor que la nota no usa.** Son de sus programas. Nadie los repitió.

- *Teorema A sin (H).* No halló fallas hasta $c=9$. El caso que decide es el caso G sin (H): 862 775 034 casos con $c=9$. No hay prueba: sin (H) falla (E1).
- *El Teorema A no vale con $y=c-4$.* Las 24 fallas de $c=7$ tienen $y=3$.
- *Las filas valen sin el cierre.* Cada fila del Lema E sirve siempre que vale su columna «Orden en $B$ y condición», sin pedir (E0). Lo comprobó hasta $c=8$.

**Qué no revisó.** No leyó el control. No corrió $c=10$ por búsqueda propia. No revisó las pruebas de los resultados citados. Nadie revisó sus argumentos a mano de las objeciones 3 y 4 ni el de «la letra nueva en una punta»; el autor repitió los dos primeros.

**Cambios posteriores a la revisión.** El revisor leyó la versión de 264 líneas. Los cambios posteriores son los de esta lista de objeciones. Nadie los revisó.
