# El paso abstracto por clases de peso

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Tres pasos en el tipo L](TRES_PASOS_TIPO_L.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

*Alcance del título.* Un paso abstracto: un destino con exactamente dos parejas y con la letra nueva suelta. La nota prueba dos lemas sobre ese paso. Da los casos mínimos del régimen, con hasta tres parejas en $S$ y hasta siete letras de más. No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro.

## Resumen

- **Lema de clases (§2; a mano).** Una continuación sigue siendo continuación si reordenamos una clase de peso en el orden del origen.
- **Corolario 1 (§2).** «$S$ tiene continuación» depende solo de la palabra de clases de $S$.
- **Corolario 2 (§3).** En dos pasos, «$C$ tiene cadena» depende solo de la palabra de clases finas de $C$.
- **Lema de borrado (§4; a mano).** Una letra suelta que conserva su lugar, o lo atrasa en uno, se quita del origen y del destino. La transición se conserva.
- **Corolario 3 (§4).** En un caso mínimo, toda continuación mueve a cada letra suelta de más.
- **Datos (§5; cómputo).** Los casos mínimos del régimen con hasta tres parejas en $S$, por palabras de clases, con una a siete letras de más. Con cinco, seis y siete no hay ninguno.
- **Lo que queda (§7).** Una cota para toda cantidad de letras: la Hipótesis U. La nota no la prueba.

## 1. Marco

Las definiciones de disposición, prefijo y transición son las de [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1 y §2. Las repetimos en la forma que usa esta nota.

*El paso.* Sea $L$ un conjunto de letras con pesos distintos. Sea $g$ una letra más pesada que todas: la *letra nueva*. Sean $a<b<e<f$ cuatro letras de $L$.

- El *origen* $S$ es una disposición de $L$: un orden de bloques. Un bloque tiene una letra, o dos. Un bloque de dos letras es una *pareja de $S$*. Las parejas $\{a,b\}$ y $\{e,f\}$ no son parejas de $S$.
- El *destino* $Y$ es una disposición de $L\cup\{g\}$. Sus parejas son $\{a,b\}$ y $\{e,f\}$. Las demás letras son sueltas. La letra $g$ es suelta.
- Un *prefijo* es la unión de los primeros bloques. Un prefijo *propio* no es vacío ni total.

*Servir.* Sea $P$ un prefijo propio de $S$ y sea $V$ un prefijo propio de $Y$. $V$ *sirve* a $P$ si vale (i) o (ii).

- (i) $|V|=|P|$ y $P\preceq V$.
- (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.

El orden $\preceq$ es el de Gale: compara las letras ordenadas, una a una.

*Continuación.* $Y$ *continúa* a $S$ si todo prefijo propio de $S$ tiene un prefijo propio de $Y$ que lo sirve. Escribimos $S\to Y$. $S$ *tiene continuación* si existe tal $Y$.

*Cuentas.* Para un conjunto $X$ y un umbral $t$, sea $L_t(X)$ la cantidad de letras de $X$ más livianas que $t$. Con $|P|=|V|$, vale $P\preceq V$ si y solo si $L_t(V)\le L_t(P)$ para todo $t$. Entonces:

- (i) dice: $|V|=|P|$, y $L_t(V)\le L_t(P)$ para todo $t$.
- (ii) dice: $|V|=|P|+1$, y $L_t(V)\ge L_t(P)$ para todo $t\le g$.

En (ii) usamos que $g$ es la letra más pesada: $L_t(P\cup\{g\})=L_t(P)$ si $t\le g$.

*Lugar.* El *lugar* de una letra suelta en una disposición es la cantidad de letras hasta ella, incluida.

*Letras de más y clases.* Una *letra de más* es una letra de $L$ fuera de $a$, $b$, $e$ y $f$. Sea $k$ su cantidad. Cada letra de más $x$ tiene una *clase*:

| Clase | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Peso | $x<a$ | $a<x<b$ | $b<x<e$ | $e<x<f$ | $x>f$ |

*Palabra de clases.* Es $S$ con cada letra de más cambiada por su clase. Conserva los bloques, y los lugares de $a$, $b$, $e$ y $f$.

*Régimen.* $S$ está en el *régimen* si el bloque de $e$ y el de $f$ están estrictamente entre el bloque de $a$ y el de $b$. Es el régimen de [Las parejas del tipo L](PAREJAS_TIPO_L.md), con $a,b,e,f$ en lugar de $p,h,r,r'$.

*Reducción y caso mínimo.* Son los del [relevo](CONTINUAR_22.md), sección «Tipo L: el problema de un paso». Una *reducción* de $S$ parte una pareja en dos letras sueltas vecinas, en cualquiera de los dos órdenes, o quita una letra suelta de más. $S$ es un *caso mínimo* si tiene continuación y ninguna reducción suya la tiene.

**Lema H** ([Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2). Insertar una letra suelta conserva la transición, si entra justo después de un prefijo del origen y de un prefijo del destino que lo sirve. Entonces «tiene continuación» sube al insertar una letra suelta. También sube al unir dos letras vecinas en una pareja: el origen pierde un prefijo y no gana ninguno.

## 2. Lema de clases

*Intervalo.* Un conjunto $K$ de letras de $L$ es un *intervalo* si ninguna letra fuera de $K$ pesa entre dos letras de $K$. Cuentan todas las letras de $L\cup\{g\}$.

**Lema de clases.** Sea $S\to Y$. Sea $K$ un intervalo de letras de $L$, todas sueltas en $Y$. Fijamos un orden de $K$: el de los bloques de $S$, con las dos letras de una pareja de $S$ en cualquier orden. Sea $Y'$ la disposición que sale de $Y$ así: las letras de $K$ ocupan los mismos lugares que en $Y$, en el orden fijado. Las demás letras no se mueven. Entonces $S\to Y'$.

*Prueba.* Sea $P$ un prefijo propio de $S$ y sea $V$ el prefijo de $Y$ que lo sirve. Sea $V'$ el prefijo de $Y'$ del mismo tamaño. Es un prefijo propio: $Y$ e $Y'$ tienen los mismos bloques. Probamos que $V'$ sirve a $P$ por la misma regla.

Sea $k_1,k_2,\dots$ el orden fijado de $K$. Sea $q=|P\cap K|$ y sea $n=|V\cap K|=|V'\cap K|$.

- $P$ es una unión de bloques iniciales de $S$. Entonces $P\cap K=\{k_1,\dots,k_q\}$.
- $Y'$ pone las letras de $K$ en el orden fijado. Entonces $V'\cap K=\{k_1,\dots,k_n\}$.

Sea $\lambda$ el peso de la letra más liviana de $K$. Sea $\mu$ el peso de la letra más liviana entre las más pesadas que toda $K$. Existe, porque $g$ pesa más que toda $K$. Entonces $\mu\le g$.

*Umbrales de afuera.* Sea $t\le\lambda$ o $t\ge\mu$. Las letras de $K$ quedan todas de un mismo lado de $t$. $V$ y $V'$ tienen las mismas letras fuera de $K$ y la misma cantidad de letras de $K$. Entonces $L_t(V')=L_t(V)$.

*Umbrales de adentro.* Sea $\lambda<t<\mu$. $K$ es un intervalo, y ninguna letra fuera de $K$ pesa entre la más pesada de $K$ y $\mu$. Entonces una letra fuera de $K$ pesa menos que $t$ si y solo si pesa menos que $\lambda$. Entonces, para todo conjunto $X$,

$$L_t(X)=L_\lambda(X)+\#\{z\in X\cap K:\ z<t\},\qquad L_\mu(X)=L_\lambda(X)+|X\cap K|.$$

Sea $\Delta_t=L_t(V')-L_t(P)$. Sale

$$\Delta_t=\Delta_\lambda+\#\{i\le n:\ k_i<t\}-\#\{i\le q:\ k_i<t\}.$$

- Si $n\le q$, la resta de los dos últimos términos está entre $-(q-n)$ y 0. Entonces $\Delta_\mu\le\Delta_t\le\Delta_\lambda$.
- Si $n>q$, esa resta está entre 0 y $n-q$. Entonces $\Delta_\lambda\le\Delta_t\le\Delta_\mu$.

En los dos casos $\Delta_t$ queda entre $\Delta_\lambda$ y $\Delta_\mu$.

*Cierre.* Por los umbrales de afuera, $\Delta_\lambda$ y $\Delta_\mu$ valen lo mismo para $V$ y para $V'$.

- Si $V$ sirve por (i), $\Delta_\lambda\le 0$ y $\Delta_\mu\le 0$. Entonces $\Delta_t\le 0$ para todo $t$.
- Si $V$ sirve por (ii), $\Delta_\lambda\ge 0$ y $\Delta_\mu\ge 0$, porque $\lambda<\mu\le g$. Entonces $\Delta_t\ge 0$ para todo $t\le g$.

$V'$ sirve a $P$. $\blacksquare$

*Sobre las hipótesis.* La prueba no usa cuántas parejas tiene $Y$, ni cuáles son. Usa que las letras de $K$ son sueltas en $Y$, que $K$ es un intervalo y que $g$ pesa más que toda letra de $K$.

**Corolario 1 (palabra de clases).** Sean $S$ y $S^\circ$ dos orígenes con la misma palabra de clases. $S$ tiene continuación si y solo si $S^\circ$ la tiene.

*Prueba.* Cada clase es un intervalo de letras sueltas en $Y$. Sea $S\to Y$. Aplicamos el Lema de clases a las cinco clases, una por vez. Cada paso conserva el orden de las otras clases. Queda una $Y$ con cada clase en el orden de $S$.

Sea $Y^\circ$ la disposición con los mismos bloques que $Y$: en cada lugar de una letra de clase $j$ va una letra de clase $j$ de $S^\circ$, en el orden de $S^\circ$. Sean $P^\circ$ y $V^\circ$ los prefijos de $S^\circ$ y de $Y^\circ$ con los tamaños de $P$ y de $V$.

- *Umbrales de borde.* Sea $t$ un umbral que no separa letras de una misma clase. $L_t$ de un prefijo cuenta clases enteras y letras de $a,b,e,f$. Esas cantidades se leen en la palabra de clases y en los bloques de $Y$. Entonces $L_t(P^\circ)=L_t(P)$ y $L_t(V^\circ)=L_t(V)$.
- *Umbrales de adentro de una clase.* Vale la cuenta de la prueba anterior, con $S^\circ$ e $Y^\circ$: $\Delta_t$ queda entre sus valores en los dos bordes de la clase.

Entonces $V^\circ$ sirve a $P^\circ$ por la misma regla. Vale $S^\circ\to Y^\circ$. El recíproco es simétrico. $\blacksquare$

*Sobre las hipótesis.* La prueba no usa que las parejas de $Y$ sean $\{a,b\}$ y $\{e,f\}$ con $a<b<e<f$. Vale con dos parejas cualesquiera de $Y$: la clase de una letra es la cantidad de letras de esas parejas más livianas que ella.

*Un procedimiento exacto.* Por el Corolario 1, alcanza con buscar los bloques de $Y$ por clases y comprobar (i) y (ii) en los nueve umbrales de borde. El programa de §5 hace eso. La cantidad de palabras de clases es mucho menor que la de disposiciones con pesos.

## 3. Dos pasos

*La ventana abstracta.* $C$ es una disposición de $L$. $B$ es una disposición de $L\cup\{n\}$ con exactamente dos parejas, las dos dentro de $L$. $E$ es una disposición de $L\cup\{n,n'\}$ con exactamente dos parejas, las dos dentro de $L$. Ninguna pareja de $B$ es pareja de $C$, y ninguna pareja de $E$ es pareja de $B$. Los pesos cumplen $z<n<n'$ para toda $z$ de $L$. $C$ *tiene cadena* si hay $B$ y $E$ con $C\to B\to E$. La letra nueva del primer paso es $n$. La del segundo es $n'$.

*Letras especiales y clases finas.* Las letras *especiales* son las de las parejas de $B$ y de $E$. Una letra *genérica* es una letra de $L$ no especial. En esta sección una genérica puede estar en una pareja de $C$: es más amplio que «genérica» en la nota del esqueleto. La *clase fina* de una genérica es la cantidad de especiales más livianas que ella. La *palabra de clases finas* de $C$ cambia cada genérica por su clase fina. Conserva los bloques y los lugares de las especiales.

**Corolario 2 (dos pasos).** Sean $C$ y $C^\circ$ con la misma palabra de clases finas, en la misma ventana abstracta. $C$ tiene cadena si y solo si $C^\circ$ la tiene.

*Prueba.* Sea $C\to B\to E$. Cada clase fina $K$ es un intervalo de letras de $L$. Sus letras son sueltas en $B$ y en $E$.

*Paso 1: ordenar $B$.* Aplicamos el Lema de clases al paso $C\to B$, clase por clase. Sale $B_1$ con $C\to B_1$ y con cada clase fina en el orden de $C$. $B$ y $B_1$ tienen los mismos bloques. En cada lugar tienen letras de la misma clase fina. Una clase fina no contiene letras de las parejas de $E$. Entonces queda dentro de una clase del paso $B\to E$: $B$ y $B_1$ tienen la misma palabra de clases para ese paso. Por el Corolario 1, $B_1$ tiene una continuación $E_1$. En el paso $B\to E$ la letra $n$ es una letra de más del origen.

*Paso 2: ordenar $E$.* Aplicamos el Lema de clases al paso $B_1\to E_1$, clase fina por clase fina. Sale $E_2$ con $B_1\to E_2$ y con cada clase fina en el orden de $B_1$, que es el de $C$.

*Paso 3: cambiar las letras.* Sean $B^\circ$ y $E^\circ$ con los bloques de $B_1$ y de $E_2$: en cada lugar de una genérica de clase fina $j$ va una genérica de clase fina $j$ de $C^\circ$, en el orden de $C^\circ$. Las letras especiales, $n$ y $n'$ no se mueven. La cuenta del Corolario 1 vale con clases finas en lugar de clases: un umbral de borde cuenta clases finas enteras y letras fijas; un umbral de adentro queda entre dos bordes. Entonces $C^\circ\to B^\circ$ y $B^\circ\to E^\circ$. $\blacksquare$

*Lectura.* En una ventana de tipo L, las especiales son $u,v,x,y,p,h,r,r'$. «$C$ es cerrada» y «$C$ tiene continuación» dependen solo de la palabra de clases finas de $C$. El corolario no acota la cantidad de genéricas.

## 4. Lema de borrado

**Lema de borrado.** Sea $S\to Y$. Sea $z\ne g$ una letra suelta en $S$ y en $Y$. Sea $m$ su lugar en $S$. Supongamos que su lugar en $Y$ es $m$ o $m+1$. Sean $S-z$ e $Y-z$ las disposiciones sin el bloque $z$. Entonces $S-z\to Y-z$, con la misma letra nueva.

*Prueba.* Sea $\eta$ el lugar de $z$ en $Y$. Sea $P_j$ el conjunto de las primeras $j$ letras de $S$. $P_{m-1}$ y $P_m$ son prefijos, porque $z$ es un bloque de $S$.

*Los prefijos de $S-z$.* Un prefijo propio de $S-z$ es de una de dos formas.

- (A) Un prefijo propio $P$ de $S$ sin $z$. Entonces $|P|\le m-1$.
- (B) $P-z$, con $P$ un prefijo propio de $S$ que contiene a $z$. Entonces $|P|\ge m$.

$P_{m-1}$ es de la forma (A). Si $P_m$ es propio, $P_{m-1}=P_m-z$ es también de la forma (B).

*Dos hechos.* Sea $P$ un prefijo propio de $S$ y sea $V$ un prefijo propio de $Y$ que lo sirve.

- *Hecho 1.* Si $z\notin P$ y $z\notin V$, entonces $V$ es un prefijo de $Y-z$ y sirve a $P$. No cambió nada.
- *Hecho 2.* Si $z\in P$ y $z\in V$, entonces $V-z$ es un prefijo de $Y-z$ y sirve a $P-z$ por la misma regla. Quitar una letra común resta lo mismo a $L_t(V)$ y a $L_t(P)$.

*Forma (A), con $|P|\le m-2$.* $|V|\le |P|+1\le m-1<\eta$. Entonces $z\notin V$. Vale el Hecho 1.

*Forma (B), con $|P|\ge m+1$.* $|V|\ge |P|\ge m+1\ge\eta$. Entonces $z\in V$. Vale el Hecho 2.

*El prefijo $P_{m-1}$.* Si $m=1$ es vacío y no pide nada. Si $P_{m-1}$ es todo $S-z$ tampoco pide nada. Si no, hay dos casos.

- $\eta=m+1$. Sea $V$ el prefijo que sirve a $P_{m-1}$. $|V|\le m<\eta$. Entonces $z\notin V$. Vale el Hecho 1.
- $\eta=m$. $P_m$ es un prefijo propio de $S$: si no, $P_{m-1}$ sería todo $S-z$. Sea $V$ el prefijo que sirve a $P_m$. $|V|\ge m=\eta$. Entonces $z\in V$. Por el Hecho 2, $V-z$ sirve a $P_m-z=P_{m-1}$.

*Los prefijos son propios.* En el Hecho 1, $V$ es todo $Y-z$ solo si $|V|=|L|$. Entonces $|P|\ge |L|-1$, y $P$ es todo $S-z$: no es un prefijo propio de $S-z$. En el Hecho 2, $V\ne Y$ da $V-z\ne Y-z$. Un prefijo $V-z$ vacío pide $V=\{z\}$ y $|P|\le 1$: entonces $P-z$ es vacío y no pide nada. $\blacksquare$

*Sobre las hipótesis.* La prueba no usa las parejas de $Y$ ni las de $S$. Usa que $z$ es un bloque de una letra en las dos disposiciones.

*Relación con el Lema H.* El Lema H inserta una letra. El Lema de borrado la quita, con una condición sobre los lugares. Sin esa condición es falso: los casos mínimos de §5 tienen letras que no se pueden quitar.

**Corolario 3.** Sea $S$ un caso mínimo y sea $S\to Y$. Sea $z$ una letra suelta de más de $S$, con lugar $m$. El lugar de $z$ en $Y$ es menor que $m$, o es al menos $m+2$.

*Prueba.* Si no, $S-z$ tiene continuación por el Lema de borrado. $S-z$ es una reducción de $S$. $\blacksquare$

*Lectura.* En un caso mínimo, toda continuación adelanta cada letra suelta de más, o la atrasa dos lugares o más. Ninguna queda en su lugar.

## 5. Datos: casos mínimos por palabras de clases

*Asistido por cómputo.* Programa: [paso_por_clases.cpp](paso_por_clases.cpp). Registro: [paso_por_clases.log](paso_por_clases.log).

*Qué recorre.* Toda palabra de clases del régimen con $a$ anterior a $b$, con $k$ letras de más y con cero a tres parejas en $S$. Una pareja de $S$ tiene a lo sumo una letra de $a,b,e,f$. El caso con $b$ anterior a $a$ sale por la inversión ([El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1): no lo recorrimos.

*Cómo decide.* Busca los bloques de $Y$ por clases, con memoria. Comprueba (i) y (ii) en los nueve umbrales de borde. Es exacto por el Corolario 1.

*Resultado.*

| $k$ | Palabras | Con continuación | Mínimas sin parejas | Mínimas con una pareja | Mínimas con dos o tres | Mínimas contadas con pesos |
|---|---|---|---|---|---|---|
| 1 | 90 | 40 | 4 | 32 | 0 | 36 |
| 2 | 2 200 | 1 496 | 14 | 128 | 0 | 146 |
| 3 | 39 750 | 32 346 | 8 | 104 | 0 | 156 |
| 4 | 598 000 | 532 482 | 0 | 8 | 0 | 32 |
| 5 | 7 896 250 | 7 380 350 | 0 | 0 | 0 | 0 |
| 6 | 94 123 750 | 90 384 894 | 0 | 0 | 0 | 0 |
| 7 | 1 031 387 500 | 1 005 894 780 | 0 | 0 | 0 | 0 |

*Contadas con pesos.* Una palabra de clases con dos letras de la misma clase vale por varias disposiciones con pesos. La última columna cuenta esas disposiciones. Coincide con el dato del relevo: 36, 146, 156 y 32 con $k=1$ a 4, y ninguno con $k=5$. Aquel dato salió de otro programa, que recorre disposiciones con pesos.

*Lo nuevo.* Las filas de $k=6$ y $k=7$. La separación por parejas: en el recorrido, ningún caso mínimo tiene dos parejas ni tres. La lista por clases: el registro tiene las 298 palabras mínimas.

*Costo.* La fila de $k=7$ corrió en cinco procesos: unos 35 minutos de procesador en total. Las demás filas suman menos de cinco minutos.

*Los casos mínimos sin parejas.* Son 26. Cuatro tienen $k=1$: una letra de clase 3 fuera del tramo entre $a$ y $b$, con $e$ y $f$ en cualquier orden. Ahí $S$ sale de la excepción del Lema P. Los otros 22 están en la excepción. Escribimos $d$ por una letra de clase 4, y $(e\,f)$ por $e$ y $f$ en cualquiera de los dos órdenes.

| Familia | Forma de $S$ | Clases | Cantidad | Una continuación |
|---|---|---|---|---|
| α1 | $d$ después de $b$; $x$ antes de la última de $e,f$ | $x$ de clase 0 o 1; si $x$ va antes que $a$, de clase 1 | 10 | $[a\,b]\ d\ g\ x\ [e\,f]$ |
| β1 | $d$ antes que $a$; $x$ entre la primera de $e,f$ y $b$ | $x$ de clase 0 | 4 | $[e\,f]\ x\ d\ g\ [a\,b]$ |
| α2 | $a\ (e\,f)\ x\ z\ b\ d$ | $x$ de clase 0 o 1; $z$ de clase 3 | 4 | $[a\,b]\ z\ d\ g\ x\ [e\,f]$ |
| β2 | $d\ a\ z\ x\ (e\,f)\ b$ | $z$ de clase 3; $x$ de clase 0 | 2 | $[e\,f]\ x\ d\ [a\,b]\ z\ g$ |
| β3 | $d\ a\ (e\,f)\ b\ x\ w$ | $x$ de clase 0; $w$ de clase 1 | 2 | $[e\,f]\ x\ w\ d\ g\ [a\,b]$ |

Las continuaciones de la tabla son ejemplos, leídos de un recorrido literal con 6 y 7 letras: [explora_paso_sin_parejas.py](explora_paso_sin_parejas.py). Ese programa recorre toda $S$ sin parejas de la excepción con pesos, de 5 a 8 letras. Da 0, 14, 8 y 0 mínimas. Coincide con la tabla.

*Los ocho casos mínimos con $k=4$.* Tienen una pareja y las cuatro letras de más fuera del tramo entre $a$ y $b$:

- $0\ 0\ [4\,4]\ a\ (e\,f)\ b$ y $4\ 4\ [0\,4]\ a\ (e\,f)\ b$;
- $a\ (e\,f)\ b\ [0\,4]\ 4\ 4$ y $a\ (e\,f)\ b\ [4\,4]\ 0\ 0$.

*Hipótesis U.* Es la del relevo: todo caso mínimo tiene $k\le 4$. La tabla la comprueba con $k=5$, 6 y 7, en el régimen y con hasta tres parejas en $S$. No la prueba: un caso mínimo con $k=8$ no pasa por uno con $k=7$.

*Corolario 3 en los ejemplos.* En α1, la continuación de la tabla atrasa a $x$ dos lugares o más y adelanta a $d$. Ninguna letra de más conserva su lugar.

## 6. Qué no dice

- No prueba la Hipótesis U. Los datos llegan a $k=7$.
- No responde la Pregunta W. No descarta el cuadro.
- El Corolario 2 dice de qué depende «tiene cadena». No acota la cantidad de letras genéricas.
- El recorrido toma el régimen con $a$ anterior a $b$. Fuera del régimen no contamos casos mínimos.
- El Lema de clases pide letras sueltas en el destino. No reordena letras de las parejas del destino.
- El Lema de borrado no dice nada de una letra que la continuación mueve más.
- Los datos son del modelo de un lado, con peso puro.

## 7. Lo que queda

*Para qué sirve U.* Sea $C$ una falla de dos pasos de tipo L con dos parejas en $W_{c-2}$. $C$ tiene continuación: contiene un caso mínimo $C_0$. Sea $C'$ la disposición que deja estas letras de $C$: las especiales, las de sus dos parejas y las de $C_0$. $C'$ sale de $C$ quitando letras genéricas, en el sentido de la nota del esqueleto: sueltas en las tres palabras. Es cerrada por el Lema D ([El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1). Tiene continuación porque sale de $C_0$ insertando letras y uniendo parejas. Con U, $C_0$ tiene a lo sumo cuatro letras de más. Entonces $C'$ es una falla con dos parejas, con a lo sumo cuatro genéricas sueltas y con $c\le 18$: ocho especiales, cuatro letras de parejas, cuatro de más y dos nuevas.

*El cómputo que quedaría.* Las fallas con dos parejas y a lo sumo cuatro genéricas sueltas. Por el Corolario 2 alcanza con recorrer palabras de clases finas. Hecho hasta ahora: sin genéricas, todo; con una o dos, hasta $c=13$ ([Las parejas del tipo L](PAREJAS_TIPO_L.md)). Falta: una genérica con $c=14$ y 15; dos con $c=14$ a 16; tres hasta $c=17$; cuatro hasta $c=18$. No está hecho. No sabemos cuánto procesador pide.

*Lo que falta para U.* Una prueba para toda $k$. Un camino, sin hacer:

1. *Ancho acotado.* Probar que un origen con continuación tiene una continuación con diferencias acotadas: en cada prefijo, la cantidad de letras de cada clase de $Y$ difiere poco de la de $S$.
2. *Autómata.* Con el ancho acotado y el Corolario 1, «tiene continuación» sería un lenguaje regular de palabras de clases. No está probado. Es cerrado hacia arriba por el Lema H.
3. *Mínimos.* Calcular los mínimos de ese lenguaje con el autómata. Si todos tienen $k\le 4$, vale U.

El Corolario 3 da otra pista: en un caso mínimo ninguna letra suelta de más queda en su lugar. Una cota para las letras movidas acotaría las letras sueltas de más de un caso mínimo. Las letras de más en parejas de $S$ piden otro argumento.

## 8. Programas y controles

| Programa | Qué hace |
|---|---|
| [paso_por_clases.cpp](paso_por_clases.cpp) | Decide «tiene continuación» por clases. Recorre las palabras del régimen y cuenta las mínimas. |
| [control_paso_por_clases.py](control_paso_por_clases.py) | Comprueba los dos lemas y el Corolario 2 contra la definición literal, con pesos. |
| [explora_paso_sin_parejas.py](explora_paso_sin_parejas.py) | Recorre toda $S$ sin parejas de la excepción, con pesos, de 5 a 8 letras. |

*Autoprueba de la decisión por clases.* `paso_por_clases prueba` sortea orígenes con pesos, de 5 a 8 letras y con cero a dos parejas. Compara con la definición literal, que recorre toda $Y$. El registro tiene 64 000 casos sin diferencias.

*Control de los lemas.* `control_paso_por_clases.py` recorre toda continuación de orígenes al azar, de 5 a 7 letras. Reordena cada clase y comprueba la transición. Quita cada letra suelta que conserva su lugar o lo atrasa en uno, y comprueba la transición. Para el Corolario 2 sortea ventanas abstractas con 7 letras, cambia las genéricas dentro de cada clase fina y compara «tiene cadena» por fuerza bruta. El registro tiene las cifras.

*Qué no cubre el control.* El Corolario 2 se comprueba solo con 7 letras, y pocos casos no tienen cadena: 164 de 12 000 en el registro. Ningún caso sin cadena del control tiene continuación. El control no incluye fallas de dos pasos. Los lemas se comprueban hasta 7 letras. Las pruebas de §2, §3 y §4 son a mano.

## 9. Revisión

Otra instancia de Claude Fable 5.2 revisó la nota el 22 de diciembre de 2026. El informe es [REVISION_PASO_POR_CLASES.md](REVISION_PASO_POR_CLASES.md). Sus programas y registros están en [revision_paso_por_clases](revision_paso_por_clases/). Ningún humano revisó la nota ni el informe.

*Independencia.* El revisor no leyó los programas ni los registros del autor. Rehízo la definición literal, la decisión por clases y los recorridos desde el texto, en dos lenguajes.

*Veredicto.* Los dos lemas y los tres corolarios son correctos. Las pruebas cierran. El cómputo del revisor no dio ninguna falla.

*Qué corrió.*

- Los dos lemas con toda $S$ de hasta 6 letras, y muestras con 7 y 8.
- El Corolario 1 con todo origen de hasta 8 letras, y en el régimen con $k=5$.
- El Corolario 2 en toda ventana abstracta de 6 y 7 letras, con toda $C$. Además, muestras con 8 letras, y de tipo L con 10 y 11.
- La tabla del §5 con $k\le 6$. Con $k\le 5$ decidió todo reparto de pesos, sin usar el Corolario 1. Todas las cifras coinciden. De la fila de $k=7$ contó solo las palabras.
- Las 26 mínimas sin parejas y las ocho de $k=4$, palabra por palabra.
- Controles negativos. El Lema de clases falla si $K$ no es un intervalo. El Lema de borrado falla con todo corrimiento distinto de 0 y 1.

*Hallazgos.* Dos medios y seis menores. Todos están corregidos en este texto.

1. La continuación de la fila β1 no servía a dos de sus cuatro miembros. La corregimos y comprobamos las cinco filas con la definición literal: 22 de 22.
2. Tres frases callaban el tope de tres parejas del recorrido. Lo dicen ahora.
3. El Corolario 2 citaba el Corolario 1 fuera de su marco. Agregamos la nota sobre sus hipótesis.
4. «Lo corre en uno» era ambiguo. Dice ahora «lo atrasa en uno». Con el lugar $m-1$ el lema es falso: $S=0\ 2\ 1\ 4\ 3$, $Y=[0\,1]\ 4\ [2\,3]\ g$ y $z=4$.
5. Dos citas apuntaban a la sección equivocada.
6. La última frase del §7 decía de más.
7. El paso del autómata afirmaba sin prueba.
8. El control del Corolario 2 no toca fallas de dos pasos. Lo dice ahora el §8. El programa cuenta esos casos.

*Datos del revisor.* Son de sus programas. Nadie los revisó.

- Sin tope de parejas en $S$, con $k\le 5$, tampoco hay casos mínimos con dos parejas o más.
- Con las parejas de $Y$ cruzadas o anidadas, todo origen de hasta siete letras tiene continuación.
- En sus ventanas, los 614 926 casos sin cadena no tienen continuación. No halló ninguna falla de dos pasos.

*Qué no revisó.* La fila de $k=7$, salvo la cantidad de palabras. La fila de $k=6$ con todo reparto de pesos. El Corolario 2 en una falla de dos pasos. Los resultados citados: Lema H, Lema D, Lema P y Hecho 3. Que una ventana de tipo L cumpla el marco del §3. El «hecho hasta ahora» del §7.
