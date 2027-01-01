# La amalgama en casos chicos

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. Tiene [revisión independiente](REVISION_AMALGAMA_CASOS_CHICOS.md). Esta versión aplica sus hallazgos.*

Esta nota sigue a [LG1: el Lema de alineación](LG1_ALINEACION.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Alcance

- La nota prueba la amalgama (AM) en casos particulares. El punto quitado es $z=c-1$.
- Junta en una tabla los casos de AM que ya salen de resultados publicados.
- Registra rutas que fallan. Cada una tiene un contraejemplo.
- No prueba AM en general. No prueba la cima llena.
- Cada prueba a mano es candidata. La revisión independiente halló correctas las de la versión revisada.
- El §2.3 agrega tres pruebas cortas. La segunda vuelta de la revisión las halló correctas.
- Toda cifra de la nota sale de [amalgama.log](amalgama.log), el registro del [control](control_amalgama.cpp).

## Resumen

Estado de cada resultado. «A mano» es una prueba escrita. «Asistido por cómputo» es un recorrido completo con alcance exacto. «Visto en datos» es una regularidad sin prueba.

| resultado | enunciado | estado |
|---|---|---|
| Proposición AF (§2.1) | $W_{c-2}$ sin parejas, una pareja en $W_{c-1}$ y $z$ suelta en $W_c$. Entonces la lista creciente tiene cadena. | A mano; candidata. Comprobada por cómputo con $4\le c\le10$. |
| Corolario AF (§2.2) | $z=c-1$ está en una sola terna, sin $c$. $c-2$ no cierra ternas. Entonces el prefijo $0,\dots,c-3$ bueno da $S$ bueno. | A mano; candidato. Sistemas comprobados con $4\le c\le7$. Los datos publicados ya los daban buenos (§2.2). |
| Lema TA (§2.3) | Dos emparejamientos sin parejas comunes admiten $M\to E$, con $z$ al final. | A mano; candidato. Comprobado con $3\le c\le10$. El enunciado de un lado es nuevo. La construcción viene de antecedentes con pesos (§2.3). |
| Corolario TA (§2.4) | $c-3$ y $c-2$ no cierran ternas. $z=c-1$ no comparte terna con $c$. Entonces el prefijo $0,\dots,c-4$ bueno da $S$ bueno. | A mano; candidato. Sistemas comprobados con $4\le c\le7$. Los datos publicados ya los daban buenos (§2.4). |
| Observación de varias parejas (§2.5) | El Corolario AL de LG1 vale con varias parejas en $W_{c-1}$. | Lectura a mano de una prueba publicada; candidata. Comprobada con $c\le7$, y con $c=8$ y dos parejas o más. |
| Casos publicados (§3) | Resultados publicados que dan AM en casos particulares. | Cita. |
| Datos (§4) | Listas universales, límite de la Proposición AF y regularidades. | Asistido por cómputo; dos puntos vistos en datos. |
| Intentos fallidos (§5) | Rutas que fallan. | Contraejemplos asistidos por cómputo. Los intentos 7 y 8 se comprueban también a mano. |

Consecuencias, todas candidatas:

- Sea $z=c-1$ en una sola terna, sin $c$. Si $c-2$ no cierra ternas, vale AM.
- AM vale si $z=c-1$ no comparte terna con $c$ y $c-3$, $c-2$ no cierran ternas.
- La forma pura de G1 vale para $z=c-1$ si $c-2$ no cierra ternas.

## 1. Marco

### 1.1. Modelo

Uso el modelo de [LG1_ALINEACION.md](LG1_ALINEACION.md), §2. Repito lo que uso.

- $S$ es un sistema de ternas con los puntos $0,\dots,c$. Dos ternas comparten a lo sumo un punto.
- El punto $c$ es el más pesado. Es la *cima*. Las letras son rangos de peso.
- $W_k$ es la palabra del centro $k$. Sus letras son $0,\dots,k-1$. Sus parejas son los $\{x,y\}$ con $\{x,y,k\}$ terna.
- Un punto *cierra* una terna si es su punto más pesado. $W_k$ tiene parejas si y solo si $k$ cierra ternas.
- Una *disposición* ordena los bloques: parejas y letras sueltas. Un *prefijo* es la unión de los primeros bloques. Cuentan el vacío y el total.
- $X\preceq Y$ es el orden de Gale. Para todo $\theta$, $X$ tiene a lo sumo tantas letras $\ge\theta$ como $Y$.
- *Transición* $A\to B$ con letra nueva $g$. Cada prefijo $P$ de $A$ tiene un prefijo $V$ de $B$ que lo *sirve*:
  - (i) $|V|=|P|$ y $P\preceq V$, o
  - (ii) $|V|=|P|+1$ y $V\preceq P+g$.
- Una *continuación* de $A$ es una $B$ con $A\to B$.
- Una *pila* de $S$ da una disposición $D_k$ de cada $W_k$, con $D_{k-1}\to D_k$. $S$ es *bueno* si tiene pila. Si no, es *malo*.
- El *primer prefijo malo* de $S$ es su prefijo malo más corto.
- Un sistema es *malo mínimo* si es su propio primer prefijo malo ([puente](DOMINANCIA_DE_UN_LADO.md), §8).
- $X^-$ es $X$ sin su letra más pesada. $P+x$ es $P\cup\{x\}$ y $P-x$ es $P\setminus\{x\}$.
- $P\rhd V$ vale en dos casos: $|V|=|P|$ y $P\preceq V$; o $|V|=|P|+1$ y $V^-\preceq P$.
- *Hecho de la regla (ii)* (LG1, §4.1). Sea $g$ la letra más pesada de $B$. Entonces $V$ sirve a $P$ si y solo si $P\rhd V$.
- *Restricción a un prefijo.* Es el Lema A de [Último punto libre](ULTIMO_PUNTO_LIBRE.md), §3. Una pila se restringe a cada prefijo del orden.

### 1.2. La amalgama

**AM.** Sea $z$ un punto que no comparte terna con $c$. Si $S\setminus z$ y $S\setminus c$ son buenos, $S$ es bueno.

- AM viene de la exploración de cimas maximales. Esa exploración no está en el repositorio. Su resumen está en [LG1_ALINEACION.md](LG1_ALINEACION.md), §1. La exploración no tiene revisión independiente.
- *Cima llena.* Sea $U$ un primer prefijo malo. Su punto más pesado comparte una terna con cada otro punto de $U$.
- *Criticidad.* Sea $S$ malo y $z$ un punto de su primer prefijo malo. Supongamos que $z$ no es el más pesado de $S$. Entonces $S\setminus z$ es bueno.
- La criticidad es el punto 6 de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §5. Es un dato de cómputo. No tiene prueba (LG1, §1).
- La Proposición 2 de LG1, §1, supone la criticidad. Con ella, la cima llena equivale a AM.
- LG1 aclara la dirección. La prueba de «cima llena ⇒ AM» no usa la criticidad. La prueba de «AM ⇒ cima llena» la usa para ver que $U\setminus z$ es bueno.
- Entonces una prueba de AM daría la cima llena solo junto con la criticidad.

### 1.3. El caso $z=c-1$

El §2 fija $c\ge4$, $n=c-2$ y $z=c-1$.

- $\nu$ es el conjunto de parejas de $W_{c-1}$. $\mu$ es el de $W_c$.
- Si $z$ no comparte terna con $c$, $z$ es suelta en $W_c$. Entonces el grado de $z$ es $|\nu|$.
- Por compatibilidad, $\nu$ y $\mu$ no tienen parejas comunes.
- $W'_c$ es la palabra de $c$ en $S\setminus z$. Sus letras son $0,\dots,n$ y sus parejas son $\mu$.
- $M$ es una disposición de $W_{c-1}$ y $E$ una de $W_c$.
- $M-n$ es $M$ sin la letra $n$. Si $n$ está en una pareja, su compañera queda suelta en su lugar.
- Sea $D$ una disposición de $W_{c-2}$. Una *cadena* de $D$ es un par $M$, $E$ con $D\to M\to E$.
- En $D\to M$ la letra nueva es $n$. En $M\to E$ es $z$. Cada una es la más pesada del destino.
- $I$ es la lista creciente $0\,1\cdots n-1$. Si $W_{c-2}$ no tiene parejas, $I$ es una disposición de $W_{c-2}$.
- Sea $0\le j\le c-3$. $U_j$ tiene las letras $0,\dots,c-4$ en orden creciente, con $c-3$ en el lugar $j$. Vale $I=U_{c-3}$.
- *Proposición U* ([Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7). Si $W_{c-2}$ no tiene parejas, toda disposición de $W_{c-3}$ continúa en cada $U_j$.

### 1.4. Tres cuentas

- *Hecho del agregado.* Sea $v\notin X$. Entonces $(X+v)^-\preceq X$. Si $v$ supera a $X$, $(X+v)^-=X$. Si no, $(X+v)^-$ cambia $\max X$ por $v$. Es la primera cuenta del Hecho de la vuelta (LG1, §4.1).
- *Hecho del cambio.* Sea $Y=X-u+w$, con $w<u$. Entonces $Y\preceq X$. Cada umbral cuenta en $Y$ a lo sumo lo que cuenta en $X$.
- *Hecho del mínimo.* Todo conjunto $V$ de $k$ letras cumple $\{0,\dots,k-1\}\preceq V$. Está en la prueba de la Proposición U.

Uso así el Hecho del agregado. Sea $X$ un prefijo viejo y $V=X+v$ un prefijo nuevo. Si la letra nueva es la más pesada, $V$ sirve a $X$ por (ii).

## 2. Resultados

### 2.1. Proposición AF: la pareja al final

**Proposición AF (a mano; candidata).** Supongamos tres cosas.

- $W_{c-2}$ no tiene parejas.
- $W_{c-1}$ tiene una sola pareja $\{a,b\}$, con $a<b\le n$.
- $z$ es suelta en $W_c$.

Entonces hay $M$ y $E$ con $I\to M\to E$.

*Construcción.* Sean $a'$ y $b'$ las compañeras de $a$ y $b$ en $\mu$, si existen.

- Vale $a'\ne b$ y $b'\ne a$, porque $\{a,b\}\notin\mu$.
- Sea $F$ el conjunto de las demás letras de $0,\dots,n$.
- Toda pareja de $\mu$ con una letra en $F$ tiene la otra en $F$.
- Sea $\varphi$ una sucesión de los bloques de $\mu$ en $F$, en cualquier orden.
- Sea $\hat\varphi$ la lista de las letras de $\varphi$. Cada pareja ocupa dos lugares seguidos.
- Sea $\pi$ la lista de las compañeras que existen: primero $a'$, después $b'$.

$$M=\hat\varphi\;\;\pi\;\;[a\,b].$$

Todas las letras de $M$ son sueltas, salvo $[a\,b]$. $E$ depende del caso.

| caso | compañeras | $E$ |
|---|---|---|
| 0 | ninguna | $\varphi\;\;a\;\;b\;\;z$ |
| 1 | solo $a'$ | $\varphi\;\;[a\,a']\;\;b\;\;z$ |
| 2 | solo $b'$ | $\varphi\;\;[b\,b']\;\;a\;\;z$ |
| 3 | las dos, con $b'<a$ | $\varphi\;\;[a\,a']\;\;[b\,b']\;\;z$ |
| 4 | las dos, con $b'>a$ | $\varphi\;\;[a\,a']\;\;z\;\;[b\,b']$ |

Solo en el caso 4 la letra $z$ va en el medio.

*Prueba de $I\to M$.* La letra nueva es $n$. Sea $M_k$ el prefijo de $M$ de tamaño $k$. Hay uno para cada $k\ne n$, de $0$ a $n+1$. Sea $P=\{0,\dots,k-1\}$ un prefijo de $I$.

- Si $k\le n-1$, lo sirve $M_k$ por (i). Es el Hecho del mínimo.
- Si $k=n$, sea $V$ el total de $M$. Vale $V^-=\{0,\dots,n-1\}=P$. $V$ sirve por (ii).

*Prueba de $M\to E$.* La letra nueva es $z$. Es la más pesada de $E$. Los prefijos de $M$ son de cuatro clases.

1. *Un prefijo $X$ de $\hat\varphi$.* Si $X$ termina en un borde de bloque de $\varphi$, $X$ es prefijo de $E$. Sirve por (i). Si no, $X$ parte una pareja $[u\,v]$ de $\varphi$, con $u\in X$. Entonces $X+v$ es prefijo de $E$. Sirve por el Hecho del agregado.
2. *$X=F+p$, con $p$ la primera letra de $\pi$.* En $E$, tras $\varphi$ viene el bloque de $p$ en $\mu$. Ese bloque es $\{p,a\}$ o $\{p,b\}$. Entonces $X+a$ o $X+b$ es prefijo de $E$. Sirve por el Hecho del agregado.
3. *$X=F+a'+b'$, en los casos 3 y 4.*
   - Caso 3. $V=F+a+a'$ es prefijo de $E$, de igual tamaño. Vale $X=V-a+b'$ con $b'<a$. Por el Hecho del cambio, $X\preceq V$. Sirve por (i).
   - Caso 4. $V=F+a+a'+z$ es prefijo de $E$, con una letra más. Vale $V^-=F+a+a'=X-b'+a$, con $a<b'$. Por el Hecho del cambio, $V^-\preceq X$. Sirve por (ii).
4. *El total $X=\{0,\dots,n\}$.* El total de $E$ cumple $V^-=X$. Sirve por (ii). $\square$

*Lectura con el Lema del lugar de $z$* (LG1, §4.1). Sea $E_0$ la disposición $E$ sin $z$. Sea $Q$ el prefijo de $E_0$ anterior a $z$.

- En los casos 0 a 3, $Q$ es el total. Todo prefijo de $M$ cumple la condición temprana.
- En el caso 4, $Q=F+a+a'$. El prefijo $X=F+a'+b'$ cumple la condición tardía: $Q\rhd X$, con igual tamaño.
- En el caso 4, el total también cumple la condición tardía. Los demás prefijos cumplen la temprana.

*Ejemplo* (registro, parte P). Sea $c=7$, $\{a,b\}=\{0,1\}$ y $\mu=\{03,14,25\}$.

- Es el caso 4: $a'=3$ y $b'=4$. Vale $F=\{2,5\}$, con la pareja $[2\,5]$.
- $I=0\,1\,2\,3\,4$, $M=2\;5\;3\;4\;[0\,1]$ y $E=[2\,5]\;[0\,3]\;6\;[1\,4]$.
- En esta instancia fallan tirar y empujar desde $I$ (§5, intento 5).

*Comprobación (asistida por cómputo; alcance exacto).* La parte P del control arma $M$ y $E$ en todos los casos con $4\le c\le10$. Son 110825 ternas $(a,b,\mu)$, con $b<n$ y con $b=n$. Comprueba $I\to M$ y $M\to E$ con la definición literal. No hay fallas.

*El orden del control.* La parte P usa un solo orden de $\varphi$: los bloques por su letra menor. Cada pareja de $\hat\varphi$ va en orden creciente. La parte Z recorre todo orden de $\varphi$ en el caso 4, con $5\le c\le8$. Ahí comprueba $I\to M$ con cada orden. No hay fallas.

### 2.2. Corolario AF

**Corolario AF (a mano; candidato).** Sea $S$ con cima $c\ge4$. Supongamos tres cosas.

- $z=c-1$ está en una sola terna.
- Esa terna no contiene a $c$.
- $c-2$ no cierra ternas.

Si el prefijo $0,\dots,c-3$ es bueno, $S$ es bueno.

*Prueba.* Valen las hipótesis de la Proposición AF.

- $c-2$ no cierra ternas. Entonces $W_{c-2}$ no tiene parejas.
- La terna de $z$ no tiene a $c$. Entonces $z$ la cierra, y $W_{c-1}$ tiene una sola pareja.
- Por la misma razón, $z$ es suelta en $W_c$.

Las palabras $W_k$ con $k\le c-3$ son las del prefijo. Su pila termina en una disposición $D$ de $W_{c-3}$. La Proposición U da $D\to I$. La Proposición AF da $I\to M\to E$. La pila del prefijo, con $I$, $M$ y $E$, es una pila de $S$. $\square$

*Consecuencias (a mano; candidatas).*

- (a) AM vale en ese caso. Basta una de las dos pilas: cada una da bueno el prefijo $0,\dots,c-3$.
- (b) Vale la forma pura de G1 para $z=c-1$, si $c-2$ no cierra ternas. La Pregunta G1 trata un punto de una sola terna ([puente](DOMINANCIA_DE_UN_LADO.md), §6). Si la terna de $z$ tiene a $c$, vale la Proposición 4 del puente. Si no, vale el Corolario AF.
- (c) LG1, §1, deduce lo mismo de LG1, sin pedir nada a $c-2$. LG1 es un candidato. Sigue abierto con tres parejas o más en $W_c$ (LG1, §7). El Corolario AF no usa LG1.
- (d) Sea $U$ malo mínimo con cima $c\ge4$. Supongamos que $c-2$ no cierra ternas. Entonces $c-1$ comparte una terna con $c$, o cierra dos ternas o más.

*Prueba de (d).* Supongamos que $c-1$ no comparte terna con $c$. Si $c-1$ no cierra ternas, $W_{c-2}$ y $W_{c-1}$ no tienen parejas. La consecuencia de [Dos sueltas](DOS_SUELTAS.md) lo impide. Si cierra una sola, el Corolario AF da $U$ bueno. Es absurdo. $\square$

La prueba de (d) no usa la criticidad. El punto «Grado de $c-1$» de LG1, §1, usaba la criticidad y LG1.

*Comprobación (asistida por cómputo; alcance exacto).* La parte S del control recorre los sistemas con las hipótesis del corolario. El prefijo $0,\dots,c-3$ es cualquiera. Con $4\le c\le7$ son 9137 sistemas. Todos son buenos.

*Alcance de la comprobación.* Con $c\le7$ esta parte no puede fallar. Los datos publicados ya dan buenos esos sistemas:

- Con $c\le5$, $S$ tiene 6 puntos o menos. Con 10 puntos o menos, un primer prefijo malo tiene 7 o 9 puntos. Lo dice [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §5, punto 3. Entonces $S$ es bueno.
- Con $c=6$, un $S$ malo sería malo mínimo. Su cima sería llena: es un dato completo con 7 puntos (puente, §8). Entonces $z=5$ compartiría una terna con $c$. El corolario lo excluye.
- Con $c=7$, el primer prefijo malo de un $S$ malo tendría 7 puntos. Ningún sistema de 8 puntos es malo mínimo (puente, §8).
- En los seis sistemas malos mínimos de 7 puntos, el punto 5 cierra dos ternas. Lo dice [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §6. El corolario pide que $c-2=5$ no cierre ternas.
- Entonces la parte S comprueba el programa, no el corolario.

*Relación con lo publicado.*

- La Proposición 5 del puente es el caso $b=c-2$. Extiende toda pila de $S\setminus z$. El Corolario AF arma otra pila, desde el prefijo.
- Con $|\mu|\le3$, la conclusión del corolario ya salía de resultados publicados, con cómputo. Están en [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md).
  - Con $|\mu|\le2$, de la Consecuencia 8 (§5).
  - Con $|\mu|=3$, del Teorema T′ (§6), con la Proposición U.
  - Esos resultados dan cadena desde alguna $U_j$. Permiten $z$ en una pareja de $W_c$.
- La misma nota, §6, da datos con $|\mu|=4$. No da teorema.
- La Proposición AF pide $z$ suelta. A cambio, vale con todo $|\mu|$ y es a mano.
- La «Parte conocida» de esa nota, §6, trata $W_{c-1}$ sin parejas, a mano, desde $I$. La Proposición AF es el paso siguiente: una pareja.
- Con dos parejas en $W_{c-1}$, $I$ puede no tener cadena. Lo muestra la fila 11 de LG1, §8 (ver §2.5).

### 2.3. Lema TA: la transición aislada de un lado

**Lema TA (a mano; candidato).** Sean $\nu$ y $\mu$ emparejamientos de las letras $0,\dots,n$, sin parejas comunes. Sea $z=n+1$. Entonces hay $M$ y $E$ con $M\to E$ y letra nueva $z$. Aquí $M$ tiene las parejas $\nu$. $E$ tiene las parejas $\mu$ y la letra $z$ suelta, al final.

*Construcción.* Sea $G$ el grafo de las letras, con las aristas de $\nu$ y de $\mu$.

- Cada letra tiene grado a lo sumo 2. Las componentes son caminos y ciclos.
- Un ciclo alterna $\nu$ y $\mu$. Tiene cuatro letras o más.
- Ordeno las componentes de cualquier modo. Cada componente $K$ da un tramo de $M$ y uno de $E$. Los dos tramos tienen las mismas letras.
- *Camino* $v_1\,v_2\cdots v_s$. Los dos tramos siguen el camino. En $M$ junto las parejas de $\nu$. En $E$ junto las de $\mu$. Cada pareja une dos letras seguidas del camino.
- *Ciclo.* Sea $m$ su letra más pesada. Escribo el ciclo como $x_1\,x_2\cdots x_{2k}$, con $x_{2k}=m$ y $\{x_1,m\}\in\mu$. Entonces $\{x_{2i-1},x_{2i}\}\in\nu$ y $\{x_{2i},x_{2i+1}\}\in\mu$.
  - Tramo de $M$: $[x_1x_2]\,[x_3x_4]\cdots[x_{2k-1}x_{2k}]$.
  - Tramo de $E$: $[x_1x_{2k}]\,[x_2x_3]\cdots[x_{2k-2}x_{2k-1}]$.
- $M$ concatena los tramos de $M$. $E$ concatena los tramos de $E$ y termina en $z$.

*Prueba.* Sea $X$ un prefijo de $M$. Sea $K$ la componente donde termina $X$. Sea $B$ la unión de las componentes anteriores. $B$ es prefijo de $M$ y de $E$. Escribo $X=B\cup Y$.

- *Camino.* Vale $Y=\{v_1,\dots,v_t\}$. Si $t=s$ o $\{v_t,v_{t+1}\}\notin\mu$, $X$ es prefijo de $E$. Sirve por (i). Si no, $X+v_{t+1}$ es prefijo de $E$. Sirve por el Hecho del agregado.
- *Ciclo.* Vale $Y=\{x_1,\dots,x_{2i}\}$, con $1\le i\le k$. Sea $V=B\cup\{x_1,\dots,x_{2i-1}\}+m$. $V$ es prefijo de $E$, de igual tamaño. Vale $X=V-m+x_{2i}$, con $x_{2i}\le m$. Por el Hecho del cambio, $X\preceq V$. Sirve por (i).
- El vacío y el total sirven por (i). $\square$

*Comprobación (asistida por cómputo; alcance exacto).* La parte L del control arma $M$ y $E$ para todo par $(\nu,\mu)$ con $3\le c\le10$. Son 5650712 pares. No hay fallas.

*Otras tres construcciones (parte L).* Cambian el orden de cada ciclo o el lugar de $z$. Los caminos quedan igual.

- *Mínimo al principio, $z$ al final.* Sea $v_1$ la letra más liviana del ciclo, con $\{v_1,v_2\}\in\nu$. $M$ lleva $[v_1v_2]\,[v_3v_4]\cdots$. $E$ lleva $[v_2v_3]\cdots[v_{2k}v_1]$ y termina en $z$.
- *$z$ primero.* Sea $y_1$ la letra más liviana del ciclo, con $\{y_1,y_2\}\in\mu$. $E$ empieza con $z$ y sigue con $[y_1y_2]\,[y_3y_4]\cdots$. $M$ lleva $[y_2y_3]\cdots[y_{2k}y_1]$.
- *Mínimo al final, $z$ al final.* Es la construcción del lema, con el mínimo en el lugar del máximo. Es el control negativo.

*Prueba de las dos primeras (a mano; candidata).* Es la cuenta del Lema TA. Sean $X$, $K$ y $B$ como en esa prueba. Con $z$ primero, el prefijo de $E$ es $B+z$, no $B$.

- Mínimo al principio, ciclo. Sea $X=B\cup\{v_1,\dots,v_{2i}\}$, con $1\le i<k$. Sea $V=B\cup\{v_2,\dots,v_{2i+1}\}$. $V$ es prefijo de $E$, de igual tamaño. Vale $X=V-v_{2i+1}+v_1$. Por el Hecho del cambio, $X\preceq V$. Sirve por (i).
- Mínimo al principio, camino. Es la prueba del lema.
- $z$ primero, ciclo. Sea $X=B\cup\{y_2,\dots,y_{2i+1}\}$, con $1\le i<k$. Sea $V=B\cup\{z,y_1,\dots,y_{2i}\}$, prefijo de $E$. Vale $V^-=X-y_{2i+1}+y_1$. Por el Hecho del cambio, $V^-\preceq X$. Sirve por (ii).
- $z$ primero, camino. Sea $X=B\cup\{v_1,\dots,v_t\}$. Sirve $X+z$ por (ii), si es prefijo de $E$. Si no, $\{v_t,v_{t+1}\}\in\mu$. Entonces sirve $X-v_t+z$ por (i), con el Hecho del cambio.
- Mínimo al principio, resto. Un ciclo entero, el vacío y el total sirven por (i).
- $z$ primero, resto. Sea $X$ el total o un prefijo que cierra un ciclo. Sirve $X+z$ por (ii).
- $z$ primero, vacío. Sirve por (i). $\square$

*Comprobación (asistida por cómputo; alcance exacto).* La parte L arma las dos en los 5650712 pares. No hay fallas.

*El control negativo.* Falla en todo par con algún ciclo. Sin ciclos coincide con el lema y vale.

- *Prueba (a mano).* Sea $B$ la unión de las componentes anteriores a un ciclo. Sea $\ell$ el mínimo del ciclo y $x_1$ su compañera en $\mu$. Sea $x_2$ la compañera de $x_1$ en $\nu$.
- El prefijo $B+x_1+x_2$ de $M$ no tiene servidor. $E$ no tiene prefijo de tamaño $|B|+3$.
- El prefijo $B+x_1+\ell$ de $E$ no sirve por (i): vale $\ell<x_2$. $\square$
- *Comprobación.* La parte L cuenta 617532 pares con algún ciclo. El control negativo falla justo en esos pares.

*Ejemplo con $c=5$* (registro, parte L). Sea $\nu=\{01,23\}$ y $\mu=\{02,13\}$. Hay un solo ciclo, de cuatro letras.

- Lema TA y mínimo al principio: $M=[0\,1]\;[2\,3]$ y $E=[1\,3]\;[0\,2]\;4$. Vale $M\to E$.
- $z$ primero: $M=[2\,3]\;[0\,1]$ y $E=4\;[0\,2]\;[1\,3]$. Vale $M\to E$.
- Mínimo al final: la misma $M$ y $E=[0\,2]\;[1\,3]\;4$. El prefijo $\{2,3\}$ no tiene servidor.

*Qué es antecedente y qué es nuevo.*

- La descomposición en caminos y ciclos ya está publicada, con pesos. Tres ejemplos:
  - el Lema T de [Rectas de tres](../../avances-2026-11-28/rectas-de-tres/RESULTADO.md), §4;
  - el Corolario (transición aislada) de [Último punto libre](ULTIMO_PUNTO_LIBRE.md), §3;
  - el Lema 3 de [Filas sueltas](FILAS_SUELTAS.md), que cita el mismo argumento en otras dos notas.
- [La concordancia](CONCORDANCIA_NOV_DIC.md) identifica el Lema T con ese Corolario.
- La construcción del Lema TA es la condición 2 invertida del Lema B. Ese lema está en Último punto libre, §3.
  - Esa nota dice que el Lema B vale invirtiendo a la vez los dos órdenes.
  - La traducción es $x_i=v_{2k+1-i}$. Queda $x_{2k}=v_1$. La letra nueva queda después del tramo, como $z$.
  - La condición 2 pide que $v_1$ sea la más pesada de $v_1,v_3,\dots,v_{2k-1}$. El máximo del ciclo la cumple.
  - Con ciclos de cuatro letras, la construcción es también la condición 1, sin invertir.
- Mínimo al principio es la condición 1 de ese Lema B. Es también el Lema 3 de Filas sueltas.
- $z$ primero es el Lema T de Rectas de tres. El control negativo es ese Lema T con $z$ movida al final.
- El puente, §6, también pone $z$ primero, con $z$ aislado. Ahí $z$ va primero en varias disposiciones. Acá va primero solo en $E$.
- Los antecedentes prueban la construcción con pesos. El Lema 1 del [puente](DOMINANCIA_DE_UN_LADO.md), §3, pasa de un lado a pesos, no al revés. No hallé un resultado publicado que pase de pesos a un lado.
- Nuevo: el enunciado de un lado y su prueba en ese modelo. Antecedente: la construcción y la forma de la cuenta.
- El puente, §8, cita los ciclos alternados como obstrucción para encadenar.
- Nombres: en «Lema TA» y «Corolario TA», «TA» abrevia «transición aislada». No es el Teorema TA de [Un punto pesado borrado arriba](../../avances-2026-11-30/punto-arriba/RESULTADO.md). Ese teorema trata otro problema.

### 2.4. Corolario TA

**Corolario TA (a mano; candidato).** Sea $S$ con cima $c\ge4$. Supongamos que $c-3$ y $c-2$ no cierran ternas. Supongamos que $z=c-1$ no comparte terna con $c$. Si el prefijo $0,\dots,c-4$ es bueno, $S$ es bueno.

*Prueba.* La pila del prefijo termina en una disposición $D$ de $W_{c-4}$. El Lema TA da $M$ y $E$, con $n=c-2$. Su hipótesis vale: $z$ es suelta en $W_c$. La Proposición de [Dos sueltas](DOS_SUELTAS.md) lleva $D$ a $M$ en tres transiciones. Sus centros son $c-4$, $c-3$, $c-2$ y $c-1$. Pide $W_{c-3}$ y $W_{c-2}$ sin parejas. Después va $M\to E$. $\square$

*Consecuencias (a mano; candidatas).*

- (a) AM vale si $z=c-1$ y si $c-3$ y $c-2$ no cierran ternas. El grado de $z$ no importa.
- (b) Sea $U$ malo mínimo con cima $c\ge4$. Entonces $c-3$ o $c-2$ cierra una terna, o $c-1$ comparte una con $c$.

*Comprobación (asistida por cómputo; alcance exacto).* La parte T del control recorre los sistemas con las hipótesis del corolario. El prefijo $0,\dots,c-4$ es cualquiera. Con $4\le c\le7$ son 11479 sistemas. Todos son buenos.

*Alcance de la comprobación.* Con $c\le7$ esta parte tampoco puede fallar. Vale el argumento del §2.2. El Corolario TA también excluye que $z$ comparta terna con $c$. También pide que $c-2$ no cierre ternas.

*Relación con lo publicado.* Con $|\nu|\le2$ y $|\mu|\le2$, la conclusión ya salía de resultados publicados, con cómputo. Es la Consecuencia 8 de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §5. Hace falta además la Proposición U un nivel más abajo. Da el paso de $W_{c-4}$ a $W_{c-3}$.

### 2.5. Observación de varias parejas: el Corolario AL

**Observación de varias parejas (a mano; lectura de una prueba publicada; candidata).** El Lema de alineación y el Corolario AL están en LG1, §4.2. Valen con cualquier cantidad de parejas en $W_{c-1}$.

*Prueba.* Releí las dos pruebas.

- Las parejas de $M$ sin $h$ son bloques de $M$ y de $D''$. No cambian los prefijos.
- Los prefijos de $M$ siguen en dos clases. Son los $Y\subseteq R$ y los $Y+h$ con $Y$ tardío.
- El resto usa el Lema del lugar de $z$. Usa también los Hechos de la vuelta y de la regla (ii). Ninguno cuenta parejas.
- En el enunciado, «la pareja» pasa a ser «la pareja de $h$». $\square$

*Comprobación (asistida por cómputo; alcance exacto).* La parte A del control toma toda $M$ y toda $E_0$ de $W'_c$ con $M-n\to E_0$. Toma como $Q$ todo prefijo de $E_0$ con $R\rhd Q$. Si $R$ es el total de $M-n$, toma $Q=E_0$ entera, como el lema. Arma $E$ con $z$ tras $Q$ y comprueba $M\to E$.

- Con $4\le c\le7$ recorre todo $\nu$. Con $c=8$ recorre los $\nu$ de dos y tres parejas.
- Son 285174983 ternas $(M,E_0,Q)$. De ellas, 279002141 tienen dos parejas o más. No hay fallas.

*Alcance.* LG1 es falso con dos parejas en $W_{c-1}$: fila 11 de LG1, §8. Ahí $c=7$, $\nu=\{04,15\}$, $\mu=\{01,23,45\}$ y $D=I$. La parte K del control halla 2 disposiciones $M$ con $I\to M$. Ninguna tiene continuación en $W_7$. Ninguna tiene $M-n$ con continuación en $W'_7$. Es lo que predice la observación.

## 3. Casos publicados de AM

La tabla junta resultados publicados. Cada fila da una pila de $S$. La columna «pila» dice de dónde sale.

| caso | pila | resultado | estado de la cita |
|---|---|---|---|
| La cima está en a lo sumo una terna. | $S\setminus c$ | Hecho 8, consecuencia 1 ([puente](DOMINANCIA_DE_UN_LADO.md), §6) | a mano |
| La cima está en exactamente dos ternas, de parejas no separadas. | $S\setminus c$ | Lema P, consecuencia 1 ([Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7) | a mano |
| La cima está en exactamente dos ternas. $c-1$ cierra a lo sumo una. | prefijo $0..c-2$ | Lemas S y S′, consecuencia 6 ([Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7) | a mano |
| $c-2$ y $c-1$ no cierran ternas. | prefijo $0..c-3$ | Proposición de [Dos sueltas](DOS_SUELTAS.md) | a mano |
| $c-2$ no cierra ternas. $c-1$ y $c$ cierran a lo sumo dos cada uno. | prefijo $0..c-3$ | Consecuencia 8 ([Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §5) | a mano más cómputo |
| $c-2$ no cierra ternas. $c-1$ cierra a lo sumo una. La cima está en exactamente tres ternas. | prefijo $0..c-3$ | Teorema T′ y Proposición U ([Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §6) | a mano más cómputo |
| $c-2$ cierra una sola terna. $c-1$ y $c$ cierran a lo sumo dos cada uno. | prefijo $0..c-3$ | Consecuencia 14 ([Tres pasos con una pareja](TRES_PASOS_UNA_PAREJA.md), §5) | a mano más cómputo |
| $z$ está aislado. | $S\setminus z$ | Hecho 6 (a) o (c) ([puente](DOMINANCIA_DE_UN_LADO.md), §6) | a mano |
| $z$ tiene grado 1, con terna $\{a,z,z+1\}$ y $a<z$. | $S\setminus z$ | Proposición 4 ([puente](DOMINANCIA_DE_UN_LADO.md), §6) | a mano |
| $z$ tiene grado 1, con terna $\{a,z-1,z\}$ y $a<z-1$. $z-1$ no cierra ternas. | $S\setminus z$ | Proposición 5 ([puente](DOMINANCIA_DE_UN_LADO.md), §6) | a mano |

*Lectura.*

- Las siete primeras filas no miran $z$. Dan $S$ bueno desde $S\setminus c$, por restricción a un prefijo.
- Las tres últimas usan solo $S\setminus z$. En la fila de la Proposición 4 vale $z+1\ne c$. Entonces la terna de $z$ no tiene a $c$.
- Ninguna fila usa las dos pilas a la vez. AM pide las dos como hipótesis.
- La tabla no es exhaustiva. Otras notas tratan la cima en tres y cuatro ternas. Ejemplos: [La cima en tres ternas](CIMA_TRES_TERNAS.md), [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md) y [La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md).

*Cuatro casos particulares.*

- **$W_c$ con a lo sumo una pareja.** Es la primera fila. Tomo la pila de $S\setminus c$. Agrego la disposición $A$ de la prueba del Hecho 8.
- **La cima en una sola terna.** Es el mismo caso.
- **$z=c-1$.** Valen las filas del Hecho 6 y de la Proposición 5, y el §2. Supongamos que $c-2$ no cierra ternas. Entonces el grado 0 y el grado 1 quedan cubiertos.
- **$z$ el punto más liviano ($z=0$).** Solo sale el caso aislado: Hecho 6 (a). Con grado 1 o más no hallé herramienta. Con grado 1, lo daría una respuesta afirmativa a la Pregunta D2 (puente, §8). Es su forma equivalente con $z=0$. D2 no tiene prueba.

## 4. Datos

### 4.1. Listas universales (asistido por cómputo; alcance exacto)

Supuestos: $W_{c-2}$ sin parejas y $z$ suelta en $W_c$. La parte U del control recorre todo par $(\nu,\mu)$ de emparejamientos disjuntos de $0,\dots,n$. La tabla da los pares sin cadena desde ninguna $U_j$.

| $c$ | $\lvert\nu\rvert=1$ | $\lvert\nu\rvert=2$ | $\lvert\nu\rvert=3$ | $\lvert\nu\rvert=4$ |
|---|---|---|---|---|
| 7 | 0 de 990 | 0 de 2610 | 0 de 765 | — |
| 8 | 0 de 4326 | 0 de 19320 | 664 de 17325 | — |
| 9 | 0 de 19264 | 20 de 130620 | 17399 de 236880 | 19494 de 53865 |

- Con una pareja y $c\le9$, $U_0$ e $I$ tienen cadena en todos los pares. Para $I$ es la Proposición AF.
- Con dos parejas y $c=7$, $I$ no tiene cadena en 6 pares.
- Para todo $c$, alguna $M$ tiene continuación: es el Lema TA. Puede faltar una $U_j$ con $U_j\to M$.
- Con $c\le8$, el registro lo confirma en la columna sinM. Esa columna mira los pares sin cadena desde las $U_j$.

### 4.2. Límite de la Proposición AF (asistido por cómputo; alcance exacto)

La parte F del control pone $z$ en una pareja de $W_c$. Mantiene $W_{c-2}$ sin parejas y una pareja en $W_{c-1}$. Entonces $I$ puede no tener cadena.

La parte F aparta los casos incompatibles. En ellos la compañera de $z$ en $\mu$ es $a$ o $b$. Entonces la terna $\{a,b,z\}$ compartiría dos puntos con la de $z$ y $c$.

- Con $c=6$ falla en 6 casos compatibles. El primero es $\nu=\{34\}$ y $\mu=\{03,14,25\}$.
- Esa instancia ya está en [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, «El límite de la hipótesis». Ahí aparece con $C=I$, sin cadena.
- Es también el ejemplo de $U_0$ en [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §6. Ahí tampoco hay cadena desde $U_0$.
- Con $c=7$ falla en 24 casos compatibles.
- Con $c=8$ y $|\mu|=4$ falla en 120 de 1260 casos compatibles. La parte F aparta otros 630, incompatibles.
- [La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md), §4.3, da la misma cuenta. Son 120 de 1260 ventanas finales $(1,4)$ con $c=8$.
- Entonces la Proposición AF necesita $z$ suelta.

### 4.3. Visto en datos

- Con una pareja y $z$ suelta, $U_0$ tiene cadena hasta $c=9$. No sé si vale siempre. No tiene prueba.
- Sea $M$ la de la Proposición AF, con $\varphi$ en el orden del control (§2.1). En el caso cruzado, $M$ falla con $z$ al final. Pasa en todos los casos cruzados con $c\le8$ (§5, intento 7). No tiene prueba.
  - Con otros órdenes es falso desde $c=7$. Con $c=7$, otro orden admite $z$ al final en 4 de 90 casos cruzados. Con $c=8$, en 19 de 420.
  - Ejemplo con $c=7$: $\{a,b\}=\{0,2\}$ y $\mu=\{03,25\}$. Vale $F=\{1,4\}$, con dos letras sueltas.
  - Con $\hat\varphi=1\;4$, el orden del control, ninguna $E$ con $z$ al final cumple $M\to E$.
  - Con $\hat\varphi=4\;1$ queda $M=4\;1\;3\;5\;[0\,2]$. Vale $M\to E$ con $E=[2\,5]\;[0\,3]\;1\;4\;6$. La parte Z halla tres $E$ así.
  - La segunda vuelta de la [revisión](REVISION_AMALGAMA_CASOS_CHICOS.md) halló el ejemplo. Sus cuentas coinciden con las de la parte Z.

Las partes S y T no dan datos sobre los corolarios. Con $c\le7$ no pueden fallar (§2.2).

## 5. Intentos fallidos

Cada intento tiene un contraejemplo del control. Uso «$z$ suelta» en todos. Las partes V, J y C recorren $b<n$. Con $b=n$ vale la Proposición 5 del puente.

1. **Alguna $U_j$ tiene cadena, con dos parejas en $W_{c-1}$.** Falla con $c=9$ en 20 pares, todos con $|\mu|=4$. El primero es $\nu=\{45,67\}$ y $\mu=\{04,15,26,37\}$. Con $c\le8$ y dos parejas no hay fallas. Con tres parejas falla desde $c=8$: $\nu=\{03,14,25\}$ y $\mu$ vacío. Ahí AM vale por la primera fila del §3. Falla el método, no AM.
   - La falla está en el paso desde las $U_j$. Ninguna $U_j$ tiene continuación en $W_7$. Entonces no depende de $\mu$.
   - Ese $\nu$ ya está publicado. Está en [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §7 (a), con $\mu=\{45,67\}$.
   - Está también en Once puntos, §7, «La restricción hace falta».
   - Fuente: parte U y su ejemplo.
2. **El Corolario AL desde alguna $U_j$, con una pareja.** Pedí $M$ con $U_j\to M$ y $M-n$ con continuación en $W'_c$. Falla con $c=9$ en 12 pares. El primero es $\nu=\{45\}$ y $\mu=\{04,16,27,35\}$. La Proposición AF sí da cadena ahí. Fuente: parte U.
3. **Vecinas o jugada desde alguna $U_j$** (LG1, §5.3 y §5.4). Falla con $c=6$ en 6 casos. El primero es $\{a,b\}=\{0,2\}$ y $\mu=\{01,23\}$. Fuente: parte V.
4. **La hipótesis de LG1 para alguna $U_j$.** Pedí $U_j$ con continuación en $W'_c$. Falla con $c=8$ en 50 casos. El primero es $\{a,b\}=\{0,1\}$ y $\mu=\{03,14,25\}$. Entonces LG1 no se aplica directo a las listas universales. Fuente: parte V.
5. **Tirar y empujar desde $I$** (LG1, §5.4). Tirar mueve $b$ junto a $a$. Empujar mueve $a$ junto a $b$. La letra $n$ va en cualquier lugar. Pedí una de esas $M$ con $I\to M$ y continuación. Falla con $c=7$ en 2 casos. El primero es el ejemplo del §2.1. Con $c=8$ falla en 30 casos. Con $c=9$, en 186 con $|\mu|=3$ y en 510 con $|\mu|=4$. Es la fila 5 de LG1, §8, con $D=I$. Fuente: parte J.
6. **Lista común desde alguna $U_j$.** Las parejas de $\nu$ y de $\mu$ van seguidas en una misma lista. Falla con $c=7$ en 2 casos. El primero es $\{a,b\}=\{3,4\}$ y $\mu=\{05,13,24\}$. Ahí hay 140 pares $(M,E)$ con cadena desde alguna $U_j$, con otras formas. Fuente: parte C.
7. **$z$ al final con la $M$ de la Proposición AF.** Puede fallar en el caso 4, cruzado o no. El caso 4 es cruzado si además $a'>b$.
   - La $M$ depende del orden de $\varphi$. Las cuentas que siguen usan el orden del control (§2.1).
   - Con $c=5$ falla en 7 de 8 casos 4. Con $c=6$, en 31 de 40.
   - Con $c=7$ falla en 190 de 240. Con $c=8$, en 848 de 1120.
   - Falla en todos los casos cruzados: 3, 15, 90 y 420. Con otros órdenes no siempre falla (§4.3).
   - La parte Z recorre también todo orden de $\varphi$. Hay casos 4 donde fallan todos los órdenes.
   - Con $c=8$, fallan todos en 401 casos cruzados y en 414 no cruzados.
   - Con $c=5$, $F$ es vacío en el caso 4. Los dos ejemplos que siguen no dependen del orden.
   - Ejemplo cruzado con $c=5$: $\{a,b\}=\{0,1\}$ y $\mu=\{02,13\}$. Ahí $M=2\;3\;[0\,1]$.
   - Hay 2 disposiciones $E$ con $z$ al final. En las dos, el prefijo $\{2,3\}$ no tiene servidor. Es fácil verlo a mano.
   - Ejemplo no cruzado con $c=5$: $\{a,b\}=\{0,2\}$ y $\mu=\{01,23\}$. Ahí $M=1\;3\;[0\,2]$.
   - $E=[0\,1]\;[2\,3]\;4$ no sirve al prefijo $\{1,3\}$. $E=[2\,3]\;[0\,1]\;4$ no sirve al prefijo $\{1\}$.
   - El caso 4 lo arregla con $z$ en el medio.
   - Otra $M$ admite $z$ al final. La parte Z la halla en todos los casos 4 con $c\le8$.
   - Desde otra $D$ puede no haber cadena con $z$ al final. Es la fila 4 de LG1, §8.
8. **Mínimo al final y $z$ al final, en el Lema TA.** Es el Lema T de Rectas de tres con $z$ movida al final. Falla en todo par con algún ciclo (§2.3). Las construcciones con el mínimo de los antecedentes no fallan de un lado. De las cuatro construcciones del §2.3, solo falla esta.

## 6. Qué no dice

- No prueba AM en general. No prueba la cima llena. No prueba la criticidad.
- No trata $z=c-1$ cuando $c-2$ cierra ternas. Es el terreno de LG1.
- No trata $z$ de grado 2 o más, salvo en el Corolario TA.
- No trata $z$ más liviano que $c-1$, salvo en los casos publicados del §3.
- No dice que la Proposición AF valga con dos parejas en $W_{c-1}$. La fila 11 de LG1, §8, lo impide.
- No dice que la Proposición AF valga con $z$ en una pareja de $W_c$. El §4.2 lo impide.
- No dice que el corte en el mínimo falle de un lado. En el §2.3, falla solo el mínimo al final con $z$ al final.
- Los datos del §4 no prueban nada fuera de su alcance.
- No trata pesos generales, rectas largas ni otras pilas.

## 7. Dependencias y antecedentes

| resultado | usa | estado de lo usado |
|---|---|---|
| Proposición AF | Las definiciones y las tres cuentas del §1.4 | a mano |
| Corolario AF | Proposición AF; Proposición U ([Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7); restricción a un prefijo | Proposición U: a mano, revisada en la octava ronda de su nota |
| Consecuencias del Corolario AF | Proposición 4 del [puente](DOMINANCIA_DE_UN_LADO.md); consecuencia de [Dos sueltas](DOS_SUELTAS.md) | a mano, publicados |
| Lema TA | Hechos del agregado y del cambio | a mano |
| Corolario TA | Lema TA; Proposición de [Dos sueltas](DOS_SUELTAS.md) | a mano; [revisión favorable](REVISION_DOS_SUELTAS.md) |
| Observación de varias parejas | Lema de alineación y Corolario AL ([LG1](LG1_ALINEACION.md), §4.2), con las herramientas del §4.1 | a mano; candidatos; [revisados](REVISION_LG1_ALINEACION.md) |

*Antecedentes.* Busqué con `grep -rl --include='*.md'` en todo el repositorio. Patrones:

- «amalgama», «pareja al final», «lista creciente», «U_{c-3}», «lista universal», «listas universales» y «Pregunta U».
- «ciclos alternados», «ciclo alternado», «caminos y ciclos», «transición aislada» y «existen disposiciones».
- «dos palabras sin parejas», «cierra alguna terna», «c-3$ cierra» y «W_{c-3}$ y $W_{c-2}$ sin parejas».
- «varias parejas», «cualquier cantidad de parejas» y «más de una pareja».
- Los nombres nuevos: «Proposición AF», «Corolario AF», «Lema TA» y «Corolario TA».
- También «Observación de varias parejas», «Hecho del agregado», «Hecho del cambio» y «Hecho del mínimo».

Hallazgos:

- «amalgama» aparece solo en LG1, en [su revisión](REVISION_LG1_ALINEACION.md) y en [el relevo](CONTINUAR_22.md).
- «pareja al final» aparece en otras notas, con otras construcciones.
- «lista creciente» y «U_{c-3}» llevan a Tres pasos con dos parejas. Ahí están la «Parte conocida» y los Teoremas T y T′.
- Llevan también a La cima en cuatro ternas, §4.3. Llevan a la Proposición L de La cima en tres ternas. Esa Proposición L trata otra lista y otro paso.
- Llevan además a otras notas y a sus revisiones. No hallé ahí la construcción de la Proposición AF.
- «caminos y ciclos» y los ciclos alternados aparecen en muchas notas. Revisé las que nombran el modelo de un lado.
- En ese modelo solo el puente, §8, los usa. Los cita como obstrucción para encadenar.
- Las notas con la construcción usan pesos. Ejemplos: Rectas de tres, Último punto libre y Filas sueltas. El §2.3 compara cada una con el Lema TA.
- «Teorema TA» aparece en Un punto pesado borrado arriba. Trata otro problema.
- LG1, §8, tiene tres filas cercanas. La fila 4 trata $z$ al final. La fila 5 trata tirar y empujar. La fila 11 trata dos parejas.
- «varias parejas» y sus variantes no hablan del Corolario AL.
- Los patrones sobre $c-3$ no dieron resultados. Los nombres nuevos no aparecen.
- El Hecho del agregado está dentro de la prueba del Hecho de la vuelta. El Hecho del mínimo está dentro de la prueba de la Proposición U.

Según esta búsqueda:

- Son nuevos los enunciados de la Proposición AF y de los dos corolarios. También sus pruebas a mano.
- Con pocas parejas, las conclusiones de los dos corolarios ya salían de resultados con cómputo. Son la Consecuencia 8 y el Teorema T′ (§2.2 y §2.4).
- El enunciado de un lado del Lema TA es nuevo. Su construcción y la forma de su cuenta vienen de los antecedentes con pesos (§2.3).
- La Observación de varias parejas es una lectura de LG1.

## 8. Programas

- [control_amalgama.cpp](control_amalgama.cpp): un solo programa, determinista. Reimplementa el modelo con la definición literal. No lee otros archivos.
  - Compilar: `clang++ -O2 -std=c++17 -o control_amalgama control_amalgama.cpp`.
  - Correr: `./control_amalgama > amalgama.log`.
  - Resultados: P (§2.1), S (§2.2), L (§2.3), T (§2.4), A y K (§2.5).
  - La parte L arma las cuatro construcciones del §2.3. Cuenta los pares con algún ciclo.
  - La parte Z recorre todo orden de $\varphi$ en el caso 4.
  - Datos: F (§4.2), U (§4.1) y Z (§4.3).
  - Intentos: U, V, J, C y Z (§5).
  - Cada parte imprime sus cuentas y el primer ejemplo de cada cuenta.
- [amalgama.log](amalgama.log): la salida completa de la versión final.
  - El resumen final da los totales y las fallas de los enunciados probados: 0.
  - La última línea da el tiempo de procesador: 43.7 s en esta corrida. Es la única línea que cambia entre corridas.
