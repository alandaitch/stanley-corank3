# La ventana apretada no tiene fallas de dos pasos

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Rasgos (§1).** Cinco formas, F1 a F5, de una disposición $C$ de una ventana apretada. Cada una pide una pareja de $C$ y hasta dos letras.
- **Teorema de los rasgos (§2; a mano más cómputo).** Una $C$ con un rasgo tiene cadena.
- **Lema de los rasgos (§3; a mano).** Una $C$ con una continuación del caso (α) tiene un rasgo del lado α.
- **Teorema de la ventana apretada (§4).** Sea $m=c-3$ suelta en $W_{c-2}$ y entre $p$ y $h$ en $C$. Entonces son equivalentes: $C$ tiene continuación, $C$ tiene cadena, $C$ tiene un rasgo. Una ventana apretada con (K1) y (K2), con $m$ suelta en $W_{c-2}$, no tiene fallas de dos pasos.
- **Consecuencia 18 (§4).** En un sistema de ternas, sea $C$ una falla de dos pasos con exactamente dos parejas en $W_c$. Entonces la terna $\{c-3,c-2,c-1\}$ no está en el sistema.
- **Qué no prueba.** No responde la Pregunta W. No trata las ventanas de tipo L ni de tipo F. No trata el tipo T con letras más pesadas que $r$. No trata la ventana apretada abstracta con $m$ emparejada en $W_{c-2}$. El §5 da datos.

## 1. Marco

