# Revisión de las dos colas y las parejas de recuperación

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Dos colas](DOS_COLAS.md), con los resultados previos de [Dos prefijos](PREFIJOS_DOBLES.md) y [Torres por corridas](TORRE_POR_CORRIDAS.md).
En el dominio nuevo $2\le b<s$, hay dos cadenas, la primera con $b$ etiquetas iguales a $k$.
Las etiquetas por encima de $b$ son las de las dos colas.
El rayo de tamaño máximo $A$ elegido en $p$ solo se excluye de las demandas de $Q$ cuando es la recta final.

### Filas de las dos colas

El límite $U_j(P)\le k-j$ cuando hay demanda se deduce del tamaño de $P$ si $A=K$.
Cuando $A<K$, al menos $K-1$ grupos de $P$ distintos del apartado encuentran $L_0$.
Descontar $j$ del grupo que cumple $h>j$ y uno de los otros $K-2$ basta, pues $A\ge2$.

En la prueba por umbrales se usa que ambas colas son estrictamente decrecientes.
En el rango $x\le k-b$ el extremo $x=k-b$ admite exactamente el límite superior de pedidos.
Al disminuir $x$ la capacidad crece de uno en uno y la cota sobre la segunda cola crece a lo sumo en uno.
Para $x>k-b$, si dos pedidos de la primera cola alcanzaran $x$ entonces el segundo de ellos forzaría por incidencias al menos $2b+5$ rectas de su nivel.
El valor de $D_{b+1}$ superaría $k$.
Así cabe el único pedido posible además de los auxiliares.
Elegir en cada paso una fila mínima suficiente preserva la asignación restante por intercambio.

Sobre los enteros positivos, la primera cola se puede servir exactamente y los pedidos de la segunda se pueden enviar a los enteros de los mismos índices en la lista libre.
El coste de esa asignación es a lo sumo $XZ$.
El algoritmo de mínimos suficientes tampoco lo supera.
Al truncar en $k$ son las elecciones del algoritmo voraz las que se conservan, por la factibilidad ya probada.
El número de pedidos que espera antes del largo $j$ aumenta en $r_j-1$ al pasar al siguiente largo, sin bajar de cero.
La suma de las esperas da $C$ y cada espera positiva requiere una posición usada inmediatamente antes.

### Rebaja y pagos

El límite de $W+C$ se obtiene usando $X,Z\le J-b$ por monotonía.
La desigualdad $E-J^2-\sqrt E\ge J$ vale ya en $E=(J+1)^2+1$.
La estimación por el cuadrado terminado y el redondeo de $\delta$ dan $2\delta\le 2B/5$.
En la otra cota, con $a=J-b$, usar $a^2-a\sqrt{b+1}\ge-(b+1)/4$ deja $(3b-5)/4>0$ tras sustituir la cota de la raíz.
Así se recuperan suficientes parejas incluso si hay que perder una unidad por cada piso marcado.

Al descontar $k$ y la rebaja del primer nivel las diferencias siguen estrictamente positivas.
Cuando una oferta exacta de la primera ronda agota un nivel, todas las posteriores son mayores que sus propios restos.
La última oferta exigida por la segunda cadena enlaza con su cola por (2) y (3).
En la cuenta de vida del nivel dos, la sustitución de $3(v-1)/5$ en el polinomio indicado da $(v^2+28v+21)/25$.
Los pagos posteriores no agotan la diferencia, incluyendo la pérdida adicional de una unidad en la primera ronda exacta.
Los otros niveles conservan la estimación de Dos prefijos.

