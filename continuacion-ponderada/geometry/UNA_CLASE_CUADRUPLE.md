# Una clase de multiplicidad cuatro

**Teorema.** Sea una matroide de rango tres.
Una clase tiene multiplicidad cuatro y todas las demás tienen multiplicidad uno.
El vector $h$ de su dual es una O-sucesión pura.
La conclusión se mantiene al escalar todas las multiplicidades por el mismo entero positivo.

Usamos la notación de [la reducción general](UN_PESO_Y_MUCHOS_PUNTOS.md), con $a=4$.
Si $e≤W+1$ utilizamos la pared por grados.
Si la tercera cardinalidad de los rayos es hasta dos, vale su criterio previo.
Esto incluye $J≥k$, pues ambas mayores comparten $p$ y dejan hasta dos puntos fuera.
En adelante $J<k$ y $e≥W+2$.
Si hay hasta dos exteriores de tamaño al menos cuatro, sirven los triángulos consecutivos.
Podemos por tanto suponer al menos tres rectas de ese tamaño.

## Vida, sin restricción sobre $k$

Sólo requieren prueba adicional los niveles $i=2,3$.
Las demás vidas están justificadas en la reducción general.
Usamos sus símbolos $δ,S,q,t$; en ambos niveles $δ≥3$.
Si $S≤δ+(i+1)\binomδ2$, sirve la vida ordinaria.
Supongamos lo contrario y que ocurrieron $δ$ rondas submáximas sin pagar toda la demanda.

Si la principal contiene $p$, la demostración general da $k≤\binomδ2+4$.
También $k>(i+1)δ+i\binomδ2$; ambas son incompatibles.
Si la principal evita $p$, la cuenta de filas da $k+i-1≥(i+1)δ$.
Así $k-δ-3>0$.
Si $t≥2$, la desigualdad (E) del informe general produce
$$i\binomδ2+(i-1)δ+5≤8.$$
Es imposible para $δ≥3$.
Con $t=1$, sus desigualdades (C) y (D) producen
$$(i-1)\binom{δ+1}2+iδ+7-2i≤12.$$
El miembro izquierdo ya alcanza 15 en $i=2,δ=3$.
Crece con ambos argumentos desde allí. Así terminan las vidas.

## Cuando el presupuesto se deduce directamente

La cota de pares del informe general da $e≥(J-2)^2$ para $J≥3$.
Además $e≥k+J$. Para $J≥12$ consideremos
$$2e+J-1-\sqrt e-3\binom J2.$$
Es creciente con $e≥(J-2)^2$.
En el mínimo vale $(J^2-13J+18)/2$, positivo para $J≥12$.
De aquí $3e≥k+1+\sqrt e+3\binom J2$.
Según (A), alcanza el presupuesto incluso antes de descontar las reservas iniciales.

## Enumeración entera para $J≤11$

Describimos los intervalos completos del [verificador](presupuesto_cuatro.cpp).
Incluimos perfiles numéricos que pueden carecer de realización.
Cada espacio genuino restante está representado.

En cada $J=1,\ldots,11$ recorremos $(J-2)^2≤e≤2J^2+10$ cuando $J≥3$.
Para $J<3$ empezamos en cero.
Todo posible déficit tiene $e<2\binom J2$, dado $k≤e-J$ y $T≤k/2$.
Así el techo utilizado sobra.
Recorremos $J+1≤k≤e-J$ y
$$J+2≤K≤e-k+2,\qquad W=k+K-4.$$
El techo de $K$ proviene de $e≥W+2$.
Sea $U=\min(\lfloor k/2\rfloor,\lfloor(k+1+\lfloor\sqrt e\rfloor)/3\rfloor)$.
Basta conservar casos con $D=U+\binom J2-e>0$.
Sea $z$ el mayor índice $0≤z≤J$ para el cual $\binom z2<D$.
Un fallo de (B) sólo es posible si $q≥J-z$.
Por eso exigimos $R_{J-z}≥k$. En los casos considerados el índice es positivo.

