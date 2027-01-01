# El criterio del esqueleto: dónde puede haber una disposición cerrada

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md) y a [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Proposición R (§2; a mano).** Partir parejas de $C$ y quitar letras genéricas conserva «cerrada». Es el Hecho 3 y el Lema D de la nota anterior, usados juntos.
- **Teorema del esqueleto (§3; a mano más cómputo).** Sea una ventana con (K1) y (K2). Una $C$ cerrada obliga a la ventana a ser de tipo T, L o F. Además restringe el orden de tres a cinco letras de $C$.
- **Lema U (§3; a mano más cómputo; lo aportó la revisión independiente).** Sea $W_c$ con exactamente dos parejas separadas y $W_{c-1}$ con a lo sumo una pareja. Entonces toda disposición de $W_{c-2}$ tiene cadena.
- **Consecuencia 16 (§3).** En una ventana con (K1) y (K2) de otro tipo, toda disposición de $W_{c-2}$ tiene cadena. Vale con cualquier $W_{c-2}$. Una falla de dos pasos con (H) y con exactamente dos parejas en $W_c$ vive en una ventana de tipo T, L o F.
- **Proposiciones T⁺ y F⁺ (§4; a mano más cómputo).** Tipo T: en una $C$ cerrada, toda letra más pesada que $r$ está entre $p$ y $h$. Tipo F: una $C$ cerrada obliga a $W_{c-1}$ a ser de la familia $F$.
- **Lema de rigidez (§5; a mano).** Sea $\{c-3,c-2\}$ una pareja de $W_{c-1}$, y sea $c-3$ suelta en $W_{c-2}$. Toda transición $C\to B$ es de uno de tres tipos. En dos de ellos el bloque $[m\,n]$ ocupa el lugar de una pareja de $C$.
- **Teorema de la anfitriona (§6; a mano más cómputo).** Ventana apretada, con $m=c-3$ entre $p$ y $h$ en $C$. Sea $e'$ la letra de $\{p,h\}$ anterior a $m$, y $e$ la posterior. Si $C$ tiene una pareja anterior a $m$, en el bloque de $e'$ o antes, $C$ tiene cadena. Lo mismo con una pareja posterior a $m$, en el bloque de $e$ o después.
- **Consecuencia 17 (§6).** En una ventana apretada, una $C$ cerrada tiene a $m$ entre $p$ y $h$. Las letras $p$ y $h$ son sueltas en $C$. Toda pareja de $C$ está entre $p$ y $h$.
- **Qué no prueba.** No responde la Pregunta W. No decide si una ventana apretada tiene fallas de dos pasos: es la Pregunta T2 del §7. La nota siguiente, [La ventana apretada](VENTANA_APRETADA.md), responde esa pregunta.

## 1. Marco

Las definiciones son las de [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §1, y las de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §1 y §6. Las palabras son *abstractas*, salvo aviso. Repetimos las que más se usan.

- *Ventana.* $C$ es una disposición de $W_{c-2}$, $B$ una de $W_{c-1}$ y $E$ una de $W_c$. La letra nueva de $C\to B$ es $n=c-2$. La de $B\to E$ es $g=c-1$.
- *Viva y muerta.* $B$ es viva si tiene continuación en $W_c$. Si no, es muerta.
- *Cadena.* $C$ tiene cadena si hay $C\to B\to E$. O sea: $C$ tiene una continuación viva.
- *Cerrada.* $C$ es cerrada si no tiene cadena. Una *falla de dos pasos* es una $C$ cerrada con alguna continuación.
- *Genérica.* Una letra $z\le c-3$ es genérica si es suelta en $W_{c-2}$, en $W_{c-1}$ y en $W_c$.

Fijamos dos condiciones sobre la ventana.

- **(K1)** $W_c$ tiene exactamente dos parejas, $\{u,v\}$ y $\{x,y\}$, con $u<v<x<y\le c-4$.
- **(K2)** $W_{c-1}$ tiene exactamente dos parejas. Cada una tiene una letra más pesada que $y$.

*De dónde salen.* Sea $C$ una falla de dos pasos con (H) y con exactamente dos parejas en $W_c$. La Consecuencia 12 de Pareja alta da (K1). El Teorema B de Dos parejas en el medio da: $W_{c-1}$ tiene a lo sumo dos parejas, y cada una tiene una letra más pesada que $y$. El Lema U del §3 da: $W_{c-1}$ tiene dos parejas o más. Juntos dan (K2). Al revés, (K1) y (K2) dan (H): $\{x,y\}$ no es pareja de $W_{c-1}$, porque no tiene una letra más pesada que $y$.

Más definiciones de esta nota.

- *Letra especial.* Es una letra de una pareja de $W_{c-1}$ o de $W_c$, distinta de $n$. Toda letra especial es a lo sumo $c-3$. Hay entre cinco y ocho.
- *Entre.* Sean $\alpha$, $\beta$ y $\gamma$ letras de una disposición. $\beta$ está *entre* $\alpha$ y $\gamma$ si su bloque está estrictamente entre el bloque de $\alpha$ y el de $\gamma$. Los tres bloques son distintos.
- *Esqueleto.* Una ventana es un esqueleto si $W_{c-2}$ no tiene parejas y toda letra de 0 a $c-3$ es especial. Entonces $7\le c\le 10$.
- *Tamaños de prefijo.* En el §5 contamos también el prefijo vacío y la disposición entera.

*Tipos de una ventana con (K1) y (K2).* Miran solo el peso de las letras especiales.

- **Tipo T.** $n$ está en una pareja $\{r,n\}$ de $W_{c-1}$, y $r$ pesa más que toda otra letra especial. La otra pareja es $\{p,h\}$.
- **Tipo L.** $n$ es suelta en $W_{c-1}$. Una pareja $\{r,r'\}$ de $W_{c-1}$ tiene sus dos letras más pesadas que las dos de la otra, $\{p,h\}$.
- **Tipo F.** $W_{c-1}$ es $\{u,t\},\{v,n\}$ o es $\{u,n\},\{v,t\}$, con $t$ una letra más pesada que $y$.

Los tres tipos se excluyen. En el tipo F la compañera de $n$ es $u$ o $v$: no es la letra especial más pesada.

*Ventana apretada.* $\{c-3,c-2\}$ es una pareja de $W_{c-1}$. Escribimos $m=c-3$. Con (K1) y (K2) es el tipo T con $r=c-3$.

Citamos cinco resultados.

- *Hecho 3* (Dos parejas en el medio, §6). Sea $C'$ la disposición $C$ con una pareja partida, en cualquier orden. Si $C$ es cerrada, $C'$ es cerrada.
- *Lema D* (ahí mismo). Sea $C$ cerrada y $z$ genérica. Entonces $C$ sin $z$ es cerrada, en la ventana sin $z$.
- *Método de los núcleos* (ahí mismo, §3). Una propiedad que baja por las operaciones se comprueba en los casos sin operación posible.
- *Inversión* ([puente](DOMINANCIA_DE_UN_LADO.md), §3). Invertir las dos disposiciones de una transición da una transición.
- *(O1)* (Pareja alta, §1). Sea $z$ una letra fuera de $X$ y de $Y$. Entonces $X\preceq Y$ equivale a $X\cup\{z\}\preceq Y\cup\{z\}$.

## 2. La reducción

**Proposición R (reducción; a mano).** Sea $C$ cerrada, en una ventana con exactamente dos parejas en $W_c$. Aplicamos, en cualquier orden y cantidad, dos operaciones:

1. partir una pareja de $C$, en cualquiera de los dos órdenes, y borrarla de $W_{c-2}$;
2. quitar una letra genérica de las tres palabras.

Entonces la disposición final es cerrada en la ventana final.

*Prueba.* Cada paso conserva «cerrada»: el primero por el Hecho 3, el segundo por el Lema D. $\square$

*Lectura.* Si una disposición reducida tiene cadena, $C$ tiene cadena.

*Las letras de una pareja partida.* Después de partir $\{a,b\}$, la letra $a$ es suelta en $W_{c-2}$. Si además no es especial, es genérica: la operación 2 la puede quitar.

*Qué conservan las operaciones.*

- Las parejas de $W_{c-1}$ y de $W_c$ no cambian. Sus letras nunca se quitan.
- El orden de peso de las letras que quedan no cambia. Los rótulos bajan después.
- El orden de los bloques que quedan no cambia.
- (K1) y (K2) se conservan. La razón: arriba de $y$ quedan dos letras de las parejas de $W_{c-1}$, y la letra $g$. Entonces $y\le c'-4$ en la ventana final, con $c'$ su cima.
- El tipo se conserva: depende solo del orden de peso de las letras especiales.

*Esqueleto de $C$.* Partimos toda pareja de $C$, cada una en un orden a elección. Después quitamos toda letra no especial. Queda una disposición en un esqueleto. Depende de los órdenes elegidos.

**Método.** Sea una familia de pares (ventana, disposición) cerrada por las dos operaciones, con algunas parejas y letras *marcadas* que no se tocan. Si todo miembro sin operación posible tiene cadena, todo miembro tiene cadena. Sale de la Proposición R, por inducción en la cantidad de operaciones posibles.

## 3. El Teorema del esqueleto

**Teorema del esqueleto (a mano más cómputo).** Sea una ventana con (K1) y (K2). Sea $C$ una disposición cerrada de $W_{c-2}$. Entonces vale una de tres cosas.

- **(T)** La ventana es de tipo T, y $r$ está entre $p$ y $h$ en $C$.
- **(L)** La ventana es de tipo L, y $r$ y $r'$ están las dos entre $p$ y $h$ en $C$.
- **(F)** La ventana es de tipo F. Todo bloque con $u$ o con $v$ está antes que todo bloque con $x$ o con $y$, y estos están antes que el bloque de $t$. O vale lo mismo con el orden invertido.

*Prueba.* Sea $C_0$ un esqueleto de $C$. Por la Proposición R, $C_0$ es cerrada. Su ventana es un esqueleto con (K1) y (K2), del mismo tipo. La Parte 1 del control recorre todo esqueleto con (K1) y (K2) y toda disposición suya. Las cerradas son exactamente las que cumplen (T), (L) o (F). El orden de los bloques de $C_0$ es el de $C$, salvo dentro de una pareja partida. El orden de partir es libre. Entonces la condición vale con «entre» estricto: dos letras de una misma pareja de $C$ no pueden cumplirla en los dos órdenes. $\square$

**Las cifras de la Parte 1.**

| $c$ | ventanas | tipo T | tipo L | tipo F | otro tipo | cerradas |
|---|---|---|---|---|---|---|
| 7 | 12 | 0 | 0 | 2 | 10 | 16, todas del tipo F |
| 8 | 56 | 4 | 0 | 0 | 52 | 960, todas del tipo T |
| 9 | 79 | 5 | 4 | 0 | 70 | 8400 del tipo T y 3360 del tipo L |
| 10 | 35 | 0 | 5 | 0 | 30 | 33 600, todas del tipo L |

- En las 162 ventanas de otro tipo hay 1 601 040 disposiciones. Ninguna es cerrada.
- Las cerradas de los tipos T y L no tienen continuación. Las 16 del tipo F son fallas de dos pasos.
- Tipo T: es cerrada una disposición de cada tres. Tipo L: una de cada seis. Tipo F: 8 de 120 por ventana.

**Lema U (a mano más cómputo; lo aportó la revisión independiente).** Sea $W_c$ con exactamente dos parejas, $\{u,v\}$ y $\{x,y\}$, con $u<v<x<y\le c-3$. Sea $W_{c-1}$ con a lo sumo una pareja. Entonces toda disposición de $W_{c-2}$ tiene cadena. Vale con cualquier $W_{c-2}$.

*Prueba.* Sea $C$ cerrada. Partimos toda pareja de $C$ y quitamos toda letra genérica. Las operaciones conservan la hipótesis: no cambian las parejas de $W_{c-1}$ y de $W_c$, ni el orden de peso, y arriba de $y$ quedan $n$ y $g$. La Proposición R da una disposición cerrada en un caso final. Ahí $W_{c-2}$ no tiene parejas, y toda letra de 0 a $c-3$ está en una pareja de $W_{c-1}$ o de $W_c$. Entonces $6\le c\le 8$. Son 51 ventanas: 11, 25 y 15. Tienen 14 064 disposiciones. La Parte 6 del control las recorre: todas tienen cadena. $\square$

*Qué agrega.* Con palabras compatibles, la Consecuencia 6 de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7, ya descartaba las fallas de dos pasos con a lo sumo una pareja en $W_{c-1}$. Con palabras abstractas, [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §5, lo dejaba con una salvedad. El Lema U no usa (H) ni compatibilidad.

**Consecuencia 16.**

1. Sea una ventana con (K1) y (K2) que no es de tipo T, L ni F. Entonces toda disposición de $W_{c-2}$ tiene cadena. Vale con cualquier palabra $W_{c-2}$.
2. Sea $C$ una falla de dos pasos, con (H) y con exactamente dos parejas en $W_c$. Entonces la ventana es de tipo T, L o F, y $C$ cumple (T), (L) o (F).

*Prueba.* El punto 1 es el teorema. En el punto 2 la ventana cumple (K1) y (K2): lo dan la Consecuencia 12, el Teorema B y el Lema U, como en el §1. $C$ es cerrada. $\square$

*Qué agrega la Consecuencia 16.* El Teorema B deja a $W_{c-1}$ con a lo sumo dos parejas, cada una con una letra pesada. El Lema U descarta cero y una. La Consecuencia 16 deja tres formas de esas dos parejas. En las tres, la compañera de $n$ o la pareja $\{r,r'\}$ queda fijada por el peso.

*Ejemplos de ventanas sin cerradas.* $n$ emparejada con una letra que no es la especial más pesada, fuera del tipo F. $n$ suelta, con las dos letras especiales más pesadas en parejas distintas de $W_{c-1}$.

## 4. Una letra más

El método del §2 admite letras marcadas. Marcamos una.

**Proposición T⁺ (a mano más cómputo).** Sea una ventana de tipo T con (K1) y (K2). Sea $C$ cerrada. Entonces toda letra de $C$ más pesada que $r$ está entre $p$ y $h$.

*Prueba.* Sea $z$ una letra de $C$ más pesada que $r$. No es especial. Partimos toda pareja de $C$, en cualquier orden. Quitamos toda letra no especial, salvo $z$. Queda un esqueleto de tipo T con una letra agregada justo arriba de $r$. La disposición final es cerrada, por la Proposición R. La Parte 2 del control recorre esos casos: una disposición es cerrada si y solo si $r$ y $z$ están entre $p$ y $h$. $\square$

En el caso final $z=c-3$, la compañera de $n$ es $c-4$ y la ventana no es apretada. Cifras: 20 160 disposiciones y 3360 cerradas con $c=9$; 201 600 y 33 600 con $c=10$. Ninguna cerrada tiene continuación.

**Proposición F⁺ (a mano más cómputo).** Sea una ventana de tipo F con (K1) y (K2). Sea $C$ cerrada. Entonces toda letra de $C$ distinta de $u$ y de $v$ pesa más que $v$, y $t=c-3$. O sea: $u=0$, $v=1$, y $W_{c-1}$ es $\{0,c-3\},\{1,c-2\}$ o es $\{0,c-2\},\{1,c-3\}$.

*Prueba.* Las letras especiales cumplen $u<v<x<y<t$. Sea $z$ una letra no especial de $C$, con $z<v$ o con $z>t$. Partimos toda pareja y quitamos toda letra no especial, salvo $z$. Queda el esqueleto de tipo F, con $c=7$, más la letra $z$. La Parte 3 del control recorre esos casos: con $z<u$, con $u<z<v$ y con $z>t$, toda disposición tiene cadena. Contradice la Proposición R. Entonces toda letra no especial pesa más que $v$ y menos que $t$. $\square$

Es la familia $F$ de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7, con cualquier pareja $\{x,y\}$ entre $v$ y $t$. *Dato:* con $v<z<t$ hay 24 fallas entre 720 disposiciones, en cada ventana de la Parte 3.

## 5. El lema de rigidez

En esta sección $W_c$ es cualquier palabra. No pedimos (K1) ni (K2).

Sea $m=c-3$. Supongamos que $\{m,n\}$ es una pareja de $W_{c-1}$ y que $m$ es suelta en $W_{c-2}$. En un sistema de ternas la segunda hipótesis sale de la primera: dos ternas comparten a lo sumo un punto.

Sea $C\to B$. El bloque $[m\,n]$ ocupa dos lugares de $B$: $j$ y $j+1$, contando letras. Sea $i$ el lugar de $m$ en $C$. Escribimos $C_s$ y $B_s$ por los prefijos de $s$ letras, cuando existen.

**Lema de rigidez (a mano).** Vale exactamente uno de tres casos.

- **(g)** $j-1$ y $j$ son tamaños de prefijo de $C$. Entonces $i=j$ y $B_{j-1}=C_{j-1}$ como conjuntos.
- **(α)** $C$ tiene una pareja en los lugares $j$ y $j+1$. Entonces $i\ge j+2$ y $C_{j-1}\preceq B_{j-1}$.
- **(β)** $C$ tiene una pareja en los lugares $j-1$ y $j$. Entonces $i\le j-2$ y $B_{j-1}\preceq C_j\setminus\{m\}$.

*Prueba.* $m$ es la letra más pesada de $C$, y $n$ pesa más. Sea $s$ un tamaño de prefijo propio de $C$ y $V$ su servidor.

(a) *Si $s<i$:* $C_s$ no tiene a $m$. Si $V$ sirve por (ii), $V\preceq C_s\cup\{n\}$. El lado derecho tiene una sola letra mayor o igual que $m$. Si $m\in V$, también $n\in V$: son dos. Entonces $m\notin V$.

(b) *Si $s\ge i$:* $C_s$ tiene a $m$. Si $V$ sirve por (i), $C_s\preceq V$. Entonces $V$ tiene una letra mayor o igual que $m$: tiene a $m$ o a $n$, y por lo tanto a las dos.

$B$ tiene prefijos de $j-1$ y de $j+1$ letras, y ninguno de $j$.

*Si $j-1$ es tamaño de prefijo de $C$.* El servidor de $C_{j-1}$ tiene $j-1$ o $j$ letras: es $B_{j-1}$, por (i). $B_{j-1}$ no tiene a $m$. Por (b), $j-1<i$. Además $C_{j-1}\preceq B_{j-1}$.

*Si $j$ es tamaño de prefijo de $C$.* El servidor de $C_j$ tiene $j$ o $j+1$ letras: es $B_{j+1}$, por (ii). $B_{j+1}$ tiene a $m$. Por (a), $j\ge i$. Además $B_{j+1}\preceq C_j\cup\{n\}$. Quitamos $n$ y $m$ de los dos lados, por (O1): $B_{j-1}\preceq C_j\setminus\{m\}$.

Con el prefijo vacío y con la disposición entera las dos conclusiones valen solas.

*Caso (g).* Valen las dos: $i=j$, y $C_{j-1}\preceq B_{j-1}\preceq C_j\setminus\{m\}=C_{j-1}$. El orden de Gale es antisimétrico: $B_{j-1}=C_{j-1}$.

*Los otros casos.* Un bloque tiene a lo sumo dos letras. Entonces falta a lo sumo uno de los dos tamaños. Si falta $j$, $C$ tiene una pareja en los lugares $j$ y $j+1$. Vale $j-1<i$, y $m$ no está en esa pareja: $i\ge j+2$. Si falta $j-1$, $C$ tiene una pareja en los lugares $j-1$ y $j$. Vale $j\ge i$, y $m$ no está en esa pareja: $i\le j-2$. $\square$

La Parte 4 del control comprueba el lema en 40 630 534 transiciones, con $c$ de 5 a 9.

**Corolario G1.** En el caso (g), las letras anteriores a $m$ en $C$ son las anteriores a $[m\,n]$ en $B$. Sea $\{p,h\}$ otra pareja de $W_{c-1}$. Su bloque está entero antes o entero después de $[m\,n]$. Entonces $p$ y $h$ están del mismo lado de $m$ en $C$.

**Corolario G2.** Sea $\{p,h\}$ otra pareja de $W_{c-1}$, con $m$ entre $p$ y $h$ en $C$. Entonces toda continuación de $C$ es del caso (α) o del (β). Si $C$ no tiene parejas, $C$ no tiene continuación.

*Lectura.* El Corolario G2 explica las cerradas del tipo T en la tabla del §3. En el caso (α) decimos que la pareja de $C$ es la *anfitriona* de $[m\,n]$. Está antes de $m$. En el caso (β) está después. La inversión cambia (α) por (β).

## 6. El Teorema de la anfitriona

En esta sección la ventana es apretada, con (K1) y (K2). $W_{c-1}$ tiene las parejas $\{p,h\}$ y $\{m,n\}$, con $m=c-3$. Suponemos que $m$ es suelta en $W_{c-2}$.

Sea $C$ con $m$ entre $p$ y $h$. Llamamos $e'$ a la letra de $\{p,h\}$ anterior a $m$, y $e$ a la posterior.

**Teorema de la anfitriona (a mano más cómputo).** Supongamos una de dos cosas.

- **(Hα)** $C$ tiene una pareja anterior a $m$ cuyo bloque es el de $e'$ o es anterior al de $e'$.
- **(Hβ)** $C$ tiene una pareja posterior a $m$ cuyo bloque es el de $e$ o es posterior al de $e$.

Entonces $C$ tiene cadena.

*Prueba.* Usamos el método del §2. Marcamos una pareja $\{a,b\}$ que cumple la hipótesis. Partimos toda otra pareja, en cualquier orden. Quitamos toda letra genérica. Las operaciones no mueven los bloques de $a$, $b$, $p$, $h$ y $m$: la hipótesis se conserva. $m$ sigue suelta abajo y la ventana sigue apretada. Queda un caso final: $W_{c-2}$ tiene la sola pareja $\{a,b\}$, y toda letra de 0 a $c-4$ es especial o es de $\{a,b\}$. Entonces $8\le c\le 11$. La Parte 5 del control recorre todo caso final y toda disposición suya con (Hα) o con (Hβ). Todas tienen cadena. $\square$

**Las cifras de la Parte 5.** Cuenta solo las disposiciones con $m$ entre $p$ y $h$.

| $c$ | ventanas | con (Hα) o (Hβ) | sin ellas, con cadena | sin ellas, sin continuación |
|---|---|---|---|---|
| 8 | 40 | 1200 | 108 | 132 |
| 9 | 195 | 33 360 | 7140 | 5100 |
| 10 | 294 | 305 760 | 125 520 | 62 640 |
| 11 | 140 | 940 800 | 680 736 | 260 064 |

Ninguna disposición de la tabla es una falla de dos pasos.

*Dato de la revisión.* La hipótesis «$m$ suelta» no se usa en esta sección: la prueba parte también la pareja de $m$. El revisor comprobó el teorema con $m$ emparejada abajo, con $c$ de 8 a 10. El §5 sí la usa.

**Consecuencia 17 (forma de una cerrada apretada).** Sea una ventana apretada con (K1) y (K2), con $m$ suelta en $W_{c-2}$. Sea $C$ cerrada. Entonces:

1. $m$ está entre $p$ y $h$;
2. $p$ y $h$ son sueltas en $C$;
3. toda pareja de $C$ está entre $p$ y $h$.

*Prueba.* El punto 1 es el Teorema del esqueleto. Si $e'$ está en una pareja de $C$, esa pareja es anterior a $m$ y cumple (Hα). Lo mismo con $e$ y (Hβ). Eso da el punto 2. Sea $Q$ una pareja de $C$ anterior a $m$. No cumple (Hα): su bloque es posterior al de $e'$. Sea $Q$ posterior a $m$. No cumple (Hβ): su bloque es anterior al de $e$. Eso da el punto 3. $\square$

## 7. Lo que queda

**La Pregunta W.** Es de [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md), §5. Sea un sistema de ternas y sea $W_c$ con exactamente dos parejas. ¿Toda falla de dos pasos tiene a lo sumo una pareja en $W_{c-2}$? Esta nota no la responde. La parte en tres casos, por la Consecuencia 16: tipo T, tipo L y tipo F.

**Pregunta T2 (ventana apretada).** Sea una ventana apretada con (K1) y (K2). ¿Toda $C$ con continuación tiene cadena? Un sí dice: una ventana apretada no tiene fallas de dos pasos.

- *Qué se sabe.* La Parte 5 no halla fallas con una pareja abajo en los casos finales. La Consecuencia 17 deja un solo caso: $m$ entre $p$ y $h$, las dos sueltas en $C$, y toda pareja de $C$ entre ellas.
- *Datos del revisor.* Con $c\le 10$ y toda $W_{c-2}$, ninguna ventana apretada con (K1) y (K2) tiene fallas de dos pasos. Con $c=11$ vale con $m$ suelta en $W_9$.
- *Dato de exploración, fuera del control.* Con $c\le 9$, toda continuación muerta hallada en una ventana apretada tiene a $[m\,n]$ antes de $[p\,h]$ en el caso (α), y después en el (β). El revisor lo confirmó.
- *Respuesta, posterior a esta nota.* Sí, con $m$ suelta en $W_{c-2}$. La prueba está en [La ventana apretada](VENTANA_APRETADA.md). Usa el Lema de rigidez, el Teorema de la anfitriona y cuatro patrones más.

**Los tipos L y F con parejas abajo.** No hay resultados nuevos. Las fallas conocidas con cero o una pareja abajo viven ahí. Ejemplo de la nota anterior, de tipo L: $W_9=\{0,4\},\{5,6\}$, $W_{10}=\{0,1\},\{2,3\}$, $C=0\;2\;5\;6\;3\;4\;1\;7$.

**Límites.**

- *El Teorema del esqueleto da una condición necesaria.* Una $C$ con (T), (L) o (F) puede tener cadena. La tabla del §6 da 431 280 casos con (T) y con cadena, con $c=10$.
- *La recíproca del método no vale.* Una $C$ con cadena puede tener un esqueleto cerrado.
- *El tipo L no tiene su Proposición L⁺.* Dato de exploración con un esqueleto de $c=9$: una letra agregada arriba de $r'$ puede quedar fuera del tramo entre $p$ y $h$ en una cerrada.
- *Las hipótesis (Hα) y (Hβ) no cubren todo.* Hay disposiciones sin ellas y con cadena: la tabla del §6.

## 8. Controles

- [control_criterio_esqueleto.py](control_criterio_esqueleto.py): `python3 -B control_criterio_esqueleto.py parte [argumentos]`. Importa [control_dos_parejas_medio.py](control_dos_parejas_medio.py): usa su orden de Gale, su definición literal de servir y su búsqueda de continuaciones. Pide Python 3.10 o posterior. [Registro](control_criterio_esqueleto.log).
  - *Parte 1* (`1 10`). Todo esqueleto con (K1) y (K2), con $c$ de 7 a 10. Compara cada disposición con (T), (L) y (F). Dos minutos y medio.
  - *Parte 2* (`2 8` y `2 9`). Tipo T con una letra arriba de $r$. El argumento es el $c$ del esqueleto: la ventana tiene una letra más, con $c=9$ y $c=10$. Un minuto.
  - *Parte 3* (`3`). Tipo F con una letra de cada rango. Segundos.
  - *Parte 4* (`4 9`). Lema de rigidez con $c$ de 5 a 9, con todo emparejamiento en $W_{c-2}$ y en $W_{c-1}$. Tres minutos.
  - *Parte 5* (`5 c`, con $c$ de 8 a 11). Casos finales del Teorema de la anfitriona. Con $c=11$ va en cuatro procesos: `5 11 r 4`, con `r` de 0 a 3. Tarda 47 minutos de procesador.
  - *Parte 6* (`6`). Casos finales del Lema U. Segundos.

Toda corrida termina con `TODO BIEN`.

## 9. Revisión

Otra instancia de Claude Fable 5.2 revisó la nota el 22 de diciembre de 2026. No leyó el control ni su registro. Escribió sus programas desde el texto. Ningún humano revisó la nota.

El informe completo está en [REVISION_CRITERIO_DEL_ESQUELETO.md](REVISION_CRITERIO_DEL_ESQUELETO.md). Sus programas y registros están en [revision_criterio_esqueleto/](revision_criterio_esqueleto/).

**Veredicto.** Ningún enunciado del cuerpo es falso. Son correctos: la Proposición R, el Teorema del esqueleto, el punto 1 de la Consecuencia 16, las Proposiciones T⁺ y F⁺, el Lema de rigidez, los Corolarios G1 y G2, el Teorema de la anfitriona y la Consecuencia 17. El punto 2 de la Consecuencia 16 era correcto con una corrección: el hallazgo 1.

**Qué revisó a mano.** La Proposición R y la lista de lo que conservan las operaciones. La reducción al esqueleto, la cota de $c$ y el paso al «entre» estricto. Los casos finales de T⁺ y de F⁺. Cada línea del Lema de rigidez, con sus bordes: $j=1$, $j=c-2$, el prefijo vacío y la disposición entera. La familia del Teorema de la anfitriona y la Consecuencia 17. La exclusión de los tres tipos.

**Qué corrió.** Programas propios en C++ y en Python, cruzados con fuerza bruta. Usó 34 minutos de procesador.

- Repitió toda cifra de las tablas de los §3 y §6, y las cifras de los §4 y §5.
- Fuera de los casos finales recorrió toda ventana con (K1) y (K2) y toda $W_{c-2}$, con $c$ de 7 a 10. Con $c=10$ son 2 220 948 ventanas y 1 120 822 920 disposiciones. Con $c=11$ recorrió toda ventana apretada con $m$ suelta y una pareja o más abajo, y una muestra del 2 % de las ventanas de tipo T, L y F. No halló violaciones del Teorema del esqueleto, de T⁺, de F⁺, del Teorema de la anfitriona ni de la Consecuencia 17.
- Probó la Proposición R de forma directa hasta $c=9$: aplicó cada operación a cada cerrada.

**Hallazgos y correcciones.**

1. *Media.* (K2) no salía del Teorema B: ese teorema da «a lo sumo dos parejas». El revisor aportó el Lema U y sus 51 casos finales. Ahora está en el §3, con la Parte 6 del control. El §1 y la Consecuencia 16 lo citan.
2. *Menor.* El Resumen omitía «$c-3$ suelta en $W_{c-2}$» en el Lema de rigidez. Sin ella el lema falla. Ejemplo del revisor, con $c=5$: $W_3=\{0,2\}$, $W_4=\{2,3\}$, $C=[0\,2]\;1$, $B=[2\,3]\;0\;1$.
3. *Menor.* El Resumen de la Consecuencia 16 omitía «con exactamente dos parejas en $W_c$».
4. *Menor.* La Pregunta W estaba sin sus dos hipótesis.
5. *Menor.* La tabla del §6 no tenía la fila de $c=11$. El revisor la calculó aparte: coincide.
6. *Menor.* La hipótesis «$m$ suelta» sobra en el §6. Ahora lo dice una nota.
7. *Menor.* Dos cifras de exploración del §7 no se podían repetir. Las quitamos.
8. *Menor.* El Resumen decía «fija el orden»: es «restringe». El Teorema de la anfitriona usaba $e'$ y $e$ sin definirlas.
9. *Menor.* El §8 no decía qué es el argumento de la Parte 2.
10. *Menor.* El §7 contaba 125 520 disposiciones con (T) y con cadena. Son 431 280.

Los diez están corregidos en el texto.

**Datos del revisor que la nota usa.** El Lema U: la Parte 6 del control repite sus cifras. La nota sobre «$m$ suelta» en el §6. La confirmación del dato de las continuaciones muertas del §7. Nadie revisó sus argumentos a mano.

**Datos del revisor, fuera del cuerpo.** Valen para toda ventana con (K1) y (K2) y toda $W_{c-2}$, con $c\le 10$.

- Ninguna ventana de tipo T tiene fallas de dos pasos. Con $c=10$ hay 2 179 332 cerradas de tipo T: ninguna tiene continuación.
- Toda cerrada de tipo F es una falla de dos pasos.
- En el tipo L con $c=10$ hay 235 088 cerradas y 144 fallas.
- En las ventanas de otro tipo con $c=10$ hay 1 004 769 360 disposiciones. Ninguna es cerrada.

**Qué no revisó.** El control del autor y su registro. Las pruebas de los resultados citados: el Lema D, el Lema H, la Consecuencia 12, el Teorema B y la inversión. Las ventanas de tipo T no apretadas, L y F con $c=11$, salvo la muestra.