En (8) se puede usar la mayor recta que contribuye a $D$ aun cuando $X=0$ porque $D_b\ge k$.
Con $Z>0$ la otra recta es un rayo de $P$ y es distinta.
La pérdida de dos puntos por $L_0$ y uno por el cruce externo da $k\ge2b+X+Z+1$.
De aquí se obtiene la ausencia de copias libres de $k$ en la ronda hipotética fallida.
Cada cobro unitario de la primera fila requiere un pago inferior a $k$, y los pagos de esos pasos suman al menos los primeros $l$ impares.
Esto justifica $T$.
Las demás pérdidas usan las reservas, con $b$ cargos como máximo por cada reserva de cola y $b-\ell$ por la ordinaria número $\ell$.
La demanda pendiente sería a lo sumo $p'$, imposible al ponderar doble el primer nivel activo.

### Parejas y paredes

Cuando las dos colas pierden simultáneamente, la disminución del primer bloque deja una unidad junto a él.
La última pérdida está en el extremo contrario.
Con una pérdida de cola no se requiere aumentar la corrida marcada.
Sin pérdidas de cola se permite disminuirla en uno.
La adyacencia se conserva en todos los casos.
Cada corte eliminado por una pareja tenía vecinos a distancia uno a ambos lados, salvo extremos del piso.
Los cortes interiores vecinos se conservan.
Una posición terminal del piso actual no puede ser corte propio del piso siguiente.
Por tanto se conserva la ventana aun cuando el piso siguiente también esté modificado.

En $q$ vale la prueba de la torre con $D$ en vez de $R$ y condición (1).
En $p$, las fichas de la cola no requieren corridas completas.
Las salidas siguientes tienen holguras $V_j$ con $V_j-V_{j+1}\ge j-1$, incluso tras descontar $\delta$.
La desigualdad para el techo cubre todas las actualizaciones anteriores de la torre.
Los pagos regulares finales permiten descensos completos.
Ninguna pareja modifica la posición de un extremo de valor al menos dos.
El pegado conserva las esquinas deficientes.

## 2. Control independiente

Preparé el [programa](revision_dos_colas/control.py) y su [registro](revision_dos_colas/control.log) antes de leer el programa del autor.
Reutilicé únicamente las geometrías y la extracción de perfiles de [mi verificación de Dos prefijos](revision_prefijos_dobles/control.py).
Para las colas conté por separado cada intervalo real entre el pedido y su asignación.
En todos los pisos mantuve la identidad de cada bloque, localicé la corrida contigua, fusioné las parejas y verifiqué las ventanas, los histogramas y las dos torres, incluidas todas las esquinas deficientes.

Resultaron 2.019 ensayos en restricciones de planos proyectivos sobre cuerpos primos de órdenes 5, 7, 11 y 13.
En 287 hubo espera y en 1.346 el lado de $p$ quedaba fuera del criterio de Torres por corridas.
Los tres perfiles sintéticos siguientes usan dos secundarias de tamaño $K$, otras $q$ de tamaño $b+2$ y las demás parejas hasta completar $E=(K-1)^2+1$.
Se usan los datos numéricos sin afirmar realizabilidad.

| $K$ | $k$ | $b$ | $q$ | $C$ | $\delta$ |
|---:|---:|---:|---:|---:|---:|
| 80 | 681 | 8 | 6215 | 4900 | 15 |
| 80 | 820 | 10 | 5982 | 4624 | 17 |
| 100 | 1050 | 10 | 9785 | 7744 | 31 |

## 3. Segunda vuelta

Revisé la precisión sobre la truncación de las elecciones voraces y las dos familias de §7.
En el plano ampliado la recta común queda en $P$, y tras retirarla de las demandas correspondientes solo contribuyen al nivel $m-2$ las rectas exteriores del plano y los rayos de $S$ de tamaño al menos $m$.
De ahí las dos cuentas de $D$.
Con las cinco rectas externas la de tamaño $h+1$ es la final y no lo es el rayo separado de $p$.
Queda una contribución de dos unidades en $Y_{h-3}$ y de una en $Y_{h-2}$, por lo que ambas orientaciones fallan.

El programa del autor comprueba los pagos y las composiciones por una asignación de longitudes y una lista de bloques.
Reproduje sin diferencias su registro y el de mi control.
No encontré objeciones.
