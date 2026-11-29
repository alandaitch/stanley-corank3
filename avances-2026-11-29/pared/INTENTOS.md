# Intentos y caminos descartados

Fecha: 29 de noviembre de 2026. La notación es la de `RESULTADO.md`.
Cada intento dice qué se probó, qué pasó y qué se aprendió.

## 1. D′ sin cambios contra la pared de abajo

Idea: usar la pila de D′ de $Q$ y anidar su primer piso en $\pi_p$.
Resultado: falso en general. Toda pila con pared tiene masa final $\le\ell^*$ (lema 2.3).
D′ termina en la recta más larga de $Q$. Si es un rayo más largo que toda exterior, no hay arreglo posible.
Lección: en la pared de abajo la recta final no puede ser un rayo largo. En la pared lateral sí.

## 2. Pila real por rayos

Idea: borrar los puntos del rayo 1, después los del rayo 2, y así. Cada fila es el piso real de un punto.
Resultado: los conteos son correctos pero la regla de apoyo falla.
Ejemplo: $\mathrm{PG}(2,3)$. Filas reales $(3,3,3)$, $(2,2,2)$ y $(1,1,1)$. La fila $(2,2,2)$ no se apoya en $(3,3,3)$.
Lección: hace falta comercio virtual de tramos entre bloques.

## 3. Un triángulo real por exterior

Idea: cada exterior de $\ell$ puntos ocupa un triángulo con filas $\ell-1,\dots,2$. Es autosuficiente.
Resultado: no siempre caben. En $\mathrm{PG}(2,3)$ caben 8 triángulos de los 9 (cuenta por filas).
Lección: el empaquetamiento es casi exacto. Los tramos de una recta deben repartirse.

## 4. Inducción agregando un punto a un rayo

Idea: quitar un punto $x$ del último rayo. La solución de $N\setminus x$ gana una columna a la izquierda.
Resultado: cada fila alarga su primer tramo o suma una unidad. Las rectas por $x$ piden primeros tramos de anchos $1,\dots,\lambda-1$.
La hipótesis inductiva debería fijar el histograma de los primeros tramos. No encontré una forma estable.
Lección: la información útil está en la primera columna. No avancé más.

## 5. Inducción sobre el último rayo con demanda real

Idea: lema S con $A$ = todos los rayos menos el último. La torre $t$ recibe un tramo de ancho $|L|-1$ por cada exterior que corta al rayo.
Resultado: falso. El rectángulo no siempre aloja su demanda real.
Ejemplo: rayos $(1,1,1,1,3)$ con seis exteriores de tres puntos. La torre $3\times4$ debería alojar seis dominós. Caben cuatro.
Lección: el corte $A\mid B$ debe dejar en $B$ sólo rayos anchos. La demanda de $B$ debe ser virtual.

## 6. Baldosas en planos chicos

Idea: partir $E$ en rectángulos y marcar fila de arriba y columna derecha (teorema R).
Resultado: sirve en el plano de Fano, en $\mathrm{AG}(2,3)$ y en $\mathrm{PG}(2,4)$.
La búsqueda de grillas por bloque no halla nada en $\mathrm{PG}(2,3)$ ni en $\mathrm{AG}(2,4)$.
En $\mathrm{PG}(2,3)$ cada corte vertical de un bloque cambia el contenido en $4[3]-2[4]$. Desde $-6[3]+12[4]$ nunca se llega a $9[4]$.
Con rayos unitarios las baldosas sólo dan rectas de dos puntos. Allí hace falta un triángulo.
Lección: las baldosas dan pilas con pared genuinas, pero la familia es chica.

## 7. Cintas puras: falla por una fila

Idea: cada franja lleva rectas enteras (teorema C).
Resultado: falla en el plano afín de orden 4 más dos puntos del infinito, $p$ afín. Rayos $(3,3,3,4,4)$.
Las cintas piden 15 filas de ancho 4 y 18 de ancho 3. Las torres dan 16 y 17.
El teorema HT sí cubre ese caso. El teorema 10.1′ también.
Lección: las cintas necesitan que los anchos encajen. Una fila $(3,1)$ dentro de una franja de ancho 4 arregla la cuenta.

## 8. Ranuras escalonadas: falla por una suma de alturas

Perfil numérico: rayos $(5,5,5,5,5)$, 22 exteriores de 5 puntos y 5 de 4.
El criterio HT pide alturas con suma entre 22 y 24. Las alturas son 5, 10, 15 y 20. No hay tal suma.
Las franjas con filas $(4,1)$ y $(3,2)$ en cualquier proporción sí resuelven (teorema TX′ de `UPP2`).
Lección: el criterio de torres completo es el de franjas con corte deslizante. HT es la parte con cota cerrada.
No sé si el perfil es geométrico.

## 9. Tablero interior, variante 2: la desigualdad (1)

