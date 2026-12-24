# Anclaje general de las parejas de $W_{c-1}$

24 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch.

Ningún humano revisó este texto. No hay prueba general. Tiene revisión independiente por IA: [REVISION_ANCLAJE_GENERAL.md](REVISION_ANCLAJE_GENERAL.md). Sus hallazgos se aplicaron.

## Alcance

- El modelo es el de [La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md). Usa el orden por peso puro y la pila de un lado.
- La pregunta viene del punto 12 de [la continuación del 22 de diciembre](CONTINUAR_22.md). Pide extender el anclaje a otras parejas de $W_{c-1}$.
- La nota mira el primer paso $C\to B$. El segundo paso entra en el §3, el §6 y el §7.
- Toda cifra sale del registro [anclaje.log](anclaje.log). Cito sus secciones como «registro, §k».
- El programa del registro es [control_anclaje.cpp](control_anclaje.cpp). Es determinista.

## Resumen

Estados. «A mano» es una prueba escrita y candidata: tiene revisión por IA y ninguna humana. «Asistido por cómputo» es un recorrido completo de un caso finito. «Visto en datos» es un patrón sin prueba.

| resultado | estado | control |
|---|---|---|
| Hecho del complemento y Hecho de subir una letra (§1) | a mano; tienen antecedentes | — |
| Lema del anclaje general (§2) | a mano; reescribe el criterio de parejas del puente | registro, §1 |
| Lema del canje (§3) | a mano; con $c-3$ y $c-2$ sueltas, es el caso $b=n$ del Lema I | registro, §2 |
| Proposición de cada nivel (§4) | a mano | registro, §1 |
| Corolario de las pesadas juntas, partes 1 a 5 (§5) | a mano | registro, §3 y §5 |
| Un orden da la unión con $\{c-5,c-3\}$ y $\{c-5,c-2\}$ (§5.3) | a mano | registro, §3 |
| Parte 4 del corolario con $k=4$ y $b\le a+2$ (§8.3) | visto en datos, $c\le10$ | registro, §3 |
| Método de un paso contra el motor, ventanas $(1,4)$ (§6) | asistido por cómputo; $c$ de 8 a 11, parejas del §6 | registro, §5 |
| Independencia del orden en las familias del corolario (§6) | visto en datos, $c\le11$ | registro, §5 |
| Cuentas de ventanas $(1,4)$ con $c=11$ y $c=12$ (§6) | asistido por cómputo; cotas inferiores | registro, §5 |
| Fallas con la pareja $\{c-5,c-4\}$ en $c=11$ y $c=12$ (§7) | asistido por cómputo; una falla por fuerza bruta literal en cada $c$ | registro, §5 y §6 |
| Siete reglas que fallan (§8.1) | contraejemplos por cómputo; con una pareja, reglas 1 a 6 a mano | registro, §1 y §6 |
| Pesadas separadas: sin lista máxima por clase (§8.2) | visto en datos, $c\le9$; contraejemplo | registro, §4 |

En pocas palabras:

- Toda pareja de $W_{c-1}$ cae en el lugar de una letra pesada de $C$. Antes de ese lugar, $B$ y $C$ tienen las mismas livianas.
- Las letras $c-3$ y $c-2$ son intercambiables en $B$, en el primer paso.
- Con una sola pareja, aparece cada nivel posible.
- Sea $W_{c-1}$ con una sola pareja. Con las pesadas juntas, $R$ decide si toda su familia es cerrada. Con $k\le3$, el primer paso de $R$ es explícito.
- Con las pesadas separadas no hallé una reducción.
- Un dato de *La cima en cuatro ternas*, §4.2, no sigue con $c=11$ y $c=12$.

## 1. Marco

Uso las definiciones de [La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md), §1. Las repito en breve.