Ordenemos las cardinalidades de los rayos como $A≥B≥g≥\cdots$.
Recorremos todas las particiones de $W$ con $A≤K-4$ y $g≥3$.
Separamos $A,B,g$ para eliminar anticipadamente familias completas.
Son necesarias $AB≤e$ y a lo sumo una masa de rayo superior a $J+2$.
Se cuentan las dos mayores masas, exigiendo exactamente $K,J+2$ al finalizar.
Sea $H$ la longitud exterior máxima. Se enumeran $2≤H≤\min(K,\#\mathrm{rayos})$.
Exigimos $e≥(A-1)(H-1)+1$, contando pares entre el rayo mayor y una exterior máxima.

Usamos dos criterios de pared ya probados. [Rectas exteriores](RECTAS_QUE_EVITAN_EL_CENTRO.md)
Cada punto del primer rayo mira al menos $B$ exteriores.
Los demás miran al menos $A$.
Por el corolario por grados, ya sirve su pared si
$$AB+A(W-A)-Wg≥(e-W-1)(g-1).$$
Denotemos por $K_Q=\max(A,H)$ el máximo del núcleo simple.
Por la primera cadena, también queda cubierto el caso
$$\sum_{L\text{ ext.}}(|L|-g+1)^+
 +\sum_{u}(g_u-g+1)^+-(K_Q-g+1)^+≥W-K_Q.$$
Por tanto sólo se enumeran los perfiles exteriores con desigualdad estrictamente contraria.
En esas sumas sólo interesan rectas desde el tamaño tres, pues $g≥3$.

Restan histogramas enteros de $e$ longitudes entre dos y $H$.
Reservamos una copia de $H$.
Si $H=K>J+2$, las demás tienen tamaño hasta $J+2$.
Sus números de parejas deben satisfacer exactamente
$$\sum_{L\text{ ext.}}\binom{|L|}{2}=\binom W2-\sum_u\binom{g_u}{2}.$$
También $\sum_L |L|≥AB+A(W-A)$ por el mismo conteo de grados.
El valor firmado requerido, para $b=J-z$, se calcula mediante
$$R_b=\sum_L (|L|-b-1)^+ +\sum_u(g_u+3-b)^+
       -(K-b-1)^+ -(\#\mathrm{rayos}-1)(3-b)^+.$$
La suma sobre $L$ recorre sólo las exteriores, incluida la principal cuando corresponda.

El programa decide sucesivamente las cantidades de cada longitud, desde la mayor hasta dos.
En cada nodo limita las parejas y las tres sumas anteriores por los valores extremos restantes.
Con una sola longitud posible revisa exactamente los totales.
Cuando se verifica alguna pared o presupuesto conocido, puede terminar esa rama.
Para los perfiles completos restantes, ejecuta la asignación D″ sobre sus filas explícitas.
Comprueba la existencia de capacidades y el orden de cada cadena.
Cada necesidad termina pagada por construcción.

Quedaron 18 perfiles completos tras las podas y los 18 admitieron cadenas.
Trece tenían $J=7,e=25,k=18,K=9,H=7,W=23$.
Los cinco adicionales tenían $H≤6$.
El [registro](presupuesto_cuatro.log) da cada partición de rayos y cada multiconjunto exterior.
La conversión firmada de cadenas entrega el ideal puro para cualquier realización del perfil.
Así se cubre toda la enumeración finita. $\square$

**Reproducción.** Compilar `presupuesto_cuatro.cpp` con C++17, sin definir `NDEBUG`.
Las aserciones comprueban las capacidades en los perfiles finales.

El [control por subconjuntos](una_clase_moderada.py) reconstruyó 149 polinomios pequeños con una clase cuádruple.
Fueron 7.527.334 monomios comprobados. [Registro](una_clase_moderada.log)

La [enumeración independiente](../local/rev_cuatro_entero.cpp) procesó 628.724 configuraciones de rayos y recta máxima.
Sus 18 histogramas completos funcionaron. [Registro independiente](../local/rev_cuatro_entero.log)
