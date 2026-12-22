# El tipo T no tiene fallas de dos pasos. El tipo F, solo sin parejas abajo

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md) y a [La ventana apretada](VENTANA_APRETADA.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

*Alcance del título.* El tipo T: con (K1), con (K2) y con $r$ suelta en $W_{c-2}$. El tipo F: en un sistema de ternas. Con palabras abstractas, el tipo F tiene fallas con la pareja $\{u,v\}$ abajo: ver el §6.

## Resumen

- **Rasgos (§1).** Son los cinco rasgos de la ventana apretada, con $r$ en lugar de $m$. Agregan una idea: la *pareja apta*. Una pareja posterior a $r$ es apta si tiene, o tiene detrás, una letra más pesada que $r$.
- **Teorema de los rasgos del tipo T (§2; a mano más cómputo).** En una ventana de tipo T, una $C$ con un rasgo tiene cadena.
- **Lema de cuentas (§3; a mano).** Es la prueba del Lema de los rasgos de la ventana apretada, dicha con cuentas. Usa solo umbrales bajos.
- **Rigidez y Lema de los rasgos del tipo T (§4; a mano).** En el régimen, el bloque $[r\,n]$ de una continuación cae sobre una pareja de $C$. Una $C$ con continuación tiene un rasgo.
- **Teorema del tipo T (§5).** En una ventana de tipo T con (K1) y (K2), con $r$ suelta en $W_{c-2}$: $C$ tiene continuación si y solo si tiene cadena. La ventana no tiene fallas de dos pasos.
- **Consecuencia 19 (§5).** En un sistema de ternas, sea $C$ una falla de dos pasos con exactamente dos parejas en $W_c$. Entonces la ventana es de tipo L o de tipo F.
- **Proposición FP (§6; a mano más cómputo).** En una ventana de tipo F, si $W_{c-2}$ tiene una pareja distinta de $\{u,v\}$, toda disposición tiene cadena.
- **Consecuencia 20 (§6).** En un sistema de ternas, una falla de dos pasos de tipo F tiene $W_{c-2}$ sin parejas. La Pregunta W queda reducida al tipo L.
- **Qué no prueba.** No responde la Pregunta W en el tipo L. El §7 da datos de ese tipo.

## 1. Marco

Las definiciones son las de [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1 y §2. Repetimos las que más se usan.

- *Ventana de tipo T.* Cumple (K1) y (K2). $W_c$ tiene las parejas $\{u,v\}$ y $\{x,y\}$. $W_{c-1}$ tiene las parejas $\{p,h\}$ y $\{r,n\}$, con $p<h$ y $n=c-2$. La letra $r$ pesa más que $u$, $v$, $x$, $y$, $p$ y $h$. Vale $y<h<r\le c-3$.
- *Letra pesada.* Es una letra de $W_{c-2}$ más pesada que $r$. Es suelta en $W_{c-1}$ y en $W_c$. Con $r=c-3$ no hay ninguna: la ventana es apretada.
- *Hipótesis fija.* $r$ es suelta en $W_{c-2}$. En un sistema de ternas vale sola: dos ternas comparten a lo sumo un punto.
- *Régimen.* $C$ está en el régimen si $r$ y toda letra pesada están entre $p$ y $h$. «Entre» es estricto y compara bloques.
- *$e'$ y $e$.* En el régimen, $e'$ es la letra de $\{p,h\}$ anterior a $r$. La otra es $e$.
- *Lugares.* Contamos las letras de una lista de bloques desde 1. Una pareja ocupa dos lugares seguidos.
- *Prefijos.* $C_s$ es el conjunto de las $s$ primeras letras de $C$, si $s$ es tamaño de prefijo. Lo mismo con $B_s$.
- *Umbrales.* $N_t(S)$ es la cantidad de letras de $S$ mayores o iguales que $t$. Para conjuntos de igual tamaño, $X\preceq Y$ equivale a $N_t(X)\le N_t(Y)$ para todo $t$.
- *Servir.* Sea $C\to B$ y sea $C_s$ un prefijo propio y no vacío. Su servidor es $B_s$ con $C_s\preceq B_s$: caso (i). O es $B_{s+1}$ con $B_{s+1}\preceq C_s\cup\{n\}$: caso (ii).
- *Anterior, posterior.* Comparan bloques. Una letra es anterior a una pareja si su bloque es anterior.

Citamos cuatro resultados de [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md).

- *Método* (§2). Sea una familia de pares (ventana, disposición) cerrada por partir parejas no marcadas y por quitar letras genéricas no marcadas. Si todo miembro sin operación posible tiene cadena, todo miembro tiene cadena. Las operaciones conservan (K1), (K2) y el tipo.
- *Teorema del esqueleto, parte (T)* (§3). En una ventana de tipo T, una $C$ cerrada tiene a $r$ entre $p$ y $h$.
- *Proposición T⁺* (§4). En una ventana de tipo T, una $C$ cerrada tiene toda letra pesada entre $p$ y $h$.
- *Inversión.* Invertir las dos disposiciones de una transición da una transición. Conserva «tiene cadena».

*Fuera del régimen.* Por (T) y T⁺, una $C$ fuera del régimen no es cerrada: tiene cadena.

**Pareja apta, lado α.** Sea $C$ en el régimen. Una pareja $Q$ de $C$ es *apta* en dos casos.

- *Normal.* $Q$ es anterior a $r$.
- *Con salto.* $Q$ es posterior a $r$, y $C$ tiene una letra pesada en $Q$ o posterior a $Q$.

**Rasgos del lado α.** Sea $C$ en el régimen.

- **F1.** $C$ tiene una pareja anterior a $r$ cuyo bloque es el de $e'$ o es anterior al de $e'$.
- **F2.** $C$ tiene una pareja apta $Q$, posterior a $e'$. Además tiene una letra $\omega$, en $Q$ o posterior a $Q$, con $\omega>e'$, $\omega\ne r$ y $\omega\ne e$. Si $Q$ es apta con salto, pedimos dos letras así.
- **F3.** $C$ tiene una pareja apta $Q$, y una letra $z$ posterior a $e'$ y anterior a $Q$, con $z<e$.
- **F4.** Vale $e'<e$. $C$ tiene una pareja apta, y una letra $z$ anterior a $e'$, con $e'<z<e$.
- **F5.** Vale $e<e'$. $C$ tiene una pareja apta, y dos letras $w$ y $z$ anteriores a $e'$. La letra $w$ es anterior a $z$. Vale $e<w<e'$ y $z<e$.

*Marcas de un rasgo.* Son la pareja y las letras que el rasgo nombra. Si la pareja es apta con salto, agregamos una letra pesada $z_1$, en la pareja o posterior. En F2 con salto, $z_1$ es una de las dos letras: una letra pesada cumple las tres condiciones de $\omega$.

**Rasgos del lado β.** $C$ tiene el rasgo F$i$ del lado β si la disposición invertida tiene el rasgo F$i$ del lado α.

*Con $r=c-3$.* No hay letras pesadas. Toda pareja apta es anterior a $r$. Los rasgos son los de [La ventana apretada](VENTANA_APRETADA.md), §1.

## 2. El Teorema de los rasgos del tipo T

**Teorema de los rasgos del tipo T (a mano más cómputo).** Sea una ventana de tipo T con (K1) y (K2), con $r$ suelta en $W_{c-2}$. Sea $C$ en el régimen. Si $C$ tiene un rasgo, de un lado o del otro, $C$ tiene cadena.

*Prueba.* Por la inversión alcanza el lado α. Usamos el Método. Elegimos un rasgo de $C$ y sus marcas. Partimos toda pareja no marcada, en cualquier orden. Quitamos toda letra genérica no marcada.

*Las operaciones conservan la familia.* No mueven los bloques que quedan. No cambian el orden de peso. Nunca quitan $e'$, $e$, $r$ ni una marca. Una letra marcada de una pareja partida queda en el lugar de su pareja. La ventana sigue de tipo T, con la misma letra $r$, suelta en $W_{c-2}$. El régimen se conserva: las letras que quedan guardan su orden. Una pareja apta sigue apta: guarda su orden con $r$ y con $z_1$.

*Casos finales.* $W_{c-2}$ tiene la sola pareja $Q$. Toda letra de 0 a $c-3$ es especial, es de $Q$ o es una marca. Sea $k$ la cantidad de letras que no son especiales ni de $Q$: las *letras extra*. Toda letra extra es una marca. Un rasgo tiene a lo sumo tres marcas fuera de $Q$: entonces $k\le 3$. Hay seis o siete letras especiales. Entonces $8+k\le c\le 11+k$.

*Cómputo.* El control en C++ recorre todo caso final. En cada uno recorre cada rasgo del lado α y cada elección de marcas que cubre las letras extra. Evalúa toda disposición del régimen con ese rasgo y esas marcas. Todas tienen cadena. $\square$

**Las cifras.** Cada fila suma las ventanas apretadas y las no apretadas.

| $k$ | $c$ | ventanas | disposiciones evaluadas |
|---|---|---|---|
| 0 | 8 | 36 | 654 |
| 0 | 9 | 210 | 21 418 |
| 0 | 10 | 352 | 250 880 |
| 0 | 11 | 180 | 1 054 332 |
| 1 | 9 | 252 | 3764 |
| 1 | 10 | 1680 | 252 166 |
| 1 | 11 | 3168 | 5 136 656 |
| 1 | 12 | 1800 | 33 134 526 |
| 2 | 10 | 1008 | 7160 |
| 2 | 11 | 7560 | 544 560 |
| 2 | 12 | 15 840 | 12 607 560 |
| 2 | 13 | 9900 | 92 043 960 |
| 3 | 11 | 3024 | 480 |
| 3 | 12 | 25 200 | 58 320 |
| 3 | 13 | 58 080 | 1 900 800 |
| 3 | 14 | 39 600 | 18 295 200 |

- *Qué ventanas cuenta.* Toda ventana de tipo T con (K1) y (K2), con una sola pareja $Q$ en $W_{c-2}$, con $r$ suelta y con $Q\ne\{p,h\}$. Con $Q=\{p,h\}$ ninguna disposición está en el régimen. La cuenta incluye otras ventanas con el régimen vacío. Dato del revisor: son 8 de las 210 con $k=0$ y $c=9$.
- Una disposición con dos rasgos, o con dos elecciones de marcas, se evalúa una vez.
- Todas tienen cadena.

**La recíproca en los casos finales.** Con la letra `t`, el control evalúa toda disposición del régimen. Lo hace con $k\le 1$, y con $k=2$ hasta $c=11$.

| $k$ | $c$ | ventanas | disposiciones | con rasgo | sin rasgo |
|---|---|---|---|---|---|
| 0 | 8 | 36 | 1440 | 1308 | 132 |
| 0 | 9 | 210 | 47 040 | 41 940 | 5100 |
| 0 | 10 | 352 | 534 240 | 471 600 | 62 640 |
| 0 | 11 | 180 | 2 150 400 | 1 890 336 | 260 064 |
| 1 | 9 | 252 | 56 160 | 52 430 | 3730 |
| 1 | 10 | 1680 | 2 466 576 | 2 264 844 | 201 732 |
| 1 | 11 | 3168 | 36 220 800 | 32 914 632 | 3 306 168 |
| 1 | 12 | 1800 | 183 012 480 | 165 345 456 | 17 667 024 |
| 2 | 10 | 1008 | 1 469 664 | 1 396 772 | 72 892 |
| 2 | 11 | 7560 | 83 575 296 | 78 286 920 | 5 288 376 |

- Toda disposición con un rasgo, de un lado o del otro, tiene cadena.
- Toda disposición sin rasgo carece de continuación.
- Ninguna es una falla de dos pasos.

## 3. El Lema de cuentas

Esta sección no usa ventanas. Habla de dos listas de bloques.

**Datos.**

- $C$ y $B$ son listas de bloques. Un bloque es una letra o una pareja. Las letras de cada lista son distintas.
- $C$ tiene una pareja $Q$ en los lugares $j$ y $j+1$, con $j\ge 2$.
- $B$ tiene un prefijo $Y$ de $j-1$ letras. $B$ no tiene prefijo de $j$ letras.
- $\{e',e\}$ es un bloque pareja de $B$. Todo otro bloque de $B$ dentro de $Y$ es una letra suelta.
- $e'$ es una letra suelta de $C$, anterior a $Q$. Todo bloque de $C$ anterior a $e'$ es suelto. La letra $e$ no está en $C_{j-1}$.
- $T$ es un umbral mayor que $e$ y que $e'$.
- *Servir hasta $T$.* Para cada tamaño de prefijo $s$ de $C$, con $1\le s\le j-1$, vale (i) o (ii).
  - (i) $B$ tiene un prefijo $B_s$, y $N_t(C_s)\le N_t(B_s)$ para todo $t\le T$.
  - (ii) $s\le j-2$, $B$ tiene un prefijo $B_{s+1}$, y $N_t(B_{s+1})\le N_t(C_s)+1$ para todo $t\le T$.

*Dos datos sobran.* «$j\ge 2$» sale de «$e'$ es anterior a $Q$». «$B$ no tiene prefijo de $j$ letras» entra en la prueba solo por la condición $s\le j-2$ de (ii). Los dejamos: describen el uso del §4.

**Lema de cuentas (a mano).** Con esos datos vale una de cinco cosas.

- **(A)** $Y$ tiene una letra $\omega$ fuera de $C_{j-1}$, con $\omega\ne e$ y $\omega>e'$.
- **(B)** $C$ tiene una letra $z$ entre $e'$ y $Q$, con $z<e$.
- **(C)** Vale $e'<e$, y $C$ tiene una letra $z$ anterior a $e'$, con $e'<z<e$.
- **(D)** Vale $e<e'$, y $C$ tiene dos letras $w$ y $z$ anteriores a $e'$, con $w$ anterior a $z$, $e<w<e'$ y $z<e$.
- **(E)** $C$ tiene una pareja $Q'$ entre $e'$ y $Q$, y una letra $\omega'$ de $C_{j-1}$, en $Q'$ o posterior a $Q'$, con $\omega'>e'$ y $\omega'\ne e$.

*Prueba.* Sea $I$ el lugar de $e'$ en $C$. Vale $I\le j-1$. Todo $s\le I$ es tamaño de prefijo de $C$. Todo umbral que usamos es $e$, $e+1$, $e'$ o $e'+1$: es a lo sumo $T$.

*Con $s=j-1$ vale (i).* El caso (ii) pide $s\le j-2$. Entonces $N_t(C_{j-1})\le N_t(Y)$ para todo $t\le T$.

**Paso 1: el bloque $\{e',e\}$ no está dentro de $Y$.** Entonces $e'\notin Y$ y $e\notin Y$. Contamos con el umbral $e'$: $N_{e'}(C_{j-1})\le N_{e'}(Y)$. El lado izquierdo cuenta a $e'$. El derecho no. Entonces $Y$ tiene una letra $\omega>e'$ fuera de $C_{j-1}$. Vale $\omega\ne e$. Vale (A).

**Paso 2: el bloque $\{e',e\}$ está dentro de $Y$.** Ocupa los lugares $\kappa$ y $\kappa+1$, con $\kappa+1\le j-1$. $B$ no tiene prefijo de $\kappa$ letras. Tiene un prefijo de cada otro tamaño hasta $j-1$.

Sea $\Delta=Y\setminus C_{j-1}$. Vale $e\in\Delta$. Si $\Delta$ tiene otra letra mayor que $e'$, vale (A). Si una letra $z$ entre $e'$ y $Q$ cumple $z<e$, vale (B). Suponemos desde ahora:

- **(a)** toda letra de $\Delta$ distinta de $e$ es menor que $e'$;
- **(b)** toda letra de $C$ entre $e'$ y $Q$ es mayor que $e$.

Separamos dos casos por el orden de $e'$ y $e$.

### Caso I: $e'<e$

Si una letra $z$ anterior a $e'$ cumple $e'<z<e$, vale (C). Suponemos:

- **(c)** toda letra anterior a $e'$ es menor que $e'$ o mayor que $e$.

Llamamos *alta* a una letra mayor que $e$. Por (b) y (c), toda letra de $C_{j-1}$ distinta de $e'$ es alta o es menor que $e'$. Sea $A$ el conjunto de las altas de $C_{j-1}$.

*Las altas de $Y$.* Una letra de $Y$ está en $C_{j-1}$ o en $\Delta$. Por (a), las altas de $Y$ están en $A$. El umbral $e+1$ da $|A|\le|A\cap Y|$. Entonces las altas de $Y$ son las de $A$.

Para $s\le j-1$, sea $a_s$ la cantidad de altas entre las $s$ primeras letras de $C$. Sea $a'_s$ lo mismo con $B$. Las dos cuentas están bien definidas: una pareja de $C$ en esos lugares tiene sus dos letras altas, por (b), y el bloque $\{e',e\}$ no tiene altas. Vale $a_{j-1}=a'_{j-1}=|A|$.

- **(1)** Sea $I\le s\le j-1$. Los lugares $s+1$ a $j-1$ de $C$ tienen letras altas, por (b). Entonces $a_s=|A|-(j-1-s)$. Cada lugar tiene una letra: $a'_s\ge|A|-(j-1-s)$. Entonces $a'_s\ge a_s$.
- **(2)** *Umbral $e'$.* Las letras de $C_{j-1}$ mayores o iguales que $e'$ son las altas y $e'$. Las de $Y$ son las altas, $e'$ y $e$. Sea $C_s$ con (ii) y con $s+1\ge\kappa+1$. Vale $s\le j-2$: entonces $B_{s+1}\subseteq Y$. Queda $a'_{s+1}+2\le a_s+[s\ge I]+1$.
- **(3)** *Umbral $e+1$.* Si $C_s$ cumple (i), entonces $a_s\le a'_s$.

*Si $\kappa<I$.* El tamaño $\kappa$ es de prefijo de $C$. No cumple (i): $B$ no tiene prefijo de $\kappa$ letras. Cumple (ii). Por (2), $a'_{\kappa+1}\le a_\kappa-1$. Probamos por inducción: $a'_s\le a_{s-1}-1$ para $\kappa+1\le s\le I$. Sea $s<I$ con $a'_s\le a_{s-1}-1$. Entonces $a'_s<a_s$, y (3) niega (i). $C_s$ cumple (ii). Por (2), $a'_{s+1}\le a_s-1$. Con $s=I$ queda $a'_I\le a_{I-1}-1=a_I-1$: el lugar $I$ tiene a $e'$. Contradice (1).

*Si $\kappa\ge I$ y $\kappa$ es tamaño de prefijo de $C$.* Cumple (ii). Por (2), $a'_{\kappa+1}\le a_\kappa$. El lugar $\kappa+1$ de $C$ es posterior a $e'$ y anterior a $Q$: tiene una letra alta. Entonces $a_{\kappa+1}=a_\kappa+1>a'_{\kappa+1}$. Contradice (1) con $s=\kappa+1$.

*Si $\kappa$ no es tamaño de prefijo de $C$.* $C$ tiene una pareja $Q'$ en los lugares $\kappa$ y $\kappa+1$. Todo bloque hasta $e'$ es suelto: $Q'$ es posterior a $e'$. Vale $\kappa+1\le j-1$: $Q'$ es anterior a $Q$. Por (b), sus letras son mayores que $e$, y $e>e'$. Vale (E), con $\omega'$ una letra de $Q'$.

### Caso II: $e<e'$

Por (a), toda letra de $\Delta$ es menor que $e'$.

Si dos letras $w$ y $z$ anteriores a $e'$ cumplen: $w$ anterior a $z$, $e<w<e'$ y $z<e$, vale (D). Suponemos:

- **(d)** entre las letras anteriores a $e'$, ninguna de peso entre $e$ y $e'$ es anterior a una menor que $e$.

Llamamos *baja* a una letra menor que $e$, *media* a una de peso entre $e$ y $e'$, y *alta* a una mayor que $e'$. Por (b), las bajas de $C_{j-1}$ son anteriores a $e'$. Sea $\Lambda$ su cantidad. Sea $\lambda$ el lugar de la última, o $\lambda=0$ si no hay. Vale $\lambda\le I-1$. Por (d), los lugares 1 a $\lambda$ de $C$ tienen solo bajas y altas.

Sea $\ell_s$ la cantidad de bajas entre las $s$ primeras letras de $C$. Sea $\ell'_s$ lo mismo con $B$. Sean $a_s$ y $a'_s$ las cantidades de altas. Las cuentas de $B$ están bien definidas: el bloque $\{e',e\}$ no tiene bajas ni altas. La cuenta $\ell_s$ también: por (b), una pareja de $C$ entre $e'$ y $Q$ no tiene bajas. La cuenta $a_s$ se usa solo con $s\le\lambda$: ahí todo bloque de $C$ es suelto.

- **(4)** *$\ell'_{j-1}\le\Lambda-1$.* Es el umbral $e+1$ con $s=j-1$. $C_{j-1}$ tiene $j-1-\Lambda$ letras mayores que $e$. $Y$ tiene a $e$: tiene $j-2-\ell'_{j-1}$ letras mayores que $e$. En particular $\Lambda\ge 1$.
- **(5)** *Si $C_s$ cumple (ii), entonces $\ell'_{s+1}\ge\ell_s$.* Es el umbral $e$: $s+1-\ell'_{s+1}\le s-\ell_s+1$.
- **(6)** *Ningún $C_s$ con $\lambda\le s\le j-2$ cumple (ii).* Si no, por (5), $\ell'_{s+1}\ge\ell_s=\Lambda$. Pero $\ell'_{s+1}\le\ell'_{j-1}\le\Lambda-1$.

*Si $\kappa$ no es tamaño de prefijo de $C$.* $C$ tiene una pareja $Q'$ en los lugares $\kappa$ y $\kappa+1$, posterior a $e'$ y anterior a $Q$. El tamaño $\kappa-1$ es de prefijo de $C$, con $\kappa-1\ge I$. No cumple (ii): $B$ no tiene prefijo de $\kappa$ letras. Cumple (i). El umbral $e'$: $C_{\kappa-1}$ tiene a $e'$, y $B_{\kappa-1}$ no. Entonces $B_{\kappa-1}$ tiene una letra alta $\eta$ fuera de $C_{\kappa-1}$. Como $\eta\in Y$ y las letras de $\Delta$ son menores que $e'$, vale $\eta\in C_{j-1}$. Entonces $\eta$ está en $Q'$ o es posterior a $Q'$. Vale $\eta>e'$ y $\eta\ne e$. Vale (E), con $\omega'=\eta$.

*Si $\kappa$ es tamaño de prefijo de $C$.* No cumple (i). Cumple (ii). Por (6), $\kappa<\lambda$. Llegamos a una contradicción en tres pasos.

*Primero: el lugar $\kappa$.* Si $\kappa\ge 2$, $C_{\kappa-1}$ no cumple (ii): cumple (i). El umbral $e$ da $\ell'_{\kappa-1}\le\ell_{\kappa-1}$. Con $\kappa=1$ las dos cifras son 0. Las letras $e$ y $e'$ no son bajas: $\ell'_{\kappa+1}=\ell'_{\kappa-1}$. Por (5), $\ell_\kappa\le\ell'_{\kappa+1}$. Entonces $\ell_\kappa\le\ell'_{\kappa-1}\le\ell_{\kappa-1}\le\ell_\kappa$: son iguales. La letra del lugar $\kappa$ de $C$ no es baja. Como $\kappa<\lambda$, es alta.

$C_{\kappa-1}$ tiene solo bajas y altas: $a_{\kappa-1}=\kappa-1-\ell_{\kappa-1}$. $B_{\kappa-1}$ tiene $\kappa-1-\ell'_{\kappa-1}=a_{\kappa-1}$ letras no bajas. Entonces $a'_{\kappa-1}\le a_{\kappa-1}$. El umbral $e'+1$ en (i) da $a_{\kappa-1}\le a'_{\kappa-1}$. Entonces $a'_{\kappa+1}=a'_{\kappa-1}=a_{\kappa-1}=a_\kappa-1$.

*Segundo: una cuenta que no baja.* Para $\kappa+1\le s\le\lambda$ sean $d_s=a_s-a'_s$ y $q_s=\ell_s-\ell'_s$. Afirmamos: $d_s\ge 1$ y $d_s+q_s\ge 2$.

- *Base.* El lugar $\kappa+1$ de $C$ tiene una baja o una alta, porque $\kappa+1\le\lambda$. Si es alta, $d_{\kappa+1}=2$ y $q_{\kappa+1}=0$. Si es baja, $d_{\kappa+1}=1$ y $q_{\kappa+1}=1$.
- *Paso.* Sea $s<\lambda$ con la afirmación. Como $d_s\ge 1$, el umbral $e'+1$ niega (i). $C_s$ cumple (ii). Sea $\tau$ la letra del lugar $s+1$ de $B$, y $\sigma$ la de $C$. La letra $\sigma$ es baja o alta. Por (5), $q_s\le[\tau\text{ baja}]$. El umbral $e'$ da $a'_{s+1}+1\le a_s+1$: $B_{s+1}$ tiene a $e'$, y $C_s$ no. Entonces $d_s\ge[\tau\text{ alta}]$.
- La suma $d+q$ sube en 1 por $\sigma$. Baja en 1 si $\tau$ es baja o alta. Entonces $d_{s+1}+q_{s+1}\ge d_s+q_s\ge 2$.
- Si $\tau$ no es alta, $d_{s+1}\ge d_s\ge 1$. Si $\tau$ es alta, no es baja: $q_s\le 0$. Entonces $d_s\ge 2$ y $d_{s+1}\ge 1$.

*Tercero: el lugar $\lambda$.* Vale $d_\lambda\ge 1$. El umbral $e'+1$ niega (i) para $C_\lambda$. Entonces $C_\lambda$ cumple (ii). Vale $\lambda\le I-1\le j-2$. Contradice (6).

Los dos casos terminan en (A), (B), (C), (D), (E) o en una contradicción. $\square$

## 4. Rigidez y Lema de los rasgos del tipo T

En esta sección la ventana es de tipo T, con (K1) y (K2) y con $r$ suelta en $W_{c-2}$. $C$ está en el régimen. $B$ es una continuación de $C$. El bloque $[r\,n]$ ocupa los lugares $j$ y $j+1$ de $B$. La hipótesis «$r$ suelta» se usa solo en el Lema de los rasgos.

**Rigidez del tipo T (a mano).** $C$ tiene una pareja en los lugares $j$ y $j+1$, o en los lugares $j-1$ y $j$.

- *Caso (α).* La pareja ocupa los lugares $j$ y $j+1$.
- *Caso (β).* La pareja ocupa los lugares $j-1$ y $j$.

*Prueba.* Supongamos que no. Entonces el lugar $j$ de $C$ tiene una letra suelta $\zeta$. $B$ no tiene prefijo de $j$ letras. Probamos $\zeta\ge r$.

- *Si $j=1$.* El servidor de $C_1=\{\zeta\}$ es $B_2=\{r,n\}$, por (ii). Entonces $\{r,n\}\preceq\{\zeta,n\}$, y $\zeta\ge r$.
- *Si $j=c-2$.* $\zeta$ es la última letra de $C$. El servidor de $C_{j-1}$ es $B_{j-1}$, por (i). $B_{j-1}$ tiene las letras de $C$ salvo $r$. $C_{j-1}$ tiene las letras de $C$ salvo $\zeta$. El umbral $r$ da $\zeta\ge r$.
- *Si $2\le j\le c-3$.* El servidor de $C_{j-1}$ es $B_{j-1}$, por (i). El de $C_j$ es $B_{j+1}$, por (ii). Entonces $C_{j-1}\preceq B_{j-1}$, y $B_{j-1}\cup\{r\}\preceq C_{j-1}\cup\{\zeta\}$ por (O1). Para $t\le r$: $N_t(C_{j-1})+1\le N_t(B_{j-1})+1\le N_t(C_{j-1})+[\zeta\ge t]$. Entonces $\zeta\ge r$. Además $N_t(C_{j-1})=N_t(B_{j-1})$ para todo $t\le r$: los dos conjuntos tienen las mismas letras menores que $r$.

Por el régimen, $\zeta$ está entre $e'$ y $e$. Con $j=1$ es absurdo: nada precede a $\zeta$. Con $j=c-2$ es absurdo: nada la sigue. En el otro caso, $e'\in C_{j-1}$ y $e\notin C_{j-1}$. Las dos pesan menos que $r$. Entonces $e'\in B_{j-1}$ y $e\notin B_{j-1}$. Es absurdo: $e'$ y $e$ forman un bloque de $B$. $\square$

*Inversión.* Invertir $C$ y $B$ cambia el caso (α) por el (β). Conserva el régimen.

**Lema de los rasgos del tipo T (a mano).** Sea $B$ del caso (α). Entonces $C$ tiene un rasgo del lado α.

*Prueba.* Sea $Q$ la pareja de $C$ en los lugares $j$ y $j+1$. La letra $r$ es suelta: no está en $Q$. Suponemos que F1 falla. Entonces:

- $e'$ es suelta en $C$, y todo bloque anterior a $e'$ es suelto. Si no, ese bloque sería una pareja anterior a $r$.

Sea $Y=B_{j-1}$. Vale $r\notin Y$ y $n\notin Y$. Separamos dos casos.

**Caso normal: $Q$ es anterior a $r$.** Como F1 falla, $Q$ es posterior a $e'$. Entonces $j\ge 2$ y $e'\in C_{j-1}$. La letra $e$ es posterior a $r$: no está en $C_{j-1}$. $Q$ es apta.

*Los datos del Lema de cuentas.* Usamos $C$, $B$, $Q$, $Y$, $e'$, $e$ y $T=r$. Vale $r>h\ge e,e'$. Dentro de $Y$, todo bloque de $B$ es suelto salvo $[p\,h]$. Sea $s$ un tamaño de prefijo de $C$, con $1\le s\le j-1$. Su servidor es $B_s$ por (i), o es $B_{s+1}$ por (ii). En el segundo caso $s\le j-2$, porque $B$ no tiene prefijo de $j$ letras. La letra $n$ pesa más que todo umbral: $B_{s+1}\preceq C_s\cup\{n\}$ da $N_t(B_{s+1})\le N_t(C_s)+1$.

*Las cinco salidas.*

- (A) da una letra $\omega$ de $Y$ fuera de $C_{j-1}$. Está en $Q$ o es posterior a $Q$. Vale $\omega\ne r$, porque $r\notin Y$. Vale F2.
- (B) da F3. (C) da F4. (D) da F5. La pareja apta es $Q$.
- (E) da una pareja $Q'$ entre $e'$ y $Q$. Es anterior a $r$: es apta. La letra $\omega'$ está en $C_{j-1}$: no es $r$. Vale F2 con $Q'$.

**Caso con salto: $Q$ es posterior a $r$.** Entonces $Q$ es posterior a $e'$. Vale $j\ge 2$, $e'\in C_{j-1}$ y $r\in C_{j-1}$. El servidor de $C_{j-1}$ es $Y$, por (i).

*La letra $z_1$.* Contamos con el umbral $r$: $N_r(C_{j-1})\le N_r(Y)$. El lado izquierdo cuenta a $r$. El derecho no cuenta a $r$ ni a $n$. Entonces $Y$ tiene una letra pesada $z_1$ fuera de $C_{j-1}$. Está en $Q$ o es posterior a $Q$. $Q$ es apta con salto.

*La letra $e$.* Por el régimen, $z_1$ es anterior a $e$. Entonces $e$ es posterior a $Q$: no está en $C_{j-1}$.

*El cambio de letra.* Sea $B^\circ$ la lista $B$ con las letras $r$ y $z_1$ cambiadas entre sí. Su prefijo de $j-1$ letras es $Y^\circ=Y\setminus\{z_1\}\cup\{r\}$. No tiene prefijo de $j$ letras. Las letras $r$ y $z_1$ son mayores o iguales que $r$. Entonces $N_t(B^\circ_s)=N_t(B_s)$ para todo $t\le r$ y todo $s\le j-1$.

*Los datos del Lema de cuentas.* Usamos $C$, $B^\circ$, $Q$, $Y^\circ$, $e'$, $e$ y $T=r$. Valen como en el caso normal: las cuentas con $t\le r$ son las de $B$.

*Las cinco salidas.*

- (A) da una letra $\omega$ de $Y^\circ$ fuera de $C_{j-1}$, con $\omega>e'$ y $\omega\ne e$. Como $r\in C_{j-1}$, vale $\omega\in Y$ y $\omega\ne z_1$. Vale $\omega\ne r$. Las letras $z_1$ y $\omega$ están en $Q$ o son posteriores a $Q$. Vale F2, con dos letras.
- (B) da F3. (C) da F4. (D) da F5. La pareja apta es $Q$.
- (E) da una pareja $Q'$ entre $e'$ y $Q$, y una letra $\omega'$ de $C_{j-1}$, en $Q'$ o posterior. La letra $z_1$ es posterior a $Q'$.
  - Si $Q'$ es anterior a $r$, es apta. La letra $z_1$ cumple $z_1>e'$, $z_1\ne r$ y $z_1\ne e$. Vale F2 con $Q'$.
  - Si $Q'$ es posterior a $r$, es apta con salto. Vale $\omega'\ne z_1$, porque $z_1\notin C_{j-1}$. Vale $\omega'\ne r$, porque $r$ es anterior a $Q'$. Vale F2 con $Q'$, con dos letras. $\square$

## 5. El Teorema del tipo T

**Teorema del tipo T.** Sea una ventana de tipo T con (K1) y (K2), con $r$ suelta en $W_{c-2}$. Sea $C$ una disposición de $W_{c-2}$.

1. Si $C$ no está en el régimen, $C$ tiene cadena.
2. Si $C$ está en el régimen, son equivalentes:
   - (a) $C$ tiene continuación;
   - (b) $C$ tiene cadena;
   - (c) $C$ tiene un rasgo, de un lado o del otro.
3. La ventana no tiene fallas de dos pasos.

*Prueba.* El punto 1 sale de (T) y de T⁺. En el punto 2, (b) da (a). El Teorema de los rasgos del tipo T da (c) ⟹ (b). Probamos (a) ⟹ (c). Sea $B$ una continuación. Por la rigidez es del caso (α) o del (β). En el caso (α), el Lema de los rasgos del tipo T da un rasgo del lado α. En el caso (β) invertimos $C$ y $B$: queda una continuación del caso (α) en el régimen. La disposición invertida tiene un rasgo del lado α. Entonces $C$ tiene un rasgo del lado β. El punto 3 sale de los puntos 1 y 2. $\square$

*Con $r=c-3$* es el Teorema de la ventana apretada.

**Consecuencia 19.** Sea un sistema de ternas. Sea $C$ una falla de dos pasos con exactamente dos parejas en $W_c$. Entonces la ventana es de tipo L o de tipo F.

*Prueba.* Un sistema de ternas cumple (H). Por la Consecuencia 16, la ventana es de tipo T, L o F. Sea de tipo T. La pareja $\{r,c-2\}$ de $W_{c-1}$ es la terna $\{r,c-2,c-1\}$. Una pareja de $W_{c-2}$ con $r$ sería otra terna con $r$ y con $c-2$. Entonces $r$ es suelta en $W_{c-2}$. El teorema niega la falla. $\square$

*Con palabras abstractas* vale lo mismo, si pedimos (H) y $r$ suelta en $W_{c-2}$.

**El cuadro, con los tipos.** Sea $C$ una falla de dos pasos de un sistema de ternas, con exactamente dos parejas en $W_c$. Vale una de dos cosas.

- *Tipo L.* El punto $c-2$ no está en ninguna terna con $c-1$. Las dos ternas con $c-1$ son $\{p,h,c-1\}$ y $\{r,r',c-1\}$, con $r$ y $r'$ más pesadas que $p$ y que $h$. En $C$, las letras $r$ y $r'$ están entre $p$ y $h$.
- *Tipo F.* Las dos ternas con $c-1$ son $\{0,c-3,c-1\}$ y $\{1,c-2,c-1\}$, o son $\{0,c-2,c-1\}$ y $\{1,c-3,c-1\}$. La terna $\{0,1,c\}$ está en el sistema. Es la Proposición F⁺.

*Control con las fallas publicadas.* Los archivos `dos_pasos_fallas.txt` y `dos_pasos_fallas_c10.txt` tienen 11 056 fallas. Ninguna está en una ventana de tipo T. Lo comprueba la Parte 3 del control en Python.

## 6. El tipo F con una pareja abajo

Esta sección no usa las anteriores. Usa el Método y un cómputo chico.

*Ventana de tipo F.* Cumple (K1) y (K2). $W_c$ tiene las parejas $\{u,v\}$ y $\{x,y\}$. $W_{c-1}$ es $\{u,t\},\{v,n\}$ o es $\{u,n\},\{v,t\}$, con $t$ más pesada que $y$. Las letras especiales son $u$, $v$, $x$, $y$ y $t$.

**Proposición FP (a mano más cómputo).** Sea una ventana de tipo F con (K1) y (K2). Supongamos que $W_{c-2}$ tiene una pareja $Q$ distinta de $\{u,v\}$. Entonces toda disposición de $W_{c-2}$ tiene cadena.

*Prueba.* Usamos el Método. La familia: las ventanas de tipo F con una pareja $Q$ distinta de $\{u,v\}$ en $W_{c-2}$, con toda disposición. Marcamos $Q$. Partimos toda otra pareja. Quitamos toda letra genérica. Las operaciones conservan el tipo y la pareja $Q$. En un caso final, $W_{c-2}$ tiene la sola pareja $Q$, y toda letra es especial o de $Q$. Hay cinco letras especiales. Entonces $7\le c\le 9$. La Parte 4 del control recorre todo caso final. Toda disposición tiene cadena. $\square$

*Cifras.* Con $c=7$: 18 ventanas y 432 disposiciones. Con $c=8$: 60 y 7200. Con $c=9$: 42 y 30 240.

*La pareja $\{u,v\}$ es la excepción.* Con $Q=\{u,v\}$ el caso final tiene $c=7$. Son 2 ventanas y 48 disposiciones: 40 tienen cadena y 8 son fallas de dos pasos. Las ocho están en [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §6. Son la *variante* de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6. Sus dos ternas de palabras están en [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md), §6.

**Consecuencia 20.** Sea una ventana de tipo F con (K1) y (K2). Sea $C$ una disposición cerrada.

1. $W_{c-2}$ no tiene parejas, o su única pareja es $\{u,v\}$.
2. En un sistema de ternas, $W_{c-2}$ no tiene parejas.

*Prueba.* El punto 1 es la Proposición FP. En un sistema de ternas, $\{u,v,c\}$ es una terna. Una pareja $\{u,v\}$ de $W_{c-2}$ sería la terna $\{u,v,c-2\}$. Dos ternas comparten a lo sumo un punto. $\square$

**La Pregunta W, por tipos.** Sea un sistema de ternas, con exactamente dos parejas en $W_c$. Sea $C$ una falla de dos pasos.

- La ventana no es de tipo T: Teorema del tipo T.
- Si es de tipo F, $W_{c-2}$ no tiene parejas: Consecuencia 20.
- Queda el tipo L. Ahí están las 224 fallas con una pareja en $W_9$.

Entonces la Pregunta W equivale a esto: *en un sistema de ternas, ¿toda falla de dos pasos de tipo L tiene a lo sumo una pareja en $W_{c-2}$?*

## 7. Lo que queda

**La Pregunta W** sigue abierta en el tipo L.

- *Las 224 fallas con una pareja en $W_9$* son de tipo L. Tienen $W_{11}=\{1,2\},\{3,4\}$ y $W_{10}=\{1,5\},\{6,7\}$ o $\{2,5\},\{6,7\}$. La pareja de $W_9$ es $\{0,8\}$ o $\{1,8\}$: tiene la letra $c-3$.
- *Datos de exploración del tipo L, fuera del control.* Son casos finales: toda letra es especial o de una pareja de $W_{c-2}$.
  - Con una pareja abajo y $c\le 10$ no hay fallas. Hay disposiciones sin continuación: 24 con $c=9$ y 2888 con $c=10$.
  - Con una pareja abajo y $c=11$ hay 144 fallas. Las otras 80 de las 224 tienen una letra genérica.
  - Con dos parejas abajo y $c\le 11$ no hay fallas. Con $c=11$ hay 576 disposiciones sin continuación.
- *Por qué el Método no alcanza en el tipo L.* Hay casos finales cerrados y sin continuación. «Tiene cadena» no vale en toda la familia.
- *Tipo F.* Dato del revisor de la nota del esqueleto: con $c\le 10$, toda disposición cerrada de tipo F es una falla de dos pasos.

**Límites.**

- *El teorema pide (K1) y (K2).* No trata una $W_c$ con otra cantidad de parejas.
- *El teorema pide $r$ suelta en $W_{c-2}$.* La hipótesis se usa solo en el Lema de los rasgos del §4. La rigidez no la usa. Observación del revisor: la prueba del Teorema de los rasgos tampoco, porque el Método parte la pareja de $r$. No lo enunciamos aparte.
- *Con $r$ emparejada abajo, la equivalencia con los rasgos falla.* Dato del revisor, con $c=8$: $W_6=\{3,5\}$, $W_7=\{0,4\},\{5,6\}$, $W_8=\{0,1\},\{2,3\}$ y $C=0\;[3\,5]\;1\;2\;4$. Tiene cadena y no tiene rasgo. El revisor no halló fallas de dos pasos con $r$ emparejada y $c\le 10$. No lo probamos.
- *Un rasgo más simple no alcanza.* Dato de exploración: «una pareja posterior a $r$ y una letra pesada detrás» no da cadena. Entre todas las ventanas de tipo T de $c=9$ con $r$ suelta, hay 24 disposiciones así sin continuación. Ejemplo: $W_7=\{1,2\}$, $W_8=\{3,4\},\{5,7\}$, $W_9=\{0,1\},\{2,3\}$, $C=0\;3\;5\;[1\,2]\;6\;4$.
- *Quitar una letra pesada no conserva «tiene continuación».* Ejemplo de un solo paso: $W_5=\{3,4\}$, $W_6=\{0,1\},\{2,5\}$ y $C=0\;[3\,4]\;2\;1$. $C$ tiene continuación. Sin la letra 4 quedan $W_4$ sin parejas, $W_5=\{0,1\},\{2,4\}$ y $C=0\;3\;2\;1$: no la tiene. Por eso la prueba no reduce el tipo T a la ventana apretada.

## 8. Controles

- [control_tipo_t.cpp](control_tipo_t.cpp): `c++ -O2 -std=c++17 -o control_tipo_t control_tipo_t.cpp`. Uso: `./control_tipo_t c k [mod res] [t] [a] [n] [s]`. Recorre los casos finales del Teorema de los rasgos del tipo T. [Registro](control_tipo_t.log).
  - *Sin la letra `t`.* Recorre cada rasgo del lado α con marcas que cubren las letras extra. Es el cómputo de la prueba.
  - *Con la letra `t`.* Evalúa toda disposición del régimen. Pide: rasgo si y solo si cadena, y sin rasgo, sin continuación.
  - *Las letras `a` y `n`.* Limitan a las ventanas apretadas o a las no apretadas. Con `a` y `t`, las cifras son el doble de las de [control_ventana_apretada.cpp](control_ventana_apretada.cpp): este control evalúa los dos lados.
  - *La búsqueda.* Es la de [control_ventana_apretada.cpp](control_ventana_apretada.cpp), con su memoria de ramas muertas. La letra `s` la apaga.
  - *Tiempos, en un procesador.* Sin la letra `t`: 261 s con $k=2$ y $c=13$, 70 s con $k=1$ y $c=12$, y menos de 25 s cada otra corrida. Con la letra `t`: 336 s con $k=1$ y $c=12$, y 86 s con $k=2$ y $c=11$.
- [control_tipo_t.py](control_tipo_t.py): `python3 -B control_tipo_t.py parte [argumentos]`. Importa [control_dos_parejas_medio.py](control_dos_parejas_medio.py) y usa su búsqueda, sin la memoria. Pide Python 3.10 o posterior.
  - *Parte 1* (`1 c k`). Repite los casos finales con la letra `t`, con $c\le 10$ y $k=0$, y con $c=9$ y $k=1$. Da las mismas cifras que el programa en C++.
  - *Parte 2* (`2 c parejas`). Ventanas de tipo T no finales, apretadas y no apretadas: toda $W_{c-2}$ con cero a tres parejas y con $r$ suelta, con $c=9$. Comprueba el punto 1 del teorema, la rigidez y el Lema de los rasgos en cada continuación. Comprueba que rasgo, cadena y continuación coinciden. La corrida con $c=10$ no terminó: la frenamos a los 84 minutos. El revisor recorrió $c=10$ con su programa: ver el §9.
  - *Parte 3* (`3`). Lee las fallas publicadas. Ninguna está en una ventana de tipo T.
  - *Parte 4* (`4 c`). Casos finales de la Proposición FP, con $c=7$, 8 y 9. Es el cómputo de su prueba.
  - *Parte 5* (`5 c parejas`). Ventanas de tipo F no finales: toda $W_{c-2}$ con una a tres parejas y alguna distinta de $\{u,v\}$, con $c=8$ y 9; con una o dos parejas, con $c=10$. Toda disposición tiene cadena.

Toda corrida del registro termina con `TODO BIEN`. El [registro](control_tipo_t.log) junta 52 corridas: 40 del programa en C++ y 12 del control en Python.

## 9. Revisión

Revisó otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión separada. Ningún humano revisó la nota ni la revisión. El informe es [REVISION_TIPO_T.md](REVISION_TIPO_T.md). Sus programas y registros están en [revision_tipo_t](revision_tipo_t/).

**Independencia.** El revisor no leyó los controles ni sus registros. Escribió sus programas desde el texto de las notas. Dos límites. El autor y el revisor son instancias del mismo modelo: sus errores pueden coincidir. El revisor leyó el núcleo del revisor de la nota del esqueleto antes de escribir el suyo. Dice que no copió código.

**Veredicto.** No halló errores de matemática. Dio por probados los ocho enunciados: el Teorema de los rasgos, el Lema de cuentas, la rigidez, el Lema de los rasgos, el Teorema del tipo T, la Consecuencia 19, la Proposición FP y la Consecuencia 20. El Teorema del tipo T y la Consecuencia 19 dependen de citas que no volvió a probar. Halló un faltante de registro, de gravedad media, y ocho detalles menores.

**Qué revisó a mano.** Cada paso del §3, con sus bordes: $j=2$, $\kappa=1$, $I=1$ y $\lambda=0$. Los tres casos de la rigidez. El caso normal y el caso con salto del Lema de los rasgos, con las cinco salidas. Las operaciones del Método en el §2 y en el §6, y las cotas de $k$ y de $c$. Las citas, una por una.

**Qué corrió.** Usó unos 46 minutos de procesador.

- Repitió las 16 filas de la primera tabla del §2 y las 10 de la segunda. Las cifras coinciden. Usó dos generadores distintos de las disposiciones con rasgo en ocho filas.
- Recorrió toda ventana de tipo T no final con $r$ suelta y cero a tres parejas abajo, con $c=8$, 9 y 10: 35 622 720 disposiciones con $c=10$. Valen los tres puntos del teorema.
- Comprobó la rigidez y el Lema de los rasgos en cada continuación: 1 680 361 868 con $c=10$. Comprobó los datos y las salidas del Lema de cuentas en 97 614 558 usos.
- Tomó una muestra con $c=11$ y ventanas al azar con $c=11$ a 14. No halló excepciones.
- Enumeró el Lema de cuentas como enunciado abstracto, con $j-1\le 5$: 95 970 924 datos en el caso mayor. Cada salida, de (A) a (E), es la única en algún dato.
- Repitió los casos finales de la Proposición FP. Recorrió el tipo F no final con $c=7$ a 10, con alguna pareja distinta de $\{u,v\}$: toda disposición tiene cadena.
- Leyó las 11 056 fallas publicadas. Su núcleo las confirma como fallas. Ninguna es de tipo T: 144 son de tipo L y 10 912 de tipo F.
- Cruzó su núcleo con una fuerza bruta literal en 114 291 pruebas, con $c=5$ a 10.

**Qué intentó romper.**

- *Hipótesis «$r$ suelta».* Con $r$ emparejada abajo y $c=8$, 9 y 10: ninguna falla y ningún rasgo sin cadena. La equivalencia con los rasgos sí falla: 474, 32 520 y 1 300 188 disposiciones con cadena y sin rasgo.
- *Hipótesis (K2).* Sin (K2), los tres puntos valen en sus datos: $c=8$ y 9 completos, y una muestra con $c=10$. No es una prueba.
- *Rasgos debilitados.* Aflojó once condiciones de los rasgos, una por vez. Cada una agrega disposiciones sin cadena.
- *Lema de cuentas con una hipótesis menos.* Cuatro hipótesis hacen falta: dio un contraejemplo de cada una. El dato «todo otro bloque de $B$ dentro de $Y$ es suelto» no hizo falta en sus datos.

**Hallazgos y correcciones.**

1. *Media.* El §8 enlazaba un registro que no estaba en la carpeta. Ahora está: [control_tipo_t.log](control_tipo_t.log).
2. *Menor.* El título omite condiciones. Agregamos el párrafo «Alcance del título».
3. *Menor.* El rasgo F3 decía «entre $e'$ y $Q$». Ahora dice «posterior a $e'$ y anterior a $Q$».
4. *Menor.* Las tablas del §2 no decían qué ventanas cuentan. Ahora lo dicen.
5. *Menor.* El Caso II del §3 decía mal dónde se usan las cuentas de $C$. Ahora dice por qué cada cuenta está bien definida.
6. *Menor.* Dos datos del Lema de cuentas sobran. El §3 ahora lo dice.
7. *Menor.* La nota no decía dónde se usa «$r$ suelta». El §4 y el §7 ahora lo dicen.
8. *Menor.* La cita de las ocho fallas con $Q=\{u,v\}$ era incompleta. El §6 ahora cita las tres notas.
9. *Menor.* Dos frases del §7 eran ambiguas: el universo de «24» y el nombre de dos palabras. Están corregidas.

Los nueve están corregidos en el texto.

**Cambios del autor posteriores a la revisión.** El revisor no los vio.

- El §3 usa ahora $\kappa$, $A$, $a'_s$, $d_s$, $\eta$, $\tau$ y $\sigma$, como la nota de la ventana apretada. Las letras anteriores tenían dos sentidos.
- El punto (2) del Caso I dice ahora «$B_{s+1}\subseteq Y$».
- El §8 describe la Parte 2 del control en Python solo con $c=9$.

**Datos del revisor que la nota usa.** El ejemplo con $r$ emparejada del §7. La cifra de ventanas con el régimen vacío del §2. Nadie los revisó.

**Qué no revisó.** El control del autor y sus registros. Las pruebas de los resultados citados: el Método, el Teorema del esqueleto, T⁺, F⁺ y la Consecuencia 16. Las ventanas no finales con $c\ge 11$, salvo las muestras. El tipo L fuera de los casos finales del §7. Que las 224 fallas sean todas las de $c=11$ con una pareja abajo. Los tiempos del §8.