- Las letras son $0,\dots,c-1$, de menor a mayor peso.
- Escribo $n=c-2$: es la letra nueva de $C\to B$. Escribo $m=c-2$: es el tamaño de $C$.
- $C$ es una lista de $W_{c-2}$: un orden de $0,\dots,c-3$. Tiene $m$ letras.
- $C_h$ es el conjunto de las primeras $h$ letras de $C$.
- $B$ es una disposición de $W_{c-1}$. Tiene las letras $0,\dots,n$.
- *Servir.* Sea $P$ un prefijo del origen, y $V$ uno del destino. Regla (i): $|V|=|P|$ y $P\preceq V$. Regla (ii): $|V|=|P|+1$ y $V\preceq P\cup\{g'\}$. En $C\to B$, la letra nueva $g'$ es $n$.
- *Transición, continuación, cadena, cerrada, falla, ventana, final y compatibles:* como en esa nota.
- *Forma simétrica* ([el puente](DOMINANCIA_DE_UN_LADO.md), §3). Invertir las disposiciones conserva las transiciones. Intercambia las reglas (i) y (ii).

**Umbrales.** $N_\theta(X)$ es la cantidad de letras de $X$ que pesan $\theta$ o más. Sean $X$ e $Y$ del mismo tamaño. Entonces $X\preceq Y$ si y solo si $N_\theta(X)\le N_\theta(Y)$ para todo $\theta$.

*Prueba.* Sean $x_r$ e $y_r$ las letras $r$-ésimas mayores de $X$ y de $Y$. Vale $N_\theta(X)\ge r$ si y solo si $x_r\ge\theta$. Entonces las dos condiciones dicen $x_r\le y_r$ para todo $r$. $\square$

**Hechos del orden de Gale.** (G1) y (G2) son los de esa nota, §1. Agrego dos, con sus antecedentes.

- **Hecho del complemento (a mano).** Sean $X,Y\subseteq U$ del mismo tamaño. Entonces $X\preceq Y$ si y solo si $U\setminus Y\preceq U\setminus X$. *Prueba.* Vale $N_\theta(U\setminus X)=N_\theta(U)-N_\theta(X)$. $\square$ *Antecedente:* [La cima en tres ternas](CIMA_TRES_TERNAS.md), §1, «Complementos». Usa esa cuenta con las reglas (i) y (ii).
- **Hecho de subir una letra (a mano).** Sean $z\in X$ y $z'\notin X$, con $z<z'$. Entonces $X\preceq(X\setminus\{z\})\cup\{z'\}$. *Prueba.* Ningún $N_\theta$ baja. $\square$ *Antecedente:* lo contiene (O2), de [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §1.

Una consecuencia. Sea $U_{\min j}$ el conjunto de las $j$ letras menores de $U$. Sea $Z\subseteq U$ con $j$ letras. Entonces $U_{\min j}\preceq Z$. Cada letra de $U_{\min j}\setminus Z$ pesa menos que cada letra de $Z\setminus U_{\min j}$. Se pasa de uno al otro subiendo letras. También sale de (O2).

**Reglas forzadas** (esa nota, §1). Sea $C\to B$. Sea $[a\,b]$ un bloque de $B$, después del prefijo $V$. Sea $h=|V|$. Los puntos 1 y 2 dan dos condiciones. Uso los nombres de esa nota:

- *regla forzada (i)*, punto 1 con $P=C_h$: $C_h\preceq V$;
- *regla forzada (ii)*, punto 2 con $P=C_{h+1}$: $V\cup\{a,b\}\preceq C_{h+1}\cup\{n\}$.

Son el *criterio de parejas* del [puente](DOMINANCIA_DE_UN_LADO.md), §4. La regla forzada (i) es su condición (L). La regla forzada (ii) es su condición (R), por el Hecho del complemento en $\{0,\dots,n\}$.

El prefijo $C_{h+1}$ existe. $B$ tiene $m+1$ letras, y el bloque ocupa los lugares $h+1$ y $h+2$. Entonces $h+1\le m$.

**Los anclajes publicados.** Esa nota tiene cuatro resultados sobre una pareja de $W_{c-1}$.

- El Lema de anclaje (§3.3) trata la pareja $\{c-3,c-2\}$.
- El Corolario A (§3.4) baja esa pareja a una lista por partición.
- El Lema de anclaje doble (§3.5) trata la pareja $\{c-4,c-3\}$.
- El Corolario B (§3.6) baja esa pareja a una lista por partición.

Esta nota extiende los cuatro a toda pareja. No los usa en las pruebas: los recupera como casos.

**Notación.** Fijo una pareja $\{a,b\}$ de $W_{c-1}$, con $a<b\le n$.

- *Livianas:* $L=\{0,\dots,a-1\}$.
- *Pesadas de $C$:* $H=\{a,\dots,c-3\}$. Escribo $k=|H|=c-2-a$.
- *Pesadas sueltas de $B$:* $S=\{a,\dots,n\}\setminus\{a,b\}$. Tiene $k-1$ letras.
- *Nivel* de la pareja en $C\to B$: la cantidad $t$ de pesadas de $C$ en $C_h$. No uso «ancla»: [ANCLAS.md](ANCLAS.md) llama así a una letra suelta.

## 2. Lema del anclaje general

**Lema del anclaje general (a mano; todo $c$).** Sea $\{a,b\}$ una pareja de $W_{c-1}$, con $a<b\le n$. $W_{c-1}$ puede tener otras parejas. Sea $C\to B$. Sea $V$ el prefijo de $B$ anterior a $[a\,b]$, y $h=|V|$. Sea $x$ la letra de $C$ en el lugar $h+1$. Sean $V_H=V\setminus L$ y $C_H=C_h\setminus L$. Entonces:

1. $x\ge a$: el bloque empieza en el lugar de una pesada de $C$.
2. $V\cap L=C_h\cap L$: antes del bloque, $B$ tiene las livianas de $C_h$.
3. $C_H\preceq V_H$ y $V_H\cup\{a,b\}\preceq C_H\cup\{x,n\}$.

Recíprocamente, las partes 1, 2 y 3 dan las reglas forzadas (i) y (ii).

*Prueba.* Sea $D_\theta=N_\theta(V)-N_\theta(C_h)$. Vale $C_{h+1}=C_h\cup\{x\}$. Las letras $a$ y $b$ no están en $V$. La letra $n$ no está en $C$. Por los umbrales, las reglas forzadas dicen esto, para todo $\theta$:

- regla forzada (i): $D_\theta\ge0$;
- regla forzada (ii): $D_\theta\le[x\ge\theta]+[n\ge\theta]-[a\ge\theta]-[b\ge\theta]$.

*Umbrales $\theta\le a$.* El lado derecho de la regla forzada (ii) vale $[x\ge\theta]-1\le0$. Entonces $D_\theta=0$ y $x\ge\theta$. Con $\theta=a$ sale la parte 1. Sea $z<a$. Restamos los umbrales $z$ y $z+1$: $[z\in V]=[z\in C_h]$. Sale la parte 2.

*La parte 3.* Por la parte 2, $|V_H|=|C_H|$. Con $\theta\le a$, cada lado de la parte 3 cuenta todas sus letras. Usamos $x\ge a$. Los tamaños son iguales: la parte 3 vale en esos umbrales. Sea $\theta>a$. Ahí $N_\theta(V)=N_\theta(V_H)$ y $N_\theta(C_h)=N_\theta(C_H)$. La primera desigualdad de la parte 3 es $D_\theta\ge0$. La segunda es $D_\theta\le[x\ge\theta]+[n\ge\theta]-[b\ge\theta]$. Como $[a\ge\theta]=0$, son las reglas forzadas en ese umbral. Sale la parte 3.

*Vuelta.* Supongamos las partes 1, 2 y 3. Con $\theta\le a$, las partes 1 y 2 dan $D_\theta=0$ y $x\ge\theta$. Entonces las dos reglas forzadas valen en esos umbrales. Con $\theta>a$, valen por la parte 3. $\square$

*Lectura.* Sea $t=|C_H|$, el nivel. El bloque cae en el lugar de la pesada número $t+1$ de $C$. Hay a lo sumo $k$ niveles.

*Antecedentes.* Busqué con `grep -rn --include='*.md'` los patrones `'anclaje'`, `'ancla'` y `'mismas letras menores'`. «Ancla» nombra otra cosa: ver *Nivel*, en el §1. Las partes 1 y 2 usan el argumento de dos pruebas publicadas.

- [El tipo T](TIPO_T.md), §4, «Rigidez»: el mismo argumento, con la pareja $[r\,n]$.
- [Tipo L: tres pasos](TRES_PASOS_TIPO_L.md), §5, «Lema X»: el mismo argumento, en otro paso.

Las reglas forzadas son el criterio de parejas del [puente](DOMINANCIA_DE_UN_LADO.md), §4. El lema reescribe ese criterio para una pareja, en términos de $C$. No hallé esa reescritura ni el enunciado general.

### 2.1 Casos (a mano)

- *$\{c-3,c-2\}$, con $k=1$.* Solo hay $t=0$. Entonces $x=c-3$ y $V=C_h$. Es el Lema de anclaje.
- *$\{c-4,c-3\}$, con $k=2$ y $S=\{n\}$.* Con $t=0$: $V=C_h$, y $x$ es la primera pesada de $C$. Con $t=1$: $V_H=\{n\}$, y $x$ es la segunda. Son las dos formas del Lema de anclaje doble.
- *$\{c-4,c-2\}$, con $k=2$ y $S=\{c-3\}$.* Con $t=0$: $V=C_h$. Con $t=1$: $V=(C_h\cap L)\cup\{c-3\}$. Si $c-4$ va antes que $c-3$ en $C$, $V$ cambia $c-4$ por $c-3$. Es nuevo.
- *Varias parejas.* El lema vale para cada una. Dos bloques no empiezan en el mismo lugar. Ejemplo: sean $\{c-3,c-2\}$ y $\{c-5,c-4\}$ dos parejas. El bloque $[c-3\;\,c-2]$ empieza en el lugar de $c-3$. Entonces $[c-5\;\,c-4]$ empieza en el lugar de $c-5$ o de $c-4$.

### 2.2 Control (registro, §1)

El control recorre toda palabra $W_{c-1}$ con $i$ parejas, toda lista y toda continuación. La búsqueda aplica la definición de servir, prefijo por prefijo. Cada continuación da una terna $(C,B,\text{pareja})$ por pareja.

| $c$ | $i$ | palabras $W_{c-1}$ | violaciones del lema |
|---|---|---|---|
| 6, 7, 8, 9 | 1 | 10, 15, 21, 28 | 0 |
| 6, 7, 8, 9 | 2 | 15, 45, 105, 210 | 0 |
| 7, 8 | 3 | 15, 105 | 0 |
| 10 | 1 | $\{6,8\}$, $\{5,6\}$ y $\{2,8\}$ | 0 |

El registro repite cuentas publicadas. Con $\{c-3,c-2\}$ hay 96, 1520, 35 776 y 1 165 408 ternas, con $c$ de 6 a 9. Con $\{c-4,c-3\}$ hay 192, 3040, 71 552 y 2 330 816. Son las de esa nota, §3.3 y §3.5.

*Reparto por nivel.* En todo renglón del registro, los niveles $t$ y $k-1-t$ tienen la misma cuenta. Lo explica la forma simétrica. Invertir $C$ y $B$ lleva el nivel $t$ al nivel $k-1-t$. Ejemplo con $c=9$ y $\{c-5,c-4\}$: $t=0$, 1 y 2 tienen 1 267 212, 638 016 y 1 267 212 ternas.

## 3. Lema del canje

**Lema del canje (a mano; todo $c$).** Sea $\sigma$ el cambio de nombre de las letras $c-3$ y $c-2$. Sea $C$ una lista y $B$ una disposición de $W_{c-1}$. Entonces $C\to B$ si y solo si $C\to\sigma(B)$. Aquí $\sigma(B)$ es una disposición de $\sigma(W_{c-1})$.

*Prueba.* Sea $X\subseteq\{0,\dots,n\}$. Con $\theta\le c-3$, las dos letras cuentan en $N_\theta$. Entonces $N_\theta(\sigma X)=N_\theta(X)$. Con $\theta>n$, los dos valen 0. Solo difiere el umbral $\theta=n$. Ahí la desigualdad vale siempre:

- regla (i): $N_n(C_h)=0$;
- regla (ii): $N_n(C_h\cup\{n\})=1$, y el servidor tiene a lo sumo una letra de peso $n$.

Además, $\sigma$ lleva cada prefijo de $B$ a un prefijo de $\sigma(B)$ del mismo tamaño. $\square$

*Consecuencias.*

- $C$ tiene las mismas continuaciones en $W_{c-1}$ y en $\sigma(W_{c-1})$, con las dos letras cambiadas.
- $\sigma$ lleva $\{c-4,c-3\}$ a $\{c-4,c-2\}$. El caso $\{c-4,c-2\}$ del §2.1 sale del Lema de anclaje doble.
- El Corolario B vale con $\{c-4,c-2\}$. Ahí $X$ es un orden de $T$ o de $T\cup\{c-3\}$.
- Las parejas $\{a,c-3\}$ y $\{a,c-2\}$ dan los mismos datos de un paso. En el registro, §3 y §4, sus renglones coinciden.

*Límite (registro, §2).* El canje no vale en el segundo paso. Ahí $B$ es el origen, y el umbral $n$ sí cuenta. Ejemplo sin parejas, con $c=5$. La permutación $\sigma$ cambia 2 y 3.

- $C=0\,2\,1$ y $B=0\,2\,1\,3$. Valen $C\to B$ y $C\to\sigma(B)$.
- $E=1\,3\,2\,0\,4$. Vale $B\to E$.
- $\sigma(B)=0\,3\,1\,2$ y $\sigma(E)=1\,2\,3\,0\,4$. El prefijo $\{0,3\}$ de $\sigma(B)$ no tiene servidor. No vale $\sigma(B)\to\sigma(E)$.

Entonces el canje no pasa a las cadenas.

*Antecedente: el Lema I.* Está en [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §2. Sean $c-3$ y $c-2$ sueltas en $B$. Entonces $\sigma(B)$ es $B$ con esas dos letras cambiadas de lugar. Toda letra de $B$ distinta de $n$ pesa a lo sumo $c-3$. Entonces $c-3$ es la más pesada de su lado de $n$. Ese caso del canje es el caso $b=n$ del Lema I. Su «Lectura» lo dice. La letra nueva cambia de lugar con la más pesada anterior o posterior. Lo nuevo del canje es el caso con $c-3$ o $c-2$ en una pareja. Ese caso da las consecuencias de arriba. Busqué también `'intercambi'`, `'canje'` y `'umbral \$n\$'`. No hallé otro antecedente. La palabra «canje» aparece en [CONTINUAR_14.md](CONTINUAR_14.md) con otro sentido.

*Control (registro, §2).* Compara el conjunto completo de continuaciones de cada lista en $W_{c-1}$ y en $\sigma(W_{c-1})$. Cubre $c$ de 6 a 9 con $i=1$ y con $i=2$. Cubre también $c=8$ con $i=3$. No hay diferencias. Con $c=9$ e $i=1$ son 141 120 pares (palabra, lista) y 201 353 072 continuaciones.

## 4. Proposición de cada nivel

**Proposición de cada nivel (a mano; todo $c$).** Sea $\{a,b\}$ la sola pareja de $W_{c-1}$. Sea $C$ una lista. Sean $h_1,\dots,h_k$ sus pesadas, en el orden de $C$. Para cada $t$ de 0 a $k-1$, $C$ tiene una continuación con nivel $t$.

*Prueba.* Armamos $B$ desde $C$. Cada liviana queda en su lugar. Cada pesada $h_i$ se cambia por un bloque $\beta_i$. El bloque $\beta_{t+1}$ es $[a\,b]$. Los demás bloques son pesadas sueltas. Escribo $H_i=\{h_1,\dots,h_i\}$ y $G_i=\beta_1\cup\dots\cup\beta_i$.

*Paso 1: bastan dos condiciones.*

- (I) $H_i\preceq G_i$ para $i\le t$.
- (II) $G_i\preceq H_i\cup\{n\}$ para $i\ge t+1$.

Sea $C_j$ un prefijo con $i$ pesadas y livianas $A$. Entonces $C_j=A\cup H_i$. Sea $Q$ el prefijo de $B$ que termina en la misma liviana, o en $\beta_i$. Vale $Q=A\cup G_i$. $Q$ tiene $j$ letras si $i\le t$, y $j+1$ si $i>t$. Por (G1), (I) da la regla (i), y (II) da la regla (ii).

*Paso 2: los bloques antes de $[a\,b]$.* Copiamos $h_1,\dots,h_t$. Cambiamos las letras de $\{a,b\}$ que aparecen:

- si $a,b\notin H_t$: no cambiamos nada;
- si solo $a\in H_t$: $a$ pasa a $h_{t+1}$; si $b=h_{t+1}$, $a$ pasa a $n$;
- si solo $b\in H_t$: $b$ pasa a $n$;
- si $a,b\in H_t$: la primera de las dos en $C$ pasa a $n$; la segunda pasa a $h_{t+1}$.

Las letras nuevas no están en $H_t\cup\{a,b\}$. Veamos (I). Si $H_i$ tiene a lo sumo una letra cambiada, el cambio sube de peso. Entonces (I) vale por el Hecho de subir una letra. Si $H_i$ tiene a $a$ y a $b$, (I) pide $\{a,b\}\preceq\{h_{t+1},n\}$, por (G1). Vale: $a$ es la pesada menor, y $b\le n$.

*Paso 3: los bloques después de $[a\,b]$.* Sea $U^*=\{a,\dots,n\}\setminus H_t$. Sea $D=G_{t+1}\setminus H_t$: tiene dos letras. Según el caso, $D$ es $\{a,b\}$, $\{h_{t+1},b\}$, $\{n,h_{t+1}\}$ o $\{n,a\}$. En los cuatro casos, $D\subseteq U^*$ y $D\preceq\{h_{t+1},n\}$. Ponemos las letras de $U^*\setminus D$ después de $[a\,b]$, en orden creciente.

Sea $F_j(D)$ el conjunto $D$ más las $j$ letras menores de $U^*\setminus D$. Contamos las letras de peso $\theta$ o más:

$$N_\theta(F_j(D))=\max\bigl(N_\theta(D),\;j+2-|U^*\cap[0,\theta)|\bigr).$$

Entonces $D\preceq D'$ da $F_j(D)\preceq F_j(D')$.

Sea $i=t+1+j$. Entonces $G_i=H_t\cup F_j(D)$. Además, $H_i\cup\{n\}=H_t\cup\{h_{t+1},n\}\cup\{h_{t+2},\dots,h_i\}$. Por (G1), basta $F_j(D)\preceq\{h_{t+1},n,h_{t+2},\dots,h_i\}$. Sea $D'=\{h_{t+1},n\}$. $F_j(D')$ agrega las $j$ letras menores de $U^*\setminus D'$. Por la consecuencia del §1, otras $j$ letras de $U^*\setminus D'$ no pesan menos. Sale (II). $\square$

*Lectura.* Con una sola pareja, el conjunto de niveles del Lema del anclaje general es exacto. Ninguna regla general descarta un nivel. En particular, toda lista tiene continuación.

*Antecedente.* [El puente](DOMINANCIA_DE_UN_LADO.md), §6, tiene el Hecho 8. Con a lo sumo una pareja, da alguna continuación. La Proposición de cada nivel da una por nivel, en este modelo.

*Control (registro, §1).* Con una pareja, toda lista tiene continuación y usa los $k$ niveles. Vale con $c\le9$ en toda palabra. Vale con $c=10$ en las tres palabras del §2.2. Con dos parejas ya no vale. Sea $c=9$, con $\{c-4,c-3\}$ como pareja más pesada. Hay 67 200 pares (palabra, lista) con continuación. En 33 600, la lista usa un solo nivel de esa pareja.

## 5. Corolario de las pesadas juntas

### 5.1 Enunciado

Sea $\{a,b\}$ la sola pareja de $W_{c-1}$. Sea $T\sqcup T'$ una partición de $L$, con $s=|T|$. Sea $\pi$ un orden de $H$. Sea $H_i$ el conjunto de las primeras $i$ letras de $\pi$. La *familia* $F(T,\pi,T')$ son las listas de esta forma. Primero va un orden de $T$, después $\pi$, después un orden de $T'$. Su *representante* es $R=T{\uparrow}\;\pi\;T'{\downarrow}$. En una lista de una familia, las pesadas van juntas.

