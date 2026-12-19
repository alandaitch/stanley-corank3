# Cambios de orientación con exceso de la clase pesada en orugas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Usamos el marco de [Marcas libres](ORUGAS_MARCAS_LIBRES.md), en adelante ML, con $b>c=2n+1$ y $b$ impar. Orientamos un camino de cada componente y dirigimos hacia fuera las demás aristas como allí. El índice $j$ es la cantidad de ternas del centro con una letra de cada clase inferior. No se excluye $j=c$ para ninguna fila.

**Teorema.** Consideremos cada progenitor $x$ con las tres propiedades siguientes.

1. Tiene una o más hojas, todas de marca $B$.
2. Tiene un hijo interior $y$ de marca entrante $C$.
3. Alguna salida de $y$ lleva marca $C$.

Para cada $x$ así se pide una de sus hojas $v$ con la siguiente condición. Si $j$ es el índice de $v$ y $u$ su número de ternas con dos $B$, se cumple
$$
 u\le (b-c-2)/2+\mathbf1_{j>0}.
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

En particular sirve si para cada $x$ indicado hay alguna hoja con índice $j\ge c-2$. En efecto, para una hoja de marca $B$ se tiene $2u\le b-j-1$ y para $c=1$ ningún $y$ puede tener dos incidencias de marca $C$. La hipótesis es distinta de la de [Orugas sin saturación exterior](ORUGAS_LIBRES_B.md), que basta por sí sola.

## 2. Dos patrones

Dejamos $(b-c-2)/2$ parejas $L$ en una cola fija por fuera de los centros. La parte activa tiene $2n+3,2n+1$ letras de $B,C$. Se usan la entrada inferior y los aislados de [Orugas impares](ORUGAS_IMPARES.md) para este exceso, con la excepción inferior de $c=1$ incluida allí. Usamos los patrones $f,K$ de ML en toda la extensión, cambiando el último valor de $f$ a 2 en longitud $4n+4$. Es decir
$$
\begin{array}{c|rrrr}
m\bmod4&0&1&2&3\\\hline
f&0&-1&0&1\\
K&2&1&0&1
\end{array}
$$
con ambos valores iniciales cero y la corrección final indicada. Se siguen admitiendo ambos signos dentro de cada patrón, $+$ de $f$ a $K$ y $-$ de $K$ a $f$. Las verificaciones son las de ML porque se conservan los pasos de tamaño uno, $K(m)-f(m)\in\{0,2\}$ y $|K(m+1)-f(m)|=1$.

Escribimos $W=X^j$, $h=n-\lfloor j/2\rfloor$ y $t=n-\lceil j/2\rceil$. Usamos estas palabras, con $j<c$ cuando se pide reserva $C$.

| Patrón, reserva y lado | $j$ par | $j$ impar |
|---|---|---|
| $f$, $C$ izquierda | $C(LS)^t B W L$ | $C(LS)^t L C W L$ |
| $f$, $B$ derecha | $W C L (SL)^h B$ | $W B(SL)^h B$ |
| $K$, $B$ izquierda | $B W C(LS)^t L$ | $B W B S (LS)^t L$ si $j<c$, $B W B$ si $j=c$ |

Las primeras dos filas son las de Orugas impares. La tercera para $j<c$ agrega una $L$ a la palabra del mismo uso de ML. Se parte del valor 0 en longitud $4n+2$ y se llega a 1 y 2. Con $j=c$ el valor de los cortes impares es siempre 1 y se termina en 2. Todas las palabras tienen las máximas puras después de la reserva. Se abren las sobrantes. En particular cada palabra $f$ acaba con $B$ o $L$ y cada $K$ empieza con $B$.

Se sigue ML, §§4–6, con un cambio. Donde allí se usaba la cuarta fila de su tabla, la de un hijo interior $CC$ después de hojas $B$, se aplica el §3 siguiente. Cuando el hijo interior de entrada $C$ solo tiene salidas $B$ se mantiene sin cambio el adelanto de ML, §5. Ese adelanto usa solamente las tres primeras filas, con los mismos signos y extremos que aquí. Los aislados de la parte inicial que no requieran reserva se procesan antes de las orugas, sin inversiones.

## 3. Paso por una hoja

Estamos en el caso de las tres propiedades del §1 y el emisor tiene patrón $f$. Usamos reserva $B$ a derecha para sus hojas, empezando con las ordinarias en cualquier orden, y dejamos para el final la hoja $v$ de la hipótesis. A ésta le asignamos una palabra especial $D$, también con reserva $B$ a derecha. Destinamos a la cola todas las $L$ posibles. De las $u$ parejas reales en $v$ quedan cero o una en la parte activa. Si queda una, se tiene $j>0$ y se la mantendrá cerrada.