Las definiciones son las de [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1, §2 y §5. Repetimos las que más se usan.

- *Ventana apretada.* $\{c-3,c-2\}$ es una pareja de $W_{c-1}$, como en la nota anterior. En esta nota pedimos además (K1) y (K2). Escribimos $m=c-3$ y $n=c-2$. La otra pareja de $W_{c-1}$ es $\{p,h\}$, con $p<h$. Las parejas de $W_c$ son $\{u,v\}$ y $\{x,y\}$, con $u<v<x<y<h<m$.
- *Hipótesis fija.* $m$ es suelta en $W_{c-2}$. En un sistema de ternas vale sola.
- *Lugares.* Contamos las letras de una disposición desde 1. Una pareja ocupa dos lugares seguidos.
- *Prefijos.* $C_s$ es el conjunto de las $s$ primeras letras de $C$, si $s$ es tamaño de prefijo. Lo mismo con $B_s$.
- *Umbrales.* $N_t(S)$ es la cantidad de letras de $S$ mayores o iguales que $t$. Para conjuntos de igual tamaño, $X\preceq Y$ equivale a $N_t(X)\le N_t(Y)$ para todo $t$.
- *Servir.* Sea $C\to B$ y sea $C_s$ un prefijo propio y no vacío. Su servidor es $B_s$ con $C_s\preceq B_s$: caso (i). O es $B_{s+1}$ con $B_{s+1}\preceq C_s\cup\{n\}$: caso (ii). El servidor es un prefijo propio de $B$.
- *$e'$ y $e$.* Sea $m$ entre $p$ y $h$ en $C$. $e'$ es la letra de $\{p,h\}$ anterior a $m$. $e$ es la posterior.
- *Anterior, posterior, entre.* Comparan bloques. Una letra es anterior a una pareja si su bloque es anterior. «Entre» es estricto.

Citamos cinco resultados de la nota anterior.

- *Método* (§2). Sea una familia de pares (ventana, disposición) cerrada por partir parejas no marcadas y por quitar letras genéricas no marcadas. Si todo miembro sin operación posible tiene cadena, todo miembro tiene cadena.
- *Teorema del esqueleto, parte (T)* (§3). En una ventana apretada, una $C$ sin cadena tiene a $m$ entre $p$ y $h$.
- *Lema de rigidez* (§5). Toda transición $C\to B$ es del caso (g), del (α) o del (β). En el caso (α), $C$ tiene una pareja en los lugares $j$ y $j+1$, el bloque $[m\,n]$ ocupa esos lugares en $B$, $m$ es posterior a esa pareja en $C$, y $C_{j-1}\preceq B_{j-1}$.
- *Corolario G2* (§5). Si $m$ está entre $p$ y $h$, toda continuación de $C$ es del caso (α) o del (β).
- *Inversión.* Invertir las dos disposiciones de una transición da una transición. Entonces invertir las tres disposiciones de una cadena da una cadena: la inversión conserva «tiene cadena».
  - *Cambia el caso (α) por el (β).* El bloque $[m\,n]$ pasa de los lugares $j$ y $j+1$ de $B$ a los lugares $c-1-j$ y $c-j$. La pareja de $C$ pasa de $j$ y $j+1$ a $c-2-j$ y $c-1-j$.

**Rasgos del lado α.** Sea $C$ una disposición de $W_{c-2}$ con $m$ entre $p$ y $h$.

- **F1.** $C$ tiene una pareja anterior a $m$ cuyo bloque es el de $e'$ o es anterior al de $e'$. Es la hipótesis (Hα) de la nota anterior.
- **F2.** $C$ tiene una pareja $Q$ anterior a $m$ y posterior a $e'$. Además tiene una letra $\omega$, en $Q$ o posterior a $Q$, con $\omega>e'$, $\omega\ne m$ y $\omega\ne e$.
- **F3.** $C$ tiene una pareja $Q$ anterior a $m$, y una letra $z$ entre $e'$ y $Q$, con $z<e$.
- **F4.** Vale $e'<e$. $C$ tiene una pareja $Q$ anterior a $m$, y una letra $z$ anterior a $e'$, con $e'<z<e$.
- **F5.** Vale $e<e'$. $C$ tiene una pareja $Q$ anterior a $m$, y dos letras $w$ y $z$ anteriores a $e'$. La letra $w$ es anterior a $z$. Vale $e<w<e'$ y $z<e$.

La pareja $Q$ y las letras $\omega$, $z$ y $w$ son las *marcas* del rasgo. Una letra marcada puede estar en otra pareja de $C$.

**Rasgos del lado β.** $C$ tiene el rasgo F$i$ del lado β si la disposición invertida tiene el rasgo F$i$ del lado α. En la disposición invertida, la letra de $\{p,h\}$ anterior a $m$ es $e$.

## 2. El Teorema de los rasgos

**Teorema de los rasgos (a mano más cómputo).** Sea una ventana apretada con (K1) y (K2), con $m$ suelta en $W_{c-2}$. Sea $C$ con $m$ entre $p$ y $h$. Si $C$ tiene un rasgo, de un lado o del otro, $C$ tiene cadena.

*Prueba.* Por la inversión alcanza el lado α. Usamos el Método. Elegimos un rasgo de $C$: si vale F1, elegimos F1, y su única marca es la pareja. Si F1 falla, toda pareja anterior a $m$ es posterior a $e'$. Las marcas del rasgo no se tocan. Partimos toda otra pareja, en cualquier orden. Quitamos toda letra genérica no marcada.

*Las operaciones conservan el rasgo.* No mueven los bloques que quedan. No cambian el orden de peso. Nunca quitan $e'$, $e$, $m$, las letras de $Q$ ni una letra marcada. Una letra marcada de una pareja partida queda en el lugar de su pareja. La ventana sigue con (K1) y (K2): lo prueba la nota anterior, §2. Sigue apretada: $m$ y $n$ no se quitan, y siguen siendo las dos letras más pesadas de $W_{c-1}$.

*Casos finales.* $W_{c-2}$ tiene la sola pareja $Q$. Toda letra de 0 a $c-4$ es especial, es de $Q$ o es una letra marcada. Sea $k$ la cantidad de letras que no son especiales ni de $Q$. Hay seis letras especiales menores que $m$, como máximo. Entonces $c-3\le 8+k$. Vale $k=0$ en F1, $k\le 1$ en F2 a F4, y $k\le 2$ en F5.

*Cómputo.* El control en C++ recorre todo caso final. Con $k\le 1$ evalúa toda disposición con $m$ entre $p$ y $h$ y con $Q$ anterior a $m$. Con $k=2$ evalúa las disposiciones con F5 cuyas letras $w$ y $z$ son las dos letras extra, con $Q$ posterior a $e'$ o con $e'$ en $Q$. Las otras disposiciones con F5 tienen $Q$ anterior a $e'$: ahí vale F1, y la prueba elige F1. Toda disposición evaluada con un rasgo tiene cadena. $\square$

**Las cifras.**

| $k$ | $c$ | ventanas | disposiciones evaluadas | sin rasgo |
|---|---|---|---|---|
| 0 | 8 | 36 | 720 | 66 |
| 0 | 9 | 190 | 22 800 | 2550 |
| 0 | 10 | 294 | 246 960 | 31 320 |
| 0 | 11 | 140 | 940 800 | 130 032 |
| 1 | 9 | 216 | 25 920 | 1853 |
| 1 | 10 | 1330 | 1 117 200 | 100 650 |
| 1 | 11 | 2352 | 15 805 440 | 1 651 644 |
| 1 | 12 | 1260 | 76 204 800 | 8 829 912 |
| 2 | 10 | 756 | 2940 | no se evalúan |
| 2 | 11 | 5320 | 139 440 | no se evalúan |
| 2 | 12 | 10 584 | 1 950 480 | no se evalúan |
| 2 | 13 | 6300 | 7 938 000 | no se evalúan |

- Con $k\le 1$, toda disposición con un rasgo tiene cadena. Toda disposición sin rasgo del lado α carece de continuación del caso (α): ahí $Q$ es la única pareja, y el control halla que no tiene ninguna continuación.
- Con $k=2$, toda disposición evaluada tiene cadena.
- Ninguna disposición de la tabla es una falla de dos pasos.

*Nota.* Las ventanas con $Q=\{p,h\}$ no entran: ahí $m$ no queda entre $p$ y $h$.

## 3. El Lema de los rasgos

**Lema de los rasgos (a mano).** Sea una ventana apretada con (K1) y (K2), con $m$ suelta en $W_{c-2}$. Sea $C$ con $m$ entre $p$ y $h$. Sea $B$ una continuación de $C$ del caso (α). Entonces $C$ tiene un rasgo del lado α.

*Prueba.* Suponemos que F1 falla. Hallamos otro rasgo.

**Paso 0: datos.** Sea $Q$ la pareja de $C$ en los lugares $j$ y $j+1$. El bloque $[m\,n]$ ocupa esos lugares en $B$. Sea $Y=B_{j-1}$. La rigidez da $C_{j-1}\preceq Y$. Como F1 falla:

- $e'$ es suelta en $C$, y todo bloque anterior a $e'$ es suelto;
- $Q$ es posterior a $e'$. Entonces $e'\in C_{j-1}$.

Sea $I$ el lugar de $e'$ en $C$. Todo $s\le I$ es tamaño de prefijo de $C$. La letra $e$ es posterior a $m$: no está en $C_{j-1}$. Toda letra de $B$ distinta de $n$ es una letra de $C$.

*Regla de servir.* Sea $s\le j-1$ un tamaño de prefijo de $C$, con $s\ge 1$. Si $s<j-1$, su servidor es $B_s$ por (i) o $B_{s+1}$ por (ii). Si $s=j-1$, su servidor es $Y$ por (i): $B$ no tiene prefijo de $j$ letras.

**Paso 1: el bloque $[p\,h]$ es posterior a $[m\,n]$ en $B$.** Entonces $e'\notin Y$. Contamos con el umbral $e'$: $N_{e'}(C_{j-1})\le N_{e'}(Y)$. El lado izquierdo cuenta a $e'$. El derecho no. Entonces $Y$ tiene una letra $\omega>e'$ fuera de $C_{j-1}$. Como $\omega\in Y$, vale $\omega\ne m$ y $\omega\ne e$. Como $\omega\notin C_{j-1}$, $\omega$ está en $Q$ o es posterior a $Q$ en $C$. Vale F2.

**Paso 2: el bloque $[p\,h]$ es anterior a $[m\,n]$ en $B$.** Ocupa los lugares $\kappa$ y $\kappa+1$, con $\kappa+1\le j-1$. Entonces $e\in Y$ y $e'\in Y$. $B$ no tiene prefijo de $\kappa$ letras.

Sea $\Delta=Y\setminus C_{j-1}$. Vale $e\in\Delta$.

- Si $\Delta$ tiene una letra $\omega\ne e$ con $\omega>e'$: vale F2, como en el paso 1.
- Si una letra $z$ entre $e'$ y $Q$ cumple $z<e$: vale F3.

Suponemos desde ahora:

- **(a)** toda letra de $\Delta$ distinta de $e$ es menor que $e'$;
- **(b)** toda letra de $C$ entre $e'$ y $Q$ es mayor que $e$.

Separamos dos casos por el orden de $e'$ y $e$.

### Caso I: $e'<e$

Si una letra $z$ anterior a $e'$ cumple $e'<z<e$: vale F4. Suponemos:

- **(c)** toda letra anterior a $e'$ es menor que $e'$ o mayor que $e$.

Llamamos *alta* a una letra mayor que $e$. Por (b) y (c), toda letra de $C_{j-1}$ distinta de $e'$ es alta o es menor que $e'$. Sea $A$ el conjunto de las altas de $C_{j-1}$.

*Las altas de $Y$.* Una letra de $Y$ está en $C_{j-1}$ o en $\Delta$. Por (a), las altas de $Y$ están en $A$. El umbral $e+1$ en $C_{j-1}\preceq Y$ da $|A|\le|A\cap Y|$. Entonces $A\subseteq Y$, y las altas de $Y$ son las de $A$.

Para $s\le j-1$, sea $a_s$ la cantidad de altas entre las $s$ primeras letras de $C$. Sea $a'_s$ lo mismo con $B$. Las dos cuentas están bien definidas, también si $s$ cae dentro de una pareja. Por (b), una pareja de $C$ entre $e'$ y $Q$ tiene sus dos letras altas. Las letras $e$ y $e'$ no son altas. Vale $a_{j-1}=a'_{j-1}=|A|$.

- **(1)** Sea $I\le s\le j-1$. Los lugares $s+1$ a $j-1$ de $C$ tienen letras altas, por (b). Entonces $a_s=|A|-(j-1-s)$. Cada lugar tiene una letra: $a'_s\ge|A|-(j-1-s)$. Entonces $a'_s\ge a_s$.
- **(2)** *Umbral $e'$.* Las letras de $C_{j-1}$ mayores o iguales que $e'$ son las altas y $e'$. Las de $Y$ son las altas, $e'$ y $e$. Sea $C_s$ con servidor $B_{s+1}$ por (ii), con $s+1\ge \kappa+1$ y con $s\le j-2$. Así $B_{s+1}\subseteq Y$. Entonces $a'_{s+1}+2\le a_s+[s\ge I]+1$.
- **(3)** *Umbral $e+1$.* Si $B_s$ sirve a $C_s$ por (i), entonces $a_s\le a'_s$.

*Si $\kappa<I$.* El tamaño $\kappa$ es de prefijo de $C$. Su servidor es $B_{\kappa+1}$ por (ii). Por (2), $a'_{\kappa+1}\le a_\kappa-1$. Probamos por inducción: $a'_s\le a_{s-1}-1$ para $\kappa+1\le s\le I$. Sea $s<I$ con $a'_s\le a_{s-1}-1$. Entonces $a'_s<a_s$, y (3) niega el caso (i). El servidor de $C_s$ es $B_{s+1}$ por (ii). Por (2), $a'_{s+1}\le a_s-1$. Con $s=I$ queda $a'_I\le a_{I-1}-1=a_I-1$: el lugar $I$ tiene a $e'$. Contradice (1).

*Si $\kappa\ge I$ y $\kappa$ es tamaño de prefijo de $C$.* Su servidor es $B_{\kappa+1}$ por (ii). Por (2), $a'_{\kappa+1}\le a_\kappa$. El lugar $\kappa+1$ de $C$ es posterior a $e'$ y anterior a $Q$: tiene una letra alta. Entonces $a_{\kappa+1}=a_\kappa+1>a'_{\kappa+1}$. Contradice (1) con $s=\kappa+1$.

*Si $\kappa$ no es tamaño de prefijo de $C$.* $C$ tiene una pareja $Q'$ en los lugares $\kappa$ y $\kappa+1$. Todo bloque hasta $e'$ es suelto: $Q'$ es posterior a $e'$. Vale $\kappa+1\le j-1$: $Q'$ es anterior a $Q$. Por (b), sus letras son mayores que $e$, y $e>e'$. Vale F2 con la pareja $Q'$ y con $\omega$ una letra de $Q'$.

### Caso II: $e<e'$

Por (a), toda letra de $\Delta$ es menor que $e'$.

Si dos letras $w$ y $z$ anteriores a $e'$ cumplen: $w$ anterior a $z$, $e<w<e'$ y $z<e$, vale F5. Suponemos:

- **(d)** ninguna letra de peso entre $e$ y $e'$ es anterior a una letra menor que $e$, entre las anteriores a $e'$.

Llamamos *baja* a una letra menor que $e$, *media* a una de peso entre $e$ y $e'$, y *alta* a una mayor que $e'$. Por (b), las bajas de $C_{j-1}$ son anteriores a $e'$. Sea $\Lambda$ su cantidad. Sea $\lambda$ el lugar de la última, o $\lambda=0$ si no hay. Vale $\lambda\le I-1$. Por (d), los lugares 1 a $\lambda$ de $C$ tienen solo bajas y altas.

Sea $\ell_s$ la cantidad de bajas entre las $s$ primeras letras de $C$. Sea $\ell'_s$ lo mismo con $B$. Las dos cuentas están bien definidas. Por (b), una pareja de $C$ entre $e'$ y $Q$ no tiene bajas. Las letras $e$ y $e'$ no son bajas.

- **(4)** *$\ell'_{j-1}\le\Lambda-1$.* El umbral $e+1$ en $C_{j-1}\preceq Y$: $C_{j-1}$ tiene $j-1-\Lambda$ letras mayores que $e$. $Y$ tiene a $e$: tiene $j-2-\ell'_{j-1}$ letras mayores que $e$. En particular $\Lambda\ge 1$.
- **(5)** *Si $B_{s+1}$ sirve a $C_s$ por (ii), entonces $\ell'_{s+1}\ge\ell_s$.* Es el umbral $e$: $s+1-\ell'_{s+1}\le s-\ell_s+1$.
- **(6)** *Ningún $C_s$ con $\lambda\le s\le j-2$ tiene servidor por (ii).* Si no, por (5), $\ell'_{s+1}\ge\ell_s=\Lambda$. Pero $\ell'_{s+1}\le\ell'_{j-1}\le\Lambda-1$.

*Si $\kappa$ no es tamaño de prefijo de $C$.* $C$ tiene una pareja $Q'$ en los lugares $\kappa$ y $\kappa+1$, posterior a $e'$ y anterior a $Q$. El tamaño $\kappa-1$ es de prefijo de $C$, con $\kappa-1\ge I$. Su servidor es $B_{\kappa-1}$ por (i). El umbral $e'$: $C_{\kappa-1}$ tiene a $e'$, y $B_{\kappa-1}$ no. Entonces $B_{\kappa-1}$ tiene una letra alta $\eta$ fuera de $C_{\kappa-1}$. Como $\eta\in Y$ y las letras de $\Delta$ son menores que $e'$, vale $\eta\in C_{j-1}$. Entonces $\eta$ está en $Q'$ o es posterior a $Q'$. Vale $\eta>e'$, $\eta\ne m$ y $\eta\ne e$. Vale F2 con la pareja $Q'$ y con $\omega=\eta$.

*Si $\kappa$ es tamaño de prefijo de $C$.* Su servidor es $B_{\kappa+1}$ por (ii). Por (6), $\kappa<\lambda$. Llegamos a una contradicción en tres pasos.

*Primero: el lugar $\kappa$.* Si $\kappa\ge 2$, el servidor de $C_{\kappa-1}$ es $B_{\kappa-1}$ por (i). El umbral $e$ da $\ell'_{\kappa-1}\le\ell_{\kappa-1}$. Con $\kappa=1$ las dos cifras son 0. Las letras $e$ y $e'$ no son bajas: $\ell'_{\kappa+1}=\ell'_{\kappa-1}$. Por (5), $\ell_\kappa\le\ell'_{\kappa+1}$. Entonces $\ell_\kappa\le\ell'_{\kappa-1}\le\ell_{\kappa-1}\le\ell_\kappa$: son iguales. La letra del lugar $\kappa$ de $C$ no es baja. Como $\kappa<\lambda$, es alta.

Sea $a_s$ la cantidad de altas entre las $s$ primeras letras de $C$, con $s\le\lambda$. Sea $a'_s$ lo mismo con $B$. $C_{\kappa-1}$ tiene solo bajas y altas: $a_{\kappa-1}=\kappa-1-\ell_{\kappa-1}$. $B_{\kappa-1}$ tiene $\kappa-1-\ell'_{\kappa-1}=a_{\kappa-1}$ letras no bajas. Entonces $a'_{\kappa-1}\le a_{\kappa-1}$. El umbral $e'+1$ en (i) da $a_{\kappa-1}\le a'_{\kappa-1}$. Entonces $a'_{\kappa+1}=a'_{\kappa-1}=a_{\kappa-1}=a_\kappa-1$.

*Segundo: una cuenta que no baja.* Para $\kappa+1\le s\le\lambda$ sean $d_s=a_s-a'_s$ y $q_s=\ell_s-\ell'_s$. Afirmamos: $d_s\ge 1$ y $d_s+q_s\ge 2$.

- *Base.* El lugar $\kappa+1$ de $C$ tiene una baja o una alta, porque $\kappa+1\le\lambda$. Si es alta, $d_{\kappa+1}=2$ y $q_{\kappa+1}=0$. Si es baja, $d_{\kappa+1}=1$ y $q_{\kappa+1}=1$.
- *Paso.* Sea $s<\lambda$ con la afirmación. Como $d_s\ge 1$, el umbral $e'+1$ niega el caso (i). El servidor de $C_s$ es $B_{s+1}$ por (ii). Sea $\tau$ la letra del lugar $s+1$ de $B$, y $\sigma$ la de $C$. La letra $\sigma$ es baja o alta. Por (5), $q_s\le[\tau\text{ baja}]$. El umbral $e'$ da $a'_{s+1}+1\le a_s+1$: $B_{s+1}$ tiene a $e'$, y $C_s$ no. Entonces $d_s\ge[\tau\text{ alta}]$.
- La suma $d+q$ sube en 1 por $\sigma$. Baja en 1 si $\tau$ es baja o alta. Entonces $d_{s+1}+q_{s+1}\ge d_s+q_s\ge 2$.
- Si $\tau$ no es alta, $d_{s+1}\ge d_s\ge 1$. Si $\tau$ es alta, no es baja: $q_s\le 0$. Entonces $d_s\ge 2$ y $d_{s+1}\ge 1$.

*Tercero: el lugar $\lambda$.* Vale $d_\lambda\ge 1$. El umbral $e'+1$ niega el caso (i) para $C_\lambda$. Su servidor es $B_{\lambda+1}$ por (ii). Vale $\lambda\le I-1\le j-2$. Contradice (6).

Los dos casos terminan en un rasgo o en una contradicción. $\square$

## 4. El Teorema de la ventana apretada

**Teorema de la ventana apretada.** Sea una ventana apretada con (K1) y (K2), con $m$ suelta en $W_{c-2}$. Sea $C$ una disposición de $W_{c-2}$.

1. Si $m$ no está entre $p$ y $h$, $C$ tiene cadena.
2. Si $m$ está entre $p$ y $h$, son equivalentes:
   - (a) $C$ tiene continuación;
   - (b) $C$ tiene cadena;
   - (c) $C$ tiene un rasgo, de un lado o del otro.
3. La ventana no tiene fallas de dos pasos.

*Prueba.* El punto 1 es el Teorema del esqueleto, parte (T). En el punto 2, (b) da (a). El Teorema de los rasgos da (c) ⟹ (b). Probamos (a) ⟹ (c). Sea $B$ una continuación. Por el Corolario G2 es del caso (α) o del (β). En el caso (α), el Lema de los rasgos da un rasgo del lado α. En el caso (β) invertimos $C$ y $B$: queda una continuación del caso (α), y la disposición invertida tiene un rasgo del lado α. Entonces $C$ tiene un rasgo del lado β. El punto 3 sale de los puntos 1 y 2. $\square$

**Consecuencia 18.** Sea un sistema de ternas. Sea $C$ una falla de dos pasos con exactamente dos parejas en $W_c$. Entonces $\{c-3,c-2\}$ no es una pareja de $W_{c-1}$: la terna $\{c-3,c-2,c-1\}$ no está en el sistema.

*Prueba.* Un sistema de ternas cumple (H). La ventana cumple (K1) y (K2): nota anterior, §1. Si $\{c-3,c-2\}$ es una pareja de $W_{c-1}$, la ventana es apretada. La letra $m$ es suelta en $W_{c-2}$: dos ternas comparten a lo sumo un punto. El teorema niega la falla. $\square$

**Con la Consecuencia 16.** En un sistema de ternas, una falla de dos pasos con exactamente dos parejas en $W_c$ vive en una ventana de tipo L, de tipo F, o de tipo T con una letra más pesada que $r$.

*Con palabras abstractas y (H)* queda un cuarto caso: la ventana apretada con $m$ emparejada en $W_{c-2}$. *Dato del revisor:* ahí no hay fallas con $c=8$, 9 y 10. Son 5640, 396 720 y 17 992 800 disposiciones.

*Control con las fallas publicadas.* Los archivos `dos_pasos_fallas.txt` y `dos_pasos_fallas_c10.txt` tienen 11 056 fallas. Ninguna está en una ventana apretada. Lo comprueba la Parte 3 del control en Python.

## 5. Lo que queda

**Pregunta T3.** ¿Una ventana de tipo T con (K1) y (K2) tiene fallas de dos pasos?

- *Respuesta posterior.* No, si $r$ es suelta en $W_{c-2}$. Es el Teorema del tipo T de [El tipo T](TIPO_T.md), §5.

- *Dato de exploración, fuera del control.* Tipo T no apretado, en sistemas de ternas, con hasta tres parejas en $W_{c-2}$: ninguna falla. Son 200 ventanas con $c=9$, 5361 con $c=10$ y 74 720 con $c=11$.
- *Qué falta.* El Lema de rigidez pide que $m$ sea la letra más pesada de $C$. Con letras más pesadas que $r$ no vale tal cual.

**Los tipos L y F.** Las fallas conocidas viven ahí. *Dato de exploración:* con $c\le 10$, en sistemas de ternas y con hasta tres parejas en $W_{c-2}$, toda falla tiene $W_{c-2}$ sin parejas. Con $c=11$ la nota [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md) cita 224 fallas con una pareja en $W_9$.

**La Pregunta W** sigue abierta. Queda repartida en tres casos: tipo L, tipo F, y tipo T con una letra más pesada que $r$. La nota [El tipo T](TIPO_T.md) cierra el tipo T y el tipo F: queda el tipo L.

**Límites.**

- *El teorema pide (K1) y (K2).* No trata una $W_c$ con otra cantidad de parejas.
- *El teorema pide $m$ suelta en $W_{c-2}$.* La nota no mira el caso abstracto con $m$ emparejada abajo.
- *Los rasgos son de la ventana apretada.* No los probamos en otro tipo de ventana.

## 6. Controles

- [control_ventana_apretada.cpp](control_ventana_apretada.cpp): `c++ -O2 -std=c++17 -o control_ventana_apretada control_ventana_apretada.cpp`. Uso: `./control_ventana_apretada c k [mod res] [t] [s]`. Recorre los casos finales del Teorema de los rasgos. La letra `t` evalúa también las disposiciones sin rasgo. `mod res` reparte las ventanas entre procesos. La letra `s` apaga la memoria de ramas muertas. [Registro](control_ventana_apretada.log).
  - *La búsqueda.* Es la de [control_dos_parejas_medio.py](control_dos_parejas_medio.py), con la definición literal de servir. Agrega una memoria: una rama sin continuación se marca por su conjunto de bloques puestos. El estado de la búsqueda depende solo de ese conjunto. Las corridas con `s` dan las mismas cifras, hasta $c=11$ con $k=0$ y hasta $c=10$ con $k=1$.
  - *Tiempos.* Todo salvo dos corridas tarda menos de un minuto. `12 1 t` va en tres procesos y tarda 6 minutos de procesador. `13 2` va en dos procesos y tarda un minuto.
- [control_ventana_apretada.py](control_ventana_apretada.py): `python3 -B control_ventana_apretada.py parte [argumentos]`. Importa [control_dos_parejas_medio.py](control_dos_parejas_medio.py) y usa su búsqueda, sin la memoria. Pide Python 3.10 o posterior.
  - *Parte 1* (`1 c k`). Repite los casos finales con $c\le 10$ y $k=0$, con $c=9$ y $k=1$, y con $c=10$ y $k=2$. Da las mismas cifras por rasgo que el programa en C++.
  - *Parte 2* (`2 c parejas`). Ventanas apretadas con (K1) y (K2), no finales: toda $W_{c-2}$ con una a tres parejas, con $c=8$ y $c=9$. Comprueba el Lema de los rasgos en cada continuación. Comprueba que rasgo, cadena y continuación coinciden.
  - *Parte 3* (`3`). Lee las fallas publicadas. Ninguna está en una ventana apretada.

Toda corrida termina con `TODO BIEN`.

## 7. Revisión

Revisó otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión separada. Ningún humano revisó la nota ni la revisión. El informe es [REVISION_VENTANA_APRETADA.md](REVISION_VENTANA_APRETADA.md). Sus programas y registros están en [revision_ventana_apretada](revision_ventana_apretada/).

**Independencia.** El revisor no leyó los controles ni sus registros. Escribió sus programas desde el texto de la nota: un núcleo en C++ y una fuerza bruta en Python. Límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.

**Veredicto.** No halló contraejemplos ni errores en los enunciados. Son correctos: el Teorema de los rasgos, el Lema de los rasgos, el Teorema de la ventana apretada y la Consecuencia 18. Halló dos puntos de gravedad media en el texto y seis menores.

**Qué revisó a mano.** Cada línea del §3, con sus bordes: $\kappa=1$, $\kappa=I$, $\kappa+1=j-1$ e $I=j-1$. Las operaciones del §2 y las cotas de $k$ y de $c$. El uso de la inversión y la Consecuencia 18.

**Qué corrió.** Usó unos 40 minutos de procesador.

- Repitió toda fila de la tabla del §2 con $k\le 1$. Las cifras coinciden.
- Recorrió toda ventana apretada con $m$ suelta y toda $W_{c-2}$, con $c=8$, 9 y 10: 27 888 840 disposiciones con $c=10$. Fuera del tramo todas tienen cadena. En el tramo, continuación, cadena y rasgo coinciden.
- Comprobó el Lema en cada continuación: 1 472 265 736 con $c=10$. Donde F1 falla comprobó cada paso de la prueba.
- Con $c=11$ comprobó «continuación si y solo si rasgo» en 19 910 880 disposiciones. Con $c=12$ lo hizo en 10 de los 30 pares $(p,h)$. Tomó muestras con $c=11$, 12 y 13, con una a cuatro parejas abajo.
- Comprobó la Consecuencia 18 de forma directa, sin (K1) ni (K2): toda ventana de ternas con $c\le 9$, y con $c=10$ toda ventana con $\{7,8\}$ en $W_9$.

**Hallazgos y correcciones.**

1. *Media.* El §2 describía mal las filas con $k=2$. El control evalúa las disposiciones con F5 y con $Q$ posterior a $e'$ o con $e'$ en $Q$. Las otras tienen F1. La prueba ahora elige F1 cuando vale, y el párrafo del cómputo dice qué evalúa. El revisor evaluó por su cuenta los conjuntos enteros con $c=10$, 11 y 12, y la clase «$Q$ posterior a $e'$» con $c=13$: todas tienen cadena.
2. *Media.* La frase «Con la Consecuencia 16» hablaba de toda falla con (H). El teorema pide $m$ suelta en $W_{c-2}$. Ahora la frase pide un sistema de ternas, y nombra el cuarto caso abstracto.
3. *Menor.* El Resumen omitía «$m$ suelta en $W_{c-2}$».
4. *Menor.* Las cuentas del §3 no decían por qué están bien definidas dentro de una pareja.
5. *Menor.* El punto (2) del Caso I no decía $s\le j-2$.
6. *Menor.* Había letras repetidas con dos sentidos. El §3 ahora usa $\kappa$, $A$, $a'_s$, $d_s$, $\eta$, $\tau$ y $\sigma$.
7. *Menor.* La inversión se citaba sin decir por qué cambia (α) por (β) y por qué conserva «tiene cadena».
8. *Menor.* La definición de ventana apretada difería de la nota anterior.

Los ocho están corregidos en el texto.

**Datos del revisor que la nota usa.** El dato del cuarto caso abstracto, en el §4. Nadie lo revisó.

**Observaciones del revisor.** El Lema no usa $W_c$ ni (K1). Entonces «continuación si y solo si rasgo» no depende de $W_c$. Los subcasos con $Q'$ no son vacíos: con $c=10$ aparecen 72 y 1092 veces por lado.

**Qué no revisó.** El control del autor y sus registros. La nota anterior: tomó como hipótesis sus resultados. El teorema con cadena en toda ventana de $c=11$. La Consecuencia 18 con $c\ge 11$. Las corridas con `s` y las partes del control en Python.
