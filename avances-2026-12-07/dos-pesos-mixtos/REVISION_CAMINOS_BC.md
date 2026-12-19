# Revisión de Caminos con la clase pesada impar y más numerosa

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé [Caminos BC](CAMINOS_BC.md) por lectura de sus fórmulas y de los lemas empleados, sin leer programas de los autores.

## Primera ronda. Inventarios y alcance

La versión revisada explicita que **todos** los centros tienen peso al menos $\beta$, como en el marco general de [Caminos con dos colores](CAMINOS_RANURAS.md). La ordenación propuesta no asegura la variante adicional de aquella referencia con un peso libre prescrito en un aislado, pues podría ser un aislado saturado que deba pasar al principio.

Escribí $t=(b-c-1)/2$ y conté aparte las $t$ parejas fijas. Para $j<2n$ el inventario antes de reservar en la parte activa es $(2n+1-j,2n-j)$ fuera de las mixtas. En raíces se ofrecen los dos pisos de las mitades. En interiores, restando las dos marcas, debe ofrecerse el piso de la mitad de cada saldo. Verifiqué las sueltas de ambas tablas de interiores, incluida la sustitución del §4. En el orden $B,C$ dan

| Marcas | $j$ par | $j$ impar |
|---|---|---|
| $BB$ | $(3,0)$ | $(2,1)$ |
| $BC,CB$ | $(1,2)$ | $(2,1)$ |
| $CC$ | $(1,2)$ | $(0,3)$ |

El caso de tres $C$ necesita $j\le2n-3$, exactamente la restricción de paridad y disponibilidad. La rotación de $BC$ no cambia las cantidades. Para las puntas finales de marca $B$ da $(1,0)$ o $(2,1)$ y de marca $C$ da $(1,2)$ o $(0,1)$, respectivamente, en ambos patrones de procedencia. Cada $L,S$ sobrante se puede abrir.

El caso delicado es $j=2n$. Si hay dos aristas incidentes deben usar **dos puntos distintos** de $B$, pues dos ternas que comparten un par de puntos están en una misma recta, y aquí una recta con centros no puede tener cuatro puntos. Así $2t+1\ge2$, de donde $t\ge1$. En el perfil real se exigen a lo sumo $\lfloor(2t+1-2)/2\rfloor=t-1$ parejas $L$. Basta abrir una de las $t$ de la cola y cuantas más hagan falta. La letra que se usa al entrar sigue siendo la última de $E$. No hay que volver a usarla para pagar la salida en esta fila, porque la salida se paga en la fila siguiente. Una punta o un aislado saturado no pide la apertura adicional.

## Segunda ronda. Cortes

Puse $z=\#B-\#C$ en cada prefijo, abriendo todas las puras de origen. Al faltar un corte en el destino, ambos vecinos existen en el interior. Para $0\le m\le4n$ se tiene $g(m+1)=1+f(m)$ y en las longitudes comunes $g-f\in\{0,2\}$. Verifiqué por residuos el reinicio de $f$ en $SL$, $SBX^jB$ y $CX^jCL$ con $j$ par, así como en $CX^jB$ con $j$ impar. En $g$ comprobé las repeticiones $SL$ desde longitud $1\bmod4$ y $LS$ desde longitud $3\bmod4$, además del comienzo $X^j$. La rotación que pone una $B$ inicial utiliza exactamente la identidad con argumento $m+1$. En $E$ solo hay longitudes pares hasta el paso final.

Para las puntas probé los dos riesgos de un corte antiguo sin destino de igual longitud.

* En la punta con $X^j$ inicial desde $f$, $j$ par, los cortes pares del prefijo coinciden con $f$ o suben dos, y todo corte impar interior ausente se alcanza desde la longitud vecina de valor $-1$ del patrón. Al salir de este prefijo con signo negativo, el vecino anterior del patrón también vale $-1$.
* En $CX^jTL$ con $j$ impar el valor más bajo es $-3$ en longitud $1\bmod4$. Al entrar con signo negativo, si falta una longitud $0$ o $2\bmod4$ en $T$, la anterior vale respectivamente $-1$ o $-3$. Al salir con signo positivo, las dos alturas por debajo del patrón, $-2$ en longitud $0\bmod4$ y $-3$ en longitud $1\bmod4$, tienen vecino posterior de valor $-1$ y $-2$ respectivamente. Al principio y al final de ese tramo se recupera el patrón.
* En las puntas desde $g$ de llegada negativa cada corte se encuentra en $f$ o en $g$. Esto basta tanto para la entrada desde $g$ como para la salida hacia $f$, pues ambos patrones de destino en el índice anterior difieren en una unidad del valor viejo de $g$, y ambos patrones de origen difieren en una unidad del valor nuevo de $f$ en el índice anterior.

Así se cubren también $n=1$, $h=0$ y la punta saturada, que recibe signo positivo.

## Tercera ronda. Orden global, cierres y entrada

Las componentes iniciales se pueden concatenar por $E$ con $E$, y toda componente que sigue comienza en una raíz de patrón $f$. Quedan contemplados los caminos con ambas puntas saturadas e interiores no saturados y viceversa. El primer bloque abierto de una fila interior de patrón $g$ o de $E$ es $B$ o $X$. El último de las raíces e interiores es al menos una $B$ en masa. Por tanto, aun en un cambio de marca, los testigos de [EC, §2](MATCHING_EXTERIORES.md) se corrigen al cerrar el centro recién ingresado. No hace falta reservar en el mismo extremo la letra de la arista saliente. La cola permanece fuera de las listas de centros, de modo que ni corta el contacto ni exige desplazar un centro antiguo en función de otro.

Con alguna mixta superior, $c\ge2$ implica $k<c$ por EC, §5. En el inventario inferior activo $(2n,2n)$ las cuatro entradas tienen exactamente $k$ mixtas y $0$ o $1$ suelta por color según la paridad de $k$. En el caso impar la $C$ está junto a una $X$. En la entrada a $E$ los cortes pares antiguos de altura $-2$ o $0$ llegan a $0$ y los impares a la longitud par siguiente. Para la otra entrada el único desvío es $-2$ en la potencia de $X$ de $TSWL$ en longitud $0\bmod4$. El vecino posterior de $f$ vale $-1$ allí, pues la potencia acaba antes de la última $L$. La cola lleva ventaja $\beta$ y permite cerrar cualquier subconjunto de sus parejas. Cuando faltan todas las mixtas superiores sirve directamente la referencia inicial.

**Dictamen favorable** para las hipótesis expresadas en la primera ronda. No encontré objeciones matemáticas pendientes.