Idea: probar (1) del lema 1 de `INF` para el triángulo interior con un conteo de rectas.
Resultado: el conteo da $\sum(|L|-1)\le k'+\binom B2-P+B-1$. $P$ cuenta pares de rectas que no se cortan fuera de $L_0\cup\rho_t$.
Falta un término $B$. No hay prueba. En la variante 1 el conteo sí cierra (lema 4.2).
Lección: la variante 2 queda con hipótesis numérica. En los espacios medidos vale casi siempre.

## 10. Un solo rayo largo con torres

Idea: poner todos los tramos anchos en la torre del rayo mayor.
Resultado: no alcanza. Las celdas de las torres angostas quedarían como unidades. Son demasiadas si hay muchos rayos cortos.
Lección: los rayos cortos piden D′. El lema S separa ambos regímenes.

## 11. Funciones reales de distancia

Idea: usar $f(u,v)$ = cantidad de puntos de la recta $uv$ entre $u$ y $v$. Tiene el histograma correcto.
Resultado: no es una distancia a marcas. Falla $f(x)\le f(x+e_i)+1$: dos rectas vecinas no se parecen.
Lección: ninguna función real sirve sin comercio virtual.

## 12. Esquema de cinta transportadora

Idea: toda la fila se corre una columna por fila. Los tramos entran por la derecha y salen por la izquierda.
Resultado: es válido dentro de un bloque. Al cambiar de bloque pide un extremo en una diagonal fija.
Un tramo de ancho $w$ aparece $g-w+1$ veces entero y dos veces cada ancho menor. El contenido es $(g-w+1)[w+1]-(g-w-1)[w]$.
Lección: de aquí salieron las franjas con corte deslizante. Como esquema global no da conteos exactos.

## 13. Tablero interior más techos de torres (no terminado)

Idea: D′ en el triángulo interior y franjas colgadas en los techos de las torres.
Las celdas de $E$ fuera del triángulo forman un trapecio en el techo de cada torre.
Una franja de techo que empieza en la columna $c_0$ de la torre $j$ tiene altura $c_0+g_t-g_j$. Debajo queda un triángulo de unidades.
Estado: la regla de apoyo en la diagonal vale (lo revisé a mano). No lo programé ni lo probé entero.
Límite visto en el caso de 41 puntos: los techos deberían llenarse al 95 %. Las franjas rectas no llegan.
Lección: en los casos exactos también los techos piden conteos exactos.

## 14. Lema S con demanda real en una sola torre

Idea: en el caso de 41 puntos, dejar en $B$ un solo rayo de 7 puntos.
Resultado: la exterior de 9 puntos corta los tres rayos de 7. Siempre queda un tramo de ancho 8 en una torre de ancho 7.
Con $B$ = dos rayos de 7, el programa entero no decidió en 120 s. Con $B$ = tres rayos de 7 dio certificado.
Lección: el tramo ancho debe cruzar dos torres. Hace falta la franja con caída (puente).

## 15. Teorema de las exteriores de cuatro puntos sin hipótesis de capacidad

Idea: quitar la hipótesis $c_4\le\sum\lfloor g_j/3\rfloor h_j$ del teorema Q.
Resultado: con muchas exteriores de cuatro puntos sobre rayos de dos puntos, los triples no caben en casillas.
Habría que usar triples con su dominó encima, fuera de las torres. La cuenta de paridad se complica.
Para cuatro rayos la hipótesis vale siempre (corolario Q4). El caso general quedó sin probar.

## 16. Evaluar el teorema M sólo con cortes por tamaño

Idea: probar el teorema M sólo con cortes por tamaño. $A$ = los $s$ rayos menores y $B$ en orden creciente.
Resultado: subestima. El criterio HT depende del orden de los rayos de $B$.
En las cazas de la sección 10 de `RESULTADO.md` dejó 284 pares afuera. Con todos los cortes y órdenes al azar quedó uno.
Con tres rayos enteros en un plano, pocos órdenes sirven. Al azar sirvió uno de cada 10 a 25.
Lección: evaluar HT con varios órdenes. Falta un criterio cerrado que elija el orden.

## 17. Teorema M en el espacio de 758 puntos de `RAY`

Idea: $A$ = los 17 rayos unitarios, por D′. $B$ = los 20 rayos de 37 puntos, por HT.
Resultado: sin decidir. El criterio HT relajado es factible. El programa entero no halló solución en 420 s.
El tablero es exacto: la demanda suma el área. Las bases deben repartir anchos de 2 a 20 casi sin desperdicio.
El corolario 27 de `RAY` cubre ese espacio. No seguí.

## 18. Una desigualdad que una los dos juegos de criterios

Idea: probar una implicación. Fallar los criterios de este informe daría un criterio de `RAY`, o al revés.
Resultado: falso en las dos direcciones. El par de seis rectas en $\mathrm{PG}(2,8)$ falla todo.
La construcción de seis rectas no da una familia: con $q\ne8$ vale un criterio de `RAY`.
Lección: los criterios cerrados no alcanzan. Los dos pares que resisten piden tres torres iguales con conteo exacto.