**Corolario de las pesadas juntas (a mano; todo $c$).**

1. Toda continuación de una lista de la familia es $X\,[a\,b]\,Y$, con $X\cap L=T$.
2. Sea $B=X\,[a\,b]\,Y$, con $X\cap L=T$. Entonces $R\to B$ si y solo si $B$ sirve a los prefijos $T\cup H_i$, con $1\le i\le k-1$.
3. Toda continuación de una lista de la familia es continuación de $R$. Entonces $R$ es cerrada si y solo si toda lista de la familia es cerrada.
4. Sea $k\le3$. Las continuaciones de $R$ son justo las $X\,[a\,b]\,Y$ con estas condiciones:
   - $t$ está entre 0 y $k-1$;
   - $V_H\subseteq S$ tiene $t$ letras, con $H_t\preceq V_H$ y $V_H\cup\{a,b\}\preceq H_{t+1}\cup\{n\}$;
   - $X$ es un orden cualquiera de $T\cup V_H$;
   - $Y$ es un orden cualquiera de las demás letras.
5. Sea $k\le2$, o $k=3$ y $b=a+1$. Entonces todo $V_H\subseteq S$ de $t$ letras cumple la parte 4, con todo $\pi$. Las continuaciones de $R$ no dependen de $\pi$.

### 5.2 Prueba

