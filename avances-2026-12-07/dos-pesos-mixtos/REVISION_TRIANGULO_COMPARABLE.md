# Revisión de tres centros independientes con muchas restantes

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable para el texto con la reserva del par $1,0$.** Revisé [TRIANGULO_COMPARABLE](TRIANGULO_COMPARABLE.md) a mano. Presté especial atención a las esperas, la capacidad simultánea y el caso de dos rectas dominantes. La conclusión es asintótica bajo $e=\Theta(n^2)$.

## 1. Tres caras y primer piso

Las listas $P,S,R$ separan correctamente los grupos compartidos. Los de $pr,qr$ cuentan una vez en $R$ y el de $pq$ se descuenta como final. Si $d<2$ se omite el piso de masa uno al parar en el de masa dos. En el balance no se pierde ninguna parte de tamaño al menos dos.

La primera parte de cada piso limita la altura en $y$ y la última limita el alcance en $x$. Un valor uno seguido de cero no introduce un maximal deficiente en la pared, pues la altura de la columna se repite. Los demás valores positivos con columna no vacía requieren la coincidencia usada en §2. Si faltan los pisos de masa cero o uno, sus posibles columnas no agregan máximos deficientes. Las aristas incidentes en $r$ tienen la igualdad necesaria del lado de $B_r$. La arista $pq$ la tiene por la última columna de las dos torres cuando $d>0$.

En el primer piso, antes del bloque central se usan el mismo extremo de la pared o el siguiente a distancia uno. Desde el central la pérdida de una unidad alinea los finales con el testigo siguiente. La unidad inicial de cada grupo posterior al central crea un corte en el comienzo antiguo del grupo. Esto sigue valiendo para un grupo unitario. Los grupos de los dos extremos quedan en la posición exigida mientras tienen parte alta. Las unidades residuales no se retiran mientras descienda alguna cadena de $R$.

## 2. La espera de cada torre

Si hay cadena alta de $P$ tras la espera, su último dos necesita un uno inmediatamente después. Por ello es importante reservar $1,0$ antes de elegir las entradas de espera. Contestar solo que hay suficientes entradas bajas podría gastar todos los unos.

Sea $Z$ la cantidad de ceros y $Y$ la de unos. Se tiene $Z\ge Y$ y el retiro simultáneo de un par conserva esta desigualdad. Para $T=H-2>b$ hay al menos $H-1$ ceros por la intersección con un grupo máximo distinto de $pr$. Si hay parte alta posterior existe al menos un uno. Después de la reserva alcanzan $H-2$ entradas bajas. Para $T=H-1$ y $b>0$ basta la misma cuenta cuando hay un máximo distinto de $pr$. Si $u=H$ solo hay que esperar un paso y se dispone del uno de ese grupo.

Para $T=H-1$ y $b=0$, la única insuficiencia tras reservar sería $Z=H-1$ e $Y=1$. El único grupo no unitario estaría en $P$. Fuera de él y de $pq$ habría a lo sumo $H-2=o(n)$ puntos. Cada una de esas dos rectas contiene a lo sumo $|R|\le n/3+3$ ordinarios. Es imposible cubrir $n$ puntos. Sin cadena alta posterior no se necesita esa reserva. En este caso $k>T$ asegura que queda alguna entrada baja para terminar.

Con los pares completos primero y a lo sumo un uno sin pareja al final de la espera, los ceros restantes alcanzan para los unos restantes. Si el paso desde el grupo de tamaño $u$ necesita un uno, lo tiene todavía por ese grupo. El uno sin pareja solo se usa con $T>b$. El extremo en ese piso ya es una unidad por la elección de los grupos o por haber agregado el piso de unidades. La misma comprobación vale para la otra pared.

## 3. Tamaños y capacidad

En la cota (4), para $i\ge5\sqrt n$ se tiene $I\le2n$ y $f\le 2n/(i+2)\le i/10$. Las intersecciones con las dos rectas descontadas cuestan a lo sumo dos puntos por activa. Por eso se resta $(i-1)f$. En la última rama $f<2C$ implica $D_i=o(n)$ y en las dos primeras, para $f=1$, se usa la separación individual de $L$ indicada en el texto. Los restos positivos son la parte positiva de una sucesión convexa con último valor cero. Esto justifica la monotonía de las cantidades de partes exactas.