| $L$ reales en la parte activa | $j$ par | $j$ impar |
|---|---|---|
| Cero | $B X^j (BSB)^h BCB$ | $B X^{j-1}(BSB)^h XB$ |
| Una | $XLC X^{j-2}(BSB)^h XB$ | $B X^{j-1}(BSB)^{h-1} XSLB$ |

En la última casilla $j<c$, pues una $L$ real exige dos $B$ adicionales en la parte activa además de la reserva. Por tanto $h\ge1$. En los índices pares se usa una $C$ individual y en los impares ninguna. Todas las $S$ necesarias están disponibles. Por suma los recuentos de la parte activa son $2n+3,2n+1$ y se dejaron las $j$ mixtas.

Se llega a $D$ desde $f$ con $+$. A continuación se pasa al interior $y$ usando la **inversa de la primera fila de la tabla de §2** para su índice, con reserva $C$ a derecha. Este paso usa también $+$, el signo permitido para el cambio de marca entre hermanos según ML, §2.

Para verificar los dos signos, sea $r$ el patrón reflejado de $f$. Tiene valor inicial 0, final 2 y los valores internos $2,1,2,3$ en residuos $0,1,2,3$. En las palabras $D$ se distinguen los siguientes tramos.

- En $B X^{2a}$ al comienzo los cortes son impares de valor 1 tras la primera $B$. Se llega de $f$ usando las mismas longitudes impares o la impar siguiente desde las pares. Se sigue a $r$ conservando la longitud o pasando a la siguiente par, de valor 2.
- Desde el valor 1 en residuo 1, cada $BSB$ recorre $2,1,0,1$ en residuos $2,3,0,1$ con la $S$ abierta. Desde $f$ se llega a igual longitud o se avanza desde el residuo 3 al 0 si se cierra la $S$. Hacia $r$ se conserva la longitud o se aumenta en uno. En particular, desde 2 en residuo 2 sirve el 3 siguiente y desde 0 en residuo 0 sirve el 1 siguiente. El final $BCB$ recorre $2,1,2$ y $XB$ llega en residuo 3 al valor 1 y termina en 2. En el paso desde $f$ hacia $XB$ el residuo 2 ausente usa el 1 del residuo 3.
- En $XLC X^{j-2}$ los cortes positivos empiezan por 0 en longitud 2, 2 en longitud 4 y 1 en longitud 5. Desde $f$ la longitud 1 usa la 2 y la 3 usa la 4. Para salir desde el corte en longitud 2 se necesita que el destino tenga ese corte. Lo tiene porque al invertir la primera fila su primer bloque es $L$. Las siguientes mixtas de este tramo van por longitudes impares de valor 1.
- El final $XSLB$ comienza tras un residuo 1 de valor 1. Los valores en los sucesivos cortes, manteniendo $L$ cerrada y abriendo $S$, son $1,0,-1,1,2$ en los residuos $3,0,1,3,0$. Desde $f$ los dos cortes internos omitidos por las parejas puras cerradas usan el siguiente con avance de una letra. El corte omitido por $X$ usa el 1 en residuo 3. Para salir del valor $-1$ a tres letras del final se necesita el corte de igual longitud en $r$. Corresponde al de longitud 3 de la primera fila sin invertir. El centro $y$ tiene dos incidencias de marca $C$, luego su índice es a lo sumo $2n-1$. Con ese índice su palabra empieza siempre con $CL$, por lo que el corte está presente. Los demás cortes se verifican como en los tramos anteriores.

Esta verificación sigue siendo válida si en el destino se abren las puras sobrantes. Desde la hoja $v$ la pareja de entrada de $x$ se mantiene a derecha, cambiando de marca. Al emitir los hijos de $y$ se abre esa pareja y se lee la parte activa en la orientación inversa. El centro $y$ está ahora en patrón $f$ según la nueva lectura.

Toda regla posterior se aplica en la orientación que esté vigente. Una comparación en la orientación invertida representa la ventana física por complementos. Se invierten solo las comprobaciones, sin mover los centros ya colocados por fuera de la parte activa. La cola de $L$ permanece en el mismo extremo físico y sus cortes se sirven con el avance total o con ese avance menos $\beta$ si se cerró una pura. Podemos continuar con la misma orientación al cambiar de componente. No se usa ninguna entrada inferior nueva. La proyección, la serie y la pureza se siguen como en Orugas impares. $\square$

[Revisión independiente](REVISION_ORUGAS_LIBRES_B_CAMBIO.md).