*(1)* Sea $C$ de la familia, con $C\to B$. Por el Lema del anclaje general, el bloque empieza en el lugar de una pesada. Las pesadas ocupan los lugares $s+1$ a $s+k$. Entonces $s\le h\le s+k-1$, y $C_h\cap L=T$. Por la parte 2 del lema, $V\cap L=T$.

*(2)* La ida es clara: los $T\cup H_i$ son prefijos de $R$. Para la vuelta, miramos los demás prefijos de $R$. $B$ no tiene otras parejas: $X$ e $Y$ son letras sueltas.

- *$T_{\min j}$, con $j\le s$.* Lo sirve el prefijo $X_j$ de $B$, por la regla (i). $X_j$ tiene $j$ letras de $T\cup\{a,\dots,n\}$. Las $j$ letras menores de ese conjunto son $T_{\min j}$. Vale por la consecuencia del §1.
- *$T\cup H\cup T'_{\max j}$, con $j\ge0$.* Sea $Z$ el tramo de las últimas $|T'|-j$ letras de $B$. $Z$ está dentro de $Y$, porque $Y$ contiene a $T'$. Sea $B'$ el prefijo anterior a $Z$: tiene $s+k+j+1$ letras. Usamos $B'$ con la regla (ii). Por el Hecho del complemento en $\{0,\dots,n\}$, esa regla equivale a $T'_{\min(|T'|-j)}\preceq Z$. Vale como antes: $Z\subseteq T'\cup\{a,\dots,n\}$.

Los prefijos $T\cup H_0$ y $T\cup H_k$ están en estos dos casos. Quedan los $T\cup H_i$ con $i$ de 1 a $k-1$.

*(3)* Sea $C$ de la familia, con $C\to B$. Por la parte 1, $X\cap L=T$. Los $T\cup H_i$ son prefijos de $C$, y $B$ los sirve. Por la parte 2, $R\to B$. Sea $R$ cerrada. Entonces ninguna continuación de $C$ sigue en $W_c$, y $C$ es cerrada. La vuelta vale: $R$ es de la familia. $\square$

*(4)* Una continuación de $R$ tiene esa forma por el Lema del anclaje general. Ahí $C_h=T\cup H_t$ y $x=\pi_{t+1}$. Para la vuelta, usamos la parte 2. La vuelta del lema da las reglas forzadas (i) y (ii). Ellas sirven a los prefijos $T\cup H_t$ y $T\cup H_{t+1}$. Con $k\le3$ quedan dos casos.

- *$t=2$ e $i=1$.* Aquí $V_H=S$. Sea $v$ la menor letra de $V_H$. Si $v\le h_1$: $V_H\preceq\{h_1,n\}$. Por (G1), $X\preceq T\cup\{h_1,n\}$: es la regla (ii) con el prefijo $X$. Si $v>h_1$: sea $X'$ el prefijo $X$ sin su última letra $z$. Si $z\in V_H$, vale $X'=T\cup\{w\}$, con $w\in V_H$ y $w>h_1$. Es la regla (i), por (G1). Si $z\in T$, la regla (i) pide $\{z,h_1\}\preceq V_H$, por (G1). Vale: $z<a\le v$, y $h_1$ pesa menos que las dos letras de $V_H$.
- *$t=0$, $k=3$ e $i=2$.* Invertimos $R$ y $B$. Sea $\pi^{\rm inv}$ el orden $\pi$ al revés. La inversa de $R$ es el representante de $F(T',\pi^{\rm inv},T)$. La inversa de $B$ tiene nivel 2. Cada regla forzada de $R\to B$ equivale a la otra en la inversa. Es el Hecho del complemento. Entonces la inversa de $B$ cumple la parte 4 con nivel 2. Por el caso anterior, sirve al prefijo $T'\cup\{\pi_3\}$ de la inversa de $R$. Por la forma simétrica, $B$ sirve a su complemento, $T\cup H_2$. $\square$

*(5)* Revisamos cada $t$.

- *$t=0$.* $V_H=\varnothing$. La condición es $\{a,b\}\preceq\{h_1,n\}$. Vale: $a\le h_1$ y $b\le n$.
- *$t=k-1$.* $V_H=S$. Vale $S\cup\{a,b\}=H\cup\{n\}$: la segunda condición es una igualdad. Con $k=2$, $S$ es una letra de peso $c-3$ o más: pesa al menos $h_1$. Con $k=3$ y $b=a+1$, vale $S=\{a+2,n\}$. Las dos letras de $H_2$ pesan a lo sumo $a+2$. Entonces $H_2\preceq S$.
- *$k=3$, $b=a+1$ y $t=1$.* $V_H=\{v\}$, con $v\in\{a+2,n\}$. Vale $h_1\le a+2\le v$. Además, $\{a,a+1,v\}\preceq\{h_1,h_2,n\}$. La menor de $h_1,h_2$ pesa al menos $a$; la mayor, al menos $a+1$. $\square$

### 5.3 Qué da el corolario

La parte 3 decide con $R$ si toda la familia es cerrada. Si $R$ es abierta, no decide las demás listas. La parte 2 prueba cada $B$ con los prefijos $T\cup H_i$ de $R$. Con $k\le3$, la parte 4 da las continuaciones de $R$ sin búsqueda. Entonces el primer paso queda explícito. El segundo paso se hace una vez por cada continuación de $R$. El alcance es este:

- una sola pareja $\{a,b\}$ en $W_{c-1}$, y cualquier $W_c$;
- listas con las pesadas juntas: $a,\dots,c-3$ seguidas, en cualquier orden;
- con $a\ge c-5$, las continuaciones de $R$ tienen la forma explícita de la parte 4.

| pareja | $k$ | conjuntos $V_H$ por nivel | depende de $\pi$ | estado previo |
|---|---|---|---|---|
| $\{c-3,c-2\}$ | 1 | $t=0$: $\varnothing$ | no | Corolario A |
| $\{c-4,c-3\}$ | 2 | $t=0$: $\varnothing$; $t=1$: $\{n\}$ | no | Corolario B |
| $\{c-4,c-2\}$ | 2 | $t=0$: $\varnothing$; $t=1$: $\{c-3\}$ | no | nuevo |
| $\{c-5,c-4\}$ | 3 | $t=0$: $\varnothing$; $t=1$: $\{c-3\}$ o $\{n\}$; $t=2$: $\{c-3,n\}$ | no | nuevo |
| $\{c-5,c-3\}$ | 3 | $t=0$: $\varnothing$; $t=1$: $\{c-4\}$ si $\pi_1\ne c-3$, y $\{n\}$ si $\pi_3\ne c-3$; $t=2$: $\{c-4,n\}$ | sí | nuevo |
| $\{c-5,c-2\}$ | 3 | $t=0$: $\varnothing$; $t=1$: $\{c-4\}$ si $\pi_1\ne c-3$, y $\{c-3\}$ si $\pi_3\ne c-3$; $t=2$: $\{c-4,c-3\}$ | sí | nuevo |

*Con $\{c-5,c-4\}$.* Las seis $R$ de una partición tienen las mismas continuaciones. Sea cerrada una de ellas. Entonces las $6\,|T|!\,|T'|!$ listas con $c-5$, $c-4$ y $c-3$ seguidas son cerradas.

**Un orden da la unión (a mano).** Sea $\{a,b\}$ igual a $\{c-5,c-3\}$ o a $\{c-5,c-2\}$. Sea $\pi^*$ un orden de $H$ con $c-3$ en el medio. Entonces las continuaciones de $R_{\pi^*}$ contienen a las de toda $R_\pi$ de la misma partición.

*Prueba.* Las condiciones de la tabla salen de la parte 4. Las reviso con $\{c-5,c-3\}$. Ahí $S=\{c-4,n\}$.

- $V_H=\{c-4\}$. La primera condición pide $\pi_1\le c-4$. La segunda vale siempre: la mayor de $\pi_1,\pi_2$ pesa al menos $c-4$.
- $V_H=\{n\}$. La primera vale siempre. La segunda pide $c-3\in\{\pi_1,\pi_2\}$.
- $V_H=\{c-4,n\}$. La primera vale: la menor de $\pi_1,\pi_2$ pesa a lo sumo $c-4$. La segunda es una igualdad.

Con $\{c-5,c-2\}$, el Lema del canje da lo mismo, con $c-3$ en lugar de $n$. Con $\pi^*$ valen $\pi_1\ne c-3$ y $\pi_3\ne c-3$. Entonces $R_{\pi^*}$ admite todo $V_H$. $\square$

*Consecuencia.* Sea $R_{\pi^*}$ cerrada. Entonces toda $R_\pi$ de la partición es cerrada. Por la parte 3, toda lista $X\,\pi\,Y$ es cerrada. Aquí $X$ es un orden de $T$, e $Y$ uno de $T'$.

*Ejemplo de la dependencia (registro, §3).* Sea $c=8$, con la pareja $\{3,5\}$ y $T=\varnothing$. $B=4\,[3\,5]\,6\,2\,1\,0$ continúa a $3\,4\,5\,2\,1\,0$, y no a $5\,4\,3\,2\,1\,0$. Las dos listas tienen 156 continuaciones. En la segunda, $\pi_1=c-3$: no admite $V_H=\{c-4\}$.

*Con $a<c-5$.* Las partes 1 a 3 valen. La parte 4 falla en general (§8.3). La parte 2 sigue dando el test de cada $B$.

*Antecedente.* El «Patrón» de [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md), §2, muestra listas $T\,p\,T'$ y $T\,x\,y\,T'$ en datos. Los Corolarios A y B son los casos $k=1$ y $k=2$, con $b=c-2$ y $b=c-3$.

### 5.4 Control (registro, §3)

El registro, §3, recorre toda pareja con $c$ de 6 a 9. Recorre también seis parejas con $c=10$: $\{5,6\}$, $\{5,7\}$, $\{5,8\}$, $\{6,7\}$, $\{6,8\}$ y $\{4,5\}$. Son 80 parejas. Para cada familia, compara las continuaciones de toda lista con las de $R$.

- $R$ contiene las continuaciones de toda lista de su familia. No hay excepciones.
- La parte 4 da un conjunto que contiene a las continuaciones de $R$. Esa inclusión sale del Lema del anclaje general. En toda pareja con $k\le3$, los tamaños coinciden. Entonces los conjuntos coinciden.
- La parte 5 coincide. Con $k=3$ y $b\ge a+2$, las continuaciones dependen de $\pi$ en toda partición.
- Con $k\le3$, algún $\pi$ da la unión en toda partición.

La parte 4 con $k\ge4$ está en el §8.3.

## 6. Aceleración del recorrido de ventanas

*Registro, §5.* Recorre las ventanas finales $(1,4)$ compatibles con una pareja dada en $W_{c-1}$. Para cada familia decide si $R$ es cerrada. Usa hasta tres métodos.

- *Un paso:* recorre el conjunto de la parte 4, sin búsqueda en $W_{c-1}$. Prueba cada $B$ en $W_c$ con `vivaB`. Esa prueba es el segundo paso. El método no lo evita: solo hace explícito el primero.
- *Motor sobre $R$:* `M.estado(R)`, la decisión de dos pasos del control publicado.
- *Motor completo:* enumera todas las cerradas de la ventana. Separa las de pesadas juntas.

El motor y `vivaB` son copia literal de [control_cima_cuatro_ternas.cpp](control_cima_cuatro_ternas.cpp).

*Lectura de la tabla.* «Suma» es la suma de $|T|!\,|T'|!$ sobre las $R$ cerradas. Por la parte 3, es una cota inferior de las cerradas con las pesadas juntas. El motor completo da la cuenta exacta. Los tiempos son de procesador, con un hilo, en la corrida del registro.

| $c$ | pareja | ventanas | con $R$ cerrada | $R$ cerradas | suma | motor: pesadas juntas / todas | un paso | motor sobre $R$ | motor completo |
|---|---|---|---|---|---|---|---|---|---|
| 9 | $\{6,7\}$ | 270 | 174 | 588 | 28 224 | 28 224 / 28 224 | 0,04 s | 0,43 s | 1,13 s |
| 10 | $\{7,8\}$ | 315 | 126 | 456 | 65 664 | 65 664 / 65 664 | 0,24 s | 4,50 s | 14,21 s |
| 10 | $\{6,7\}$ | 585 | 42 | 216 | 9216 | 9216 / 9472 | 0,37 s | 9,03 s | 5,94 s |
| 10 | $\{6,8\}$ | 315 | 18 | 96 | 3456 | 3456 / 3456 | 0,17 s | 4,94 s | 2,98 s |
| 10 | $\{5,6\}$ | 585 | 0 | 0 | 0 | 0 / 0 | 0,51 s | — | 2,06 s |
| 10 | $\{5,7\}$ | 585 | 0 | 0 | 0 | 0 / 0 | 0,41 s | — | 1,88 s |
| 10 | $\{5,8\}$ | 315 | 0 | 0 | 0 | 0 / 0 | 0,23 s | — | 0,92 s |
| 11 | $\{7,9\}$ | 105 | 42 | 304 | 43 776 | 43 776 / 46 944 | 0,66 s | 18,10 s | 19,71 s |
| 11 | $\{6,9\}$ | 105 | 6 | 96 | 3456 | 3456 / 3456 | 0,75 s | 28,53 s | 4,71 s |

Con $c=8$, el registro tiene las seis parejas con $k\le3$. Cada una tarda a lo sumo 0,05 s. Con $c=9$, las parejas $\{5,6\}$, $\{5,7\}$, $\{4,5\}$, $\{4,6\}$ y $\{4,7\}$ no tienen cerradas.

*Coincidencias.*

- En toda fila con motor sobre $R$, los dos métodos deciden igual cada $R$. Esas filas cubren todas las familias con $k\le3$ de $c=8$ y $c=9$. Cubren también tres parejas de $c=10$ y dos de $c=11$.
- Con motor completo, la suma iguala a las cerradas con las pesadas juntas. Pasa en cada fila. Ninguna cerrada con las pesadas juntas tiene su $R$ abierta.
- Entonces se extiende el dato de independencia del orden a estas familias. Es el dato de *La cima en cuatro ternas*, §3.4.
- Las filas de $\{c-3,c-2\}$ con $c$ de 8 a 11 repiten esa nota, §3.4. Con $c=11$ dan 105, 78, 888 y 617 472.
- La fila de $\{6,7\}$ con $c=10$ repite su §3.6. Da 585 ventanas, 42 con $R$ cerrada y 9216 listas. El motor da 44 ventanas con cerradas, como su §3.6.
- Con $c=8$, el motor repite las ventanas con falla de su §4.2. Son 6, 10, 32, 36 y 60.

*Cuánto acelera.*

Son cocientes de los tiempos de la tabla, redondeados.

- *Contra el motor sobre cada $R$.* Con $c\ge10$, el método de un paso tarda de 19 a 38 veces menos. Es la comparación justa: los dos deciden lo mismo.
- *Contra el motor completo.* Con $c\ge10$, tarda de 4 a 59 veces menos. Pero el motor completo cuenta también las listas con las pesadas separadas.
- Cada ventana pide $2^a\,k!$ representantes, no $(c-2)!$ listas. Con $c=11$ y $\{7,9\}$ son 256 contra 362 880.

*Cuentas con $c=11$ y $c=12$ (registro, §5).* La tabla usa el método de un paso. Solo $\{7,9\}$ y $\{6,9\}$ con $c=11$ tienen también motor. Las sumas son cotas inferiores de las cerradas. Piden la parte 3, el Lema del anclaje general y el programa. El método declara cerrada una $R$ si ninguna $B$ de la parte 4 sigue. Eso pide solo que la parte 4 contenga las continuaciones de $R$. Esa inclusión sale del Lema del anclaje general. La igualdad de la parte 4 hace falta solo para declarar abierta una $R$. Con una pareja, toda lista tiene continuación (§4). Entonces cada $R$ cerrada es una falla.

| $c$ | pareja | ventanas | con $R$ cerrada | $R$ cerradas | suma | un paso |
|---|---|---|---|---|---|---|
| 11 | $\{8,9\}$ | 105 | 78 | 888 | 617 472 | 0,96 s |
| 11 | $\{7,8\}$ | 420 | 168 | 1216 | 175 104 | 2,71 s |
| 11 | $\{7,9\}$ | 105 | 42 | 304 | 43 776 | 0,66 s |
| 11 | $\{6,7\}$ | 420 | 24 | 384 | 13 824 | 3,17 s |
| 11 | $\{6,8\}$ | 420 | 24 | 384 | 13 824 | 2,85 s |
| 11 | $\{6,9\}$ | 105 | 6 | 96 | 3456 | 0,75 s |
| 12 | $\{8,9\}$ | 105 | 78 | 1776 | 1 234 944 | 18,84 s |
| 12 | $\{7,8\}$ | 105 | 42 | 912 | 131 328 | 19,31 s |
| 12 | $\{7,9\}$ | 105 | 42 | 912 | 131 328 | 17,37 s |

Con $c=12$, una ventana final cubre con parejas las letras 0 a $c-3$. Son diez letras, y las cinco parejas tienen diez. Entonces las parejas son disjuntas y caen en $0,\dots,c-3$. En particular, $b\le c-3$. Las parejas con $b=n$ no tienen ventanas finales.

Sea $c$ de 8 a 12. El registro mira toda pareja con $k\le3$ y ventanas finales.

## 7. Un dato de *La cima en cuatro ternas* que no sigue

[La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md), §4.2, da un dato sin prueba. Habla de las ventanas $(1,4)$ con falla. Con $c=8$ y 9, su pareja de $W_{c-1}$ contiene a $c-3$ o a $c-2$.

- Con $c=10$, el dato sigue en las parejas del registro: $a\ge5$. Las parejas $\{5,6\}$, $\{5,7\}$ y $\{5,8\}$ no tienen cerradas.
- Con $c=11$ no sigue. La pareja $\{6,7\}$ es $\{c-5,c-4\}$. Tiene $R$ cerrada en 24 ventanas.
- Con $c=12$ tampoco sigue. La pareja $\{7,8\}$ es $\{c-5,c-4\}$. Tiene $R$ cerrada en 42 ventanas.

Esas cuentas usan el método de un paso. El registro, §6, confirma una falla en cada $c$. Usa fuerza bruta literal, sin motor ni poda.

- $c=11$, $W_{10}=\{6,7\}$, $W_{11}=\{0,3\}\{1,4\}\{2,5\}\{6,8\}$, $C=0\,1\,2\,6\,7\,8\,5\,4\,3$: 2592 continuaciones, ninguna sigue.
- La misma ventana, con $C=2\,1\,0\,8\,6\,7\,3\,5\,4$: 2496 continuaciones, ninguna sigue. Es una lista no representante, con las pesadas juntas.
- $c=12$, $W_{11}=\{7,8\}$, $W_{12}=\{0,3\}\{1,4\}\{2,5\}\{6,9\}$, $C=0\,1\,2\,7\,8\,9\,6\,5\,4\,3$: 12 960 continuaciones, ninguna sigue.

Las dos ventanas son ejemplos del registro, §5. Son finales y compatibles. Las dos parejas no tienen a $c-3$ ni a $c-2$.

*Otras fallas por fuerza bruta literal (registro, §6).*

- $c=10$, $W_9=\{6,8\}$, $W_{10}=\{0,3\}\{1,4\}\{2,5\}\{6,7\}$. Con $C=0\,1\,2\,6\,7\,5\,4\,3$ y con $C=2\,0\,1\,7\,6\,3\,5\,4$ hay 288 continuaciones. Ninguna sigue.
- $c=11$, $W_{10}=\{6,9\}$, $W_{11}=\{0,3\}\{1,4\}\{2,5\}\{7,8\}$. Con $C=0\,1\,2\,6\,7\,8\,5\,4\,3$ hay 2016 continuaciones. Con $C=2\,1\,0\,8\,6\,7\,3\,5\,4$ hay 1920. Ninguna sigue.

Cada lista no representante tiene a lo sumo las continuaciones de su $R$. Es la parte 3.

## 8. Intentos fallidos

### 8.1 Reglas que fallan

Las reglas 1 a 4 y 7 fallan por fuerza bruta literal (registro, §6). Esa búsqueda recorre todas las disposiciones de $W_{c-1}$, sin poda. Las reglas 5 y 6 fallan en el registro, §1.

1. *«La pareja cae en el lugar de $a$ o de $b$.»* Vale con $\{c-3,c-2\}$ y con $\{c-4,c-3\}$. Falla con toda otra pareja. Ejemplo: $c=8$, $W_7=\{4,6\}$, $C=0\,1\,2\,3\,4\,5$, $B=0\,1\,2\,3\,5\,[4\,6]$. El bloque cae en el lugar de 5.
2. *Lo mismo con parejas vecinas en peso.* Falla. Ejemplo: $c=8$, $W_7=\{3,4\}$, $C=0\,1\,2\,3\,4\,5$, $B=0\,1\,2\,5\,6\,[3\,4]$. También $W_7=\{2,3\}$ con $B=0\,1\,4\,5\,[2\,3]\,6$, y $W_7=\{1,2\}$ con $B=0\,3\,4\,[1\,2]\,5\,6$.
3. *«Sean $a$ y $b$ vecinas en $C$. La pareja cae en el lugar de una de ellas.»* Falla. Ejemplo: $c=8$, $W_7=\{3,5\}$, $C=0\,1\,2\,3\,5\,4$, $B=0\,1\,2\,4\,6\,[3\,5]$.
4. *«Sean $a$ y $b$ vecinas en $C$. La pareja cae en el lugar de la primera.»* Falla. Misma $C$, con $B=0\,1\,2\,4\,[3\,5]\,6$.
5. *«La pareja cae en el lugar de $a$.»* Falla con $\{c-4,c-3\}$: es la segunda forma del anclaje doble.
6. *«$V=C_h$.»* Falla con $\{c-4,c-3\}$ y con $\{c-4,c-2\}$. Lo explica el nivel $t=1$ del §2.1.
7. *«La pareja más pesada cae en su lugar.»* La más pesada es la de letra menor más pesada. Con $\{c-3,c-2\}$ y $\{c-4,c-3\}$ vale, por el Lema del anclaje general. Con $c=9$ y dos parejas, falla con toda otra pareja más pesada (registro, §1). Ejemplo: $W_8=\{0,1\}\{5,7\}$, $C=0\,1\,2\,3\,4\,5\,6$, $B=[0\,1]\,2\,3\,4\,6\,[5\,7]$.

*Reglas 1 a 6 con una sola pareja (a mano).* La Proposición de cada nivel las decide. Toda lista tiene una continuación con $x=h_{t+1}$, para cada $t$.

- La regla 1 pide $x\in\{a,b\}$ en todo nivel. Vale si y solo si $H\subseteq\{a,b\}$. Son las parejas $\{c-3,c-2\}$ y $\{c-4,c-3\}$.
- La regla 2 es la regla 1 con $b=a+1$. Vale en los mismos dos casos.
- La regla 3 aplica solo con $b\le c-3$. Sea $h\in H\setminus\{a,b\}$, y $C$ con $a$ y $b$ vecinas. Hay una continuación con $x=h$. Entonces la regla 3 vale si y solo si la pareja es $\{c-4,c-3\}$.
- La regla 4 aplica solo con $b\le c-3$. Entonces $k\ge2$. Sea $C$ con $a$ y $b$ vecinas, sin pesadas antes. Entonces $h_1=a$ y $h_2=b$. El nivel 1 da $x=b$: la regla falla.
- La regla 5 pide un solo nivel. Vale si y solo si $k=1$.
- La regla 6 vale con $k=1$: es el Lema de anclaje. Con $k\ge2$, sea $C$ con $h_1=a$. El nivel 1 da $a\in C_h$ y $a\notin V$.

*Cuántas violaciones (registro, §1; una pareja, $c=9$).* La regla 1 falla en 1 165 408 de 2 330 816 ternas con $\{c-4,c-2\}$. Falla en 706 008 de 3 172 440 ternas con $\{c-5,c-4\}$.

### 8.2 Listas con las pesadas separadas

Una *clase* fija el orden de las pesadas y el tramo de cada liviana. El tramo es la cantidad de pesadas anteriores. Una lista es *máxima* si sus continuaciones contienen a las de toda su clase. No uso «universal». [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, llama así a otras listas. *La cima en cuatro ternas* sigue ese uso. Con $k=1$, cada clase es una familia del §5. Con $a\le1$, cada clase tiene una sola lista.

*Resultado (registro, §4; visto en datos).*

- Con $c=6$ y $c=7$, toda clase de toda pareja tiene lista máxima.
- Con $c=9$, toda pareja con $k\ge2$ y $a\ge2$ tiene clases sin lista máxima.
- Con $c=8$ pasa lo mismo, salvo con $\{2,5\}$ y $\{2,6\}$.

| $c$ | pareja | clases | con lista máxima | con lista máxima por nivel |
|---|---|---|---|---|
| 8 | $\{4,5\}$, $\{4,6\}$ | 162 | 160 | 162 |
| 8 | $\{3,4\}$ | 384 | 360 | 360 |
| 9 | $\{5,6\}$, $\{5,7\}$ | 486 | 460 | 482 |
| 9 | $\{4,5\}$ | 1536 | 1248 | 1256 |
| 9 | $\{3,4\}$ | 3000 | 2480 | 2704 |
| 9 | $\{2,3\}$ | 4320 | 4032 | 4248 |

La última columna cuenta las clases con una lista máxima para cada nivel. Puede ser una lista distinta por nivel.

*Contraejemplo.* Sea $c=8$ y $W_7=\{4,5\}$. La clase es «5, después 0, 1, 2 y 3 en cualquier orden, después 4». Tiene 24 listas. Ninguna es máxima. Con nivel 0, $5\,0\,1\,2\,3\,4$ es máxima. Con nivel 1, $5\,2\,1\,0\,3\,4$ lo es.

*Patrones.* Un patrón fija un orden en cada tramo: creciente o decreciente. Sea $c$ de 7 a 9, y una pareja con $k\ge2$ y $a\ge2$. Ningún patrón fijo da una lista máxima en todas sus clases.

*En ventanas.* Hay cerradas con las pesadas separadas. Con $c=10$ y $\{6,7\}$, el motor halla 9472 cerradas; 9216 tienen las pesadas juntas (registro, §5). El Corolario de las pesadas juntas no cubre las demás.

### 8.3 La forma explícita con $k\ge4$

La parte 4 del corolario tiene prueba con $k\le3$. El registro, §3, la prueba con $k\ge4$.

- Coincide con $k=4$ y $b\le a+2$. Son $\{0,1\}$ y $\{0,2\}$ con $c=6$; $\{1,2\}$ y $\{1,3\}$ con $c=7$; $\{2,3\}$ y $\{2,4\}$ con $c=8$; $\{3,4\}$ y $\{3,5\}$ con $c=9$; $\{4,5\}$ con $c=10$. Es un dato sin prueba.
- Falla en toda pareja con $k=4$ y $b\ge a+3$, con $c\le9$. Ejemplo: $c=8$, $\{2,5\}$, $R=2\,3\,4\,5\,1\,0$. La forma da 168 continuaciones; hay 156.
- Falla en toda pareja con $k\ge5$, con $c\le9$. Ejemplo: $c=8$, $\{1,2\}$, $R=1\,2\,3\,4\,5\,0$. La forma da 300; hay 288.
- Con $k\ge4$, las continuaciones de $R$ dependen de $\pi$ en toda partición.
- Con $k=4$ o 5, algún $\pi$ da la unión en toda partición si $b\le a+2$. Si $b\ge a+3$, en ninguna. Con $k\ge6$, en ninguna. Es un dato de las parejas del registro, §3.

### 8.4 El canje en el segundo paso

El Lema del canje no vale en el segundo paso. El ejemplo está en el §3.

## 9. Qué no dice esta nota

- No hay reducción para las listas con las pesadas separadas.
- La parte 4 del corolario tiene prueba solo con $k\le3$. Con $k=4$ y $b\le a+2$ es un dato.
- La parte 3 da: si $R$ es cerrada, toda su familia lo es. La vuelta para una lista sola no tiene prueba. Es la independencia del orden: un dato de las filas con motor.
- El Lema del anclaje general y el Lema del canje hablan del primer paso. No dicen nada de $W_c$.
- La Proposición de cada nivel pide una sola pareja.
- Las cuentas con $c=11$ y $c=12$ son cotas inferiores. Sus fallas piden la parte 3, el Lema del anclaje general y el programa.
- El método de un paso no evita el segundo paso. Solo hace explícito el primero.
- Con $c=10$ no miré en ventanas las parejas con $a\le4$. Con $c=11$ y $c=12$, solo las de $a\ge c-5$.
- No estudié si esas fallas salen de un primer prefijo malo.

## 10. Dependencias

- [La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md), §1: definiciones, (G1), (G2) y reglas forzadas (i) y (ii). Todas las pruebas las usan.
- [El puente](DOMINANCIA_DE_UN_LADO.md), §3: la forma simétrica. La usan la parte 4 del corolario y el reparto por nivel.
- [El puente](DOMINANCIA_DE_UN_LADO.md), §6: el Hecho 8. Es antecedente. La Proposición de cada nivel da su caso por su cuenta.
- [El puente](DOMINANCIA_DE_UN_LADO.md), §4: el criterio de parejas. Las reglas forzadas son ese criterio. Es antecedente.
- [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §1 y §2: (O2) y el Lema I. Son antecedentes.
- [La cima en tres ternas](CIMA_TRES_TERNAS.md), §1: «Complementos». Es antecedente.
- [La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md), §3.3 a §3.6: los cuatro anclajes publicados. Salen como casos. Las pruebas no los usan.
- [control_cima_cuatro_ternas.cpp](control_cima_cuatro_ternas.cpp): el motor de dos pasos, las ventanas y `vivaB`. El control los copia literalmente.

## 11. Programas y registro

*[control_anclaje.cpp](control_anclaje.cpp).* Un solo programa, determinista, con un hilo.

- Compilar: `clang++ -O2 -std=c++17 -o control_anclaje control_anclaje.cpp`.
- Correr: `./control_anclaje > anclaje.log`.
- Las líneas entre «INICIO COPIA» y «FIN COPIA» son copia literal de [control_cima_cuatro_ternas.cpp](control_cima_cuatro_ternas.cpp). Son sus líneas 26 a 193 y 404 a 423, en el commit 340038a.
- El resto es nuevo. Solo la sección 5 usa el motor publicado.
- El argumento `rapido` corta en $c=8$. Sirve para probar el programa. El registro sale sin argumentos.

*[anclaje.log](anclaje.log).* Es la salida completa del control. Tiene seis secciones.

1. Lema del anclaje general y Proposición de cada nivel. Recorre toda transición $C\to B$, con $c$ de 6 a 9. Suma tres palabras de $c=10$.
2. Lema del canje. Compara las continuaciones en $W_{c-1}$ y en $\sigma(W_{c-1})$. Da el ejemplo del segundo paso.
3. Corolario de las pesadas juntas. Mide familias, forma explícita y dependencia de $\pi$. Da el ejemplo de $c=8$.
4. Pesadas separadas: listas máximas por clase, con $c$ de 6 a 9.
5. Aceleración: ventanas finales $(1,4)$, con $c$ de 8 a 12.
6. Fuerza bruta literal, sin poda: contraejemplos de reglas y fallas de dos pasos.

*Procesador.* La corrida del registro usó 375,2 s de procesador. Los tiempos cambian entre corridas. Las cuentas no cambian.