En (6) con $d=o(n)$ deben ser grandes ambos extremos. Con uno solo grande la igualdad exigiría la excepción de §6. Las rectas grandes elegidas cubren $n-o(n)$ puntos y las demás tienen tamaño $o(n)$. Por tanto los dos extremos descienden uno por paso durante cualquier prefijo de longitud $o(n)$. La suma inicial de ambos cabe por (7). Si $T=H-2$ se usa $A+B+H\le n+3$ y se restan dos por los tamaños iniciales de los extremos. Si $T=H-1$, (1) acota $A$ y $B$ por $n/3+3$. Al cabo de ocho pasos el aumento neto del hueco permite formar la parte aplazada por (5).

Para $K-s=o(n)$ y $d=o(n)$, cuando $A,B$ son grandes, el descuento de las rectas de tamaños $B,H$ deja $z_2(P)\le K-B+O(1)$. Para la otra cadena se usa $A,H$. Con $L$ grande puede usarse $L$ en lugar del extremo grande ajeno. En los demás casos (9) se obtiene descontando a lo sumo una incidencia por grupo. Si $K-s$ es acotado, desaparecen los extremos pequeños. En el único extremo grande hace falta una desigualdad estricta. Para $T=H-2$ y máximo ajeno a $pr$, $H-1=T+1$ grupos dan el descuento requerido salvo si $u=0$ y todos menos el mayor son unitarios. Ello dejaría una sola recta con $n-o(n)$ puntos. Para $T=H-1$, $A$ grande obliga a $H=O(1)$ por (1). Hay suficientes grupos máximos para evitar $pq$ y $pr$ y obtener $H=T+1$ grupos distintos en $P$. Si la ordinaria aún vive, $K-s\ge2C$ y se absorbe también el uno adicional de (9) con la elección estricta de $2/C$.

En la región intermedia cada altura positiva de orden $n$ exige incidencias en una cantidad acotada de rectas. Los cruces entre ellas y con las dos descontadas cuestan $O(1)$. Dos alturas grandes o dos rectas para una altura dejan holgura de orden $n$. En la opción de una sola recta basta $d$ grande o (3). Esto comprueba también que una única parte no agota el piso.

## 4. Dos rectas dominantes y relleno

Si $t=-1$ la suma inicial de las dos partes es $n-1$. Las otras rectas solo pueden tener dos ordinarios. Tras el cambio de nombres la tercera pared admite cualquier corte. La recta $pq$ tiene a lo sumo un ordinario y el posible grupo de dos en $qr$ dispone del uno inicial de la segunda torre.

Para $t\ge0$ se tiene $u\le\lfloor(t+3)/2\rfloor\le t+1$. En el piso $s_0$ la masa a la izquierda del grupo de $H$ sigue siendo $u$, pues al descender alguna parte de ese tramo la última afectada estuvo más a la derecha. Los $L+t-u\ge L-1$ lugares a la derecha permiten iniciar $M$. Su parte de tamaño dos aparece en $s_0+L-3$ y en $T'$ ya no queda activa. La del grupo de $H$ acabó antes porque $C_0=o(n)$ y $L$ es grande. Las dos torres pueden esperar con reserva de $1,0$ por $z_2(P),z_2(S)\le t+1$ y $K'\ge C_0$. Las demás restantes tienen tamaño a lo sumo $t+3$. El coste de descontar dos intersecciones por activa se absorbe en la cota de §6. Tras los primeros $t+1$ pisos locales solo puede quedar la cadena ordinaria.

Para el relleno, después de los primeros $\lceil n^{5/6}\rceil$ pisos se tienen $O(n^{1/6})$ cadenas simultáneas por la disjunción de los grupos de $R$. Descartar las franjas excepcionales cuesta $o(n^2)$. También son de ese orden las pérdidas de persistencia, de intervalos parciales y de finales de tramo. No se toca ningún piso donde un uno de espera sin pareja necesite coincidencia. Las demás partes extremas exigidas pertenecen a cadenas y no se fusionan. El término $e-1$ de (10) absorbe los descartes. El argumento no da un umbral efectivo ni incluye mediante esta cuenta el caso $e=o(n^2)$.
