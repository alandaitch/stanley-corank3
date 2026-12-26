# Segunda revisión de Tres sobre dos

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable sobre la reducción y las construcciones sin cota.** Revisé [Tres sobre dos](TRES_SOBRE_DOS.md) a partir de sus argumentos y de los lemas matemáticos citados. No encontré una falla en la deducción del teorema a partir de los testigos finitos. Obtuve independientemente 143 054 índices, incluidos 3448 que se resuelven con la excepción colineal. Esta revisión deja la existencia de los testigos en los otros 139 606 índices a la verificación de la tabla. No leí el programa del autor, informes ni programas de otro revisor.

## Ronda 1. Hipótesis geométricas y reservas

Cada recta que toca $B$ o un punto superior tiene a lo sumo tres puntos. Por ello, en la fila de cualquier centro exterior a $C$, las ternas que pasan por ese centro y dos puntos anteriores inducen un emparejamiento. Cada terna exterior a $C$ tiene un único centro de cobro, el último de sus tres puntos. No se requiere que $C$ tenga rango tres.

En $P$ las ternas $adv$ y $afw$ obligan a dejar libres a $v$ y $w$ si existen. Si fueran el mismo punto, por el par común con $a$ habría una recta de al menos cuatro puntos que no estaría contenida en $C$. Tampoco es posible que uno de esos puntos ya aparezca en una pareja de $P$ por la misma razón. En $Q$ una terna $dfu$ obliga a dejar libre a $u$. En particular no puede ser $u$ el compañero de $a$ por $d$. Se prueban de este modo las reservas incluso cuando coinciden todos los colores de los compañeros. Con $E$ ya se usaron los tres pares de superiores, y se impone $q=A$.

Con $r=r_1r_2$, las listas de símbolos que consumen letras ordinarias en $P,Q,T$ son respectivamente $(q,r_1),(q,r_2),(r_1,r_2)$, contando una $B$ por $Y$ y una $C$ por $Z$. En $R$ solo se descuenta la $B$ ausente. De aquí salen $p_i,z_i\le2$ y los mínimos simultáneos. Después de reservar y colocar $X$ y los superiores hay como máximo el cociente entero por dos de cada resto en parejas puras reales. Alcanzar ambos máximos permite elegir la cantidad indicada por el emparejamiento real, abriendo las parejas sobrantes. En $T$ se distinguen $a,d$ aun si los dos símbolos son del mismo tipo. Se asignan las letras ordinarias por color en cada fila. La construcción virtual no exige conservar la identidad de las letras de la base entre dos filas.

## Ronda 2. Signo y aperturas

En un prefijo de cualquiera de las cuatro palabras, los números de $C$, de $B$, de $a$ y de $d$ son
$$
 n-m,\quad m-e,\quad e-\mathbf1_d,\quad \mathbf1_d.
$$
La fórmula de masa del §3 resulta por sustitución. Los cuatro coeficientes de las diferencias son no negativos. En $R\to P$ solo intervienen los dos primeros, cuya suma es $\beta$. En $P\to Q$ los tres primeros suman $\alpha$. En $Q\to T$ la diferencia del indicador es cero o uno porque $Q$ nunca contiene a $d$. La suma de los cuatro coeficientes es $\delta$. Esto incluye el caso en que un prefijo que antes contenía a $a$ pasa a ser atendido por uno que contiene a $d$ pero omite a $a$. El peso libre $\varphi$ aparece como espesor de la última fila.

Para cada transición la fuente abierta en sus puras contiene todos los cortes que pueden quedar y el destino cerrado contiene solo cortes que deben persistir. La misma elección final de aperturas en una fila intermedia satisface ambos vecinos. En particular, el razonamiento no presupone que se pueda abrir una mixta ni una pareja con un punto superior.

## Ronda 3. La terna de los tres puntos superiores

Con $E$, las cuentas de mixtas de base de los tres centros no cambian al permutar los centros. No puede haber otra terna con dos de ellos. Si $x_3$ es máximo o mínimo, se puede intercambiar $a,d$ para terminar en $f$ con la sucesión monótona. En caso de empate las transiciones de cuenta igual admiten cualquiera de los signos, ya que los paquetes conservan su estado. En cada paquete un corte perdido por cerrar una pareja pura usa el extremo derecho para el signo positivo y el izquierdo para el negativo.

Consulté [Exteriores, §§2–4](EXTERIORES_PESOS.md). Se usan la familia numérica de palabras sobre $B,C$, con el mismo orden físico de paquetes, y la entrada desde $R$ con signo positivo. El teorema general de esa nota tiene una restricción sobre ternas de superiores. Para aplicar aquí sus lemas verifiqué por separado la única fusión nueva. Denoto por $w_1,w_2$ los pesos de los dos primeros centros tras el posible intercambio, con $w_i\ge\beta$, y por $M$ la masa total de $B,C$.

- En la sucesión no creciente se elige signo positivo. La parte ordinaria queda a la izquierda y el desplazamiento local está en $[0,\beta]$. A su derecha el bloque superior tiene masas sucesivas $0,w_1,w_1+w_2$. El corte de unión queda en $M$. Los cortes finales avanzan $w_1$ y $w_2$ en las dos transiciones.
- En la sucesión no decreciente se elige signo negativo. La parte ordinaria queda a la derecha. Su desplazamiento local de $[-\beta,0]$ recibe el incremento $w_i$ del bloque izquierdo, por lo que queda en $[0,w_i]$. El origen permanece en cero y el extremo derecho del bloque izquierdo avanza $w_i$.

En el último paso no hace falta el corte que separaría los dos puntos superiores. En la fuente solo había un punto superior y sus dos extremos han quedado servidos. El razonamiento funciona con cualquiera de los dos órdenes relativos de $w_1,w_2$ y con $\varphi$ arbitrario. La restricción de rango dos sobre $a,d,f$ no aporta un ideal adicional que haya que pegar.

## Ronda 4. Por qué bastan los núcleos y las listas de niveles

La extracción de una mixta común baja en uno ambos mínimos y ambos tamaños. En cada paso binario, para una cifra uno bajan en dos tanto el número de mixtas como los tamaños. Para una cifra cero se quita una pareja pura de cada color y la prueba de los mínimos garantiza que estaban disponibles. Las reservas no se modifican. Si el máximo de las cuatro cifras es al menos cinco, ambos tamaños valen al menos cinco. Los términos no reducidos en los mínimos valen a lo sumo $1+2=3$, y los demás bajan dos. Esto fuerza el paso. La reducción de los sobrantes puros por pares al final solo puede dificultar un paso binario, pues el vector y sus mínimos se mantienen. También funciona con $c=0$ formal. La geometría y la elección de $k$ se usan sobre el inventario original.

Después de restar el mínimo común, una fila que deja de bajar queda permanentemente en cero o uno. Por consiguiente el conjunto de pasos que restan dos a la fila $i$ es el segmento inicial de longitud $h_i$. Una fila elegida en el último paso fue elegida en todos, y una fila que originalmente quedó en cero no fue elegida en ninguno. Entre dos valores consecutivos de la lista ordenada de valores distintos de $h$ se repite exactamente la misma palabra binaria. Su multiplicidad es la diferencia de esos valores. Reemplazarlos por sus rangos $j_i$ conserva el conjunto de palabras presentes. Los cuatro índices admiten a lo sumo cuatro niveles. Si todos son cero no hay reposición binaria.

Si $j_i>j_r$, se cumple $x_r\le1$ y $x_i+2h_i>x_r+2h_r$. Lo mismo vale al sustituir $h$ por $j$. Con niveles iguales se comparan solo los restos. Se conserva así el orden débil completo, incluidos los empates, que se usa para reconocer la excepción. Las condiciones de la tabla pueden incluir índices abstractos adicionales sin comprometer la implicación hacia el caso geométrico.

## Ronda 5. Reposición sin límite de copias

Para una pareja de filas sean $n,d$ las diferencias de longitud y número de letras fuera de $C$ en la marca, siempre **nueva menos vieja**. Cada pieza añade el mismo vector $(4,2,0)$ en todas las filas. La diferencia de superiores queda fija en la pieza. Rehice la tabla local mediante índices de cortes. En $XX$, $LS$ y $SL$ cerradas el índice 0 es el inicio, 1 el final del primer bloque y 2 el final del segundo. Cada entrada da los índices de destino para los cortes internos de la fuente, abriendo en esta todas las puras.

| Transición | Valor de $d$ | Con $n=0$ | Con $n=1$ |
|---|---|---|---|
| $XX\to XX$ | cualquiera | 1 | 1 |
| $XX\to LS$ | 0 | 1 | 1 |
| $XX\to SL$ | 1 | 1 | 1 |
| $LS\to XX$ | 1 | 1,1,2 | 0,1,1 |
| $SL\to XX$ | 0 | 1,1,2 | 0,1,1 |
| $LS\to LS$ | $n$ | 1,1,2 | 0,1,1 |
| $SL\to SL$ | $n$ | 1,1,2 | 0,1,1 |

En efecto, los vectores locales $(n,m)$ en el corte central del destino son $(2,1),(2,2),(2,0)$ respectivamente. Los de las fuentes abiertas $LS$ y $SL$ son $(1,1),(2,2),(3,2)$ y $(1,0),(2,0),(3,1)$. Restar los segundos de los elegidos y sumar la diferencia inicial da siempre dos cifras entre cero y uno en las casillas indicadas. Los extremos de la pieza conservan las diferencias iniciales.

Los nueve intervalos de unos distintos del intervalo completo usan la regla de borde. Si empiezan en la primera fila, solo hay que pasar de $XX$ a $LS$ con ventaja nula, además de copias iguales. En los restantes se pasa de $LS$ a $XX$ y eventualmente de $XX$ a $SL$ con ventaja $(1,1)$. Esta última ventaja viene de las diferencias de inventario total, pues la letra que se agrega en cada transición siempre está fuera de $C$. Las parejas puras comunes sobrantes se pueden añadir al final y las mixtas comunes al principio.

Quedan exactamente las cinco palabras del §5. Una fila central entre dos unos necesita diferencias entrante y saliente distintas en $m$. En $1001$ hay dos filas centrales que deben usar la misma pieza pura. El primer y el tercer salto requieren $d_1\ne d_3$ y el segundo $d_2=n_2$. Un cero de borde requiere una sola de las comparaciones. Si concurren varias palabras se puede elegir el orden de puras por separado para cada una, pues todas usan las mismas diferencias en las marcas y las dejan intactas. Así cada multiplicidad positiva funciona con los mismos testigos locales.

Para comprobar la separación de los servidores originales, llamemos $N$ y $N'$ a las longitudes de las marcas vieja y nueva. Se cumple $N\le N'\le N+1$. Un corte viejo de longitud $u<N$ tiene testigo de longitud a lo sumo $u+1\le N\le N'$. Uno de longitud $u>N$ tiene testigo de longitud al menos $u\ge N+1\ge N'$. Si se usa exactamente la marca de destino, se toma su copia anterior a la inserción para el primer caso y su copia posterior para el segundo. En el segundo caso ambos recuentos de prefijo se han trasladado por el mismo vector. Las marcas son cortes genuinos y se sirven entre sí. El argumento cubre también una marca de borde y letras de una pareja pura abierta en la fuente.

## Ronda 6. Contacto, copia devuelta y bajada

Cada inserción respeta las parejas existentes porque la marca no corta bloques. El número de $C$ ordinarias restantes de $R$ conserva su paridad. La única pieza interior que intercala puras allí es $0101$. Cuando la palabra tiene ya mixtas y esa pieza está presente, la exigencia de contacto en uno de los lados de la marca basta para que la separación sea inocua. Si solo se intercalan $XX$, hasta una adyacencia cortada por la marca se transforma en otra adyacencia válida. Si el núcleo no tiene mixtas y hay una suelta $C$, ponerla primera con la marca detrás y anteponer en esa marca los $XX$ a las puras da contacto a la derecha cuando aparece tal $XX$. Si todas las mixtas que se agregan llegan por prefijos, el contacto se obtiene por la izquierda. Si al final $k=0$ no hay bajada de mixtas.

En el segundo intento se puede tomar una palabra presente aunque su multiplicidad efectiva sea uno. Se aumentan $b,c$ en dos y se agregan dos mixtas en las filas con uno o las dos parejas puras donde hay cero. Se ordena desde cero el inventario aumentado. El contacto y las condiciones de núcleo se evalúan sobre ese inventario, en particular con su cantidad efectiva de mixtas en $R$. Pedir todavía todas las condiciones entre marcas conserva la validez cuando una de las piezas restantes tiene multiplicidad cero. El límite de tamaño subsiste porque antes de devolver la copia $b_0,c_0\le6$ y $b,c\le7$. Después quedan $b,c\le9$ y a lo sumo veinte letras en $T$.

La bajada de [Dos sobre dos, §5](DOS_SOBRE_DOS.md) necesita esos cupos y el contacto solo en la primera disminución de mixtas. Mientras se conserva la cantidad de mixtas se retira una $B$ externa, primero una suelta si existe. No se pierde una adyacencia $C,X$. Al disminuir por primera vez se retira la $B$ de la mixta vecina de la suelta $C$ si la hay. A partir de la segunda disminución ya no quedan $B$ externas, por la fórmula de las cantidades de mixtas. Un grupo impar de $C$ puede entonces ganar una $C$ en uno de sus extremos y unirse con un grupo par, quedando par. Si no había ninguno impar surge solo uno. Esto da las capacidades máximas simultáneas de la base. El caso $b=1$ empieza en $k=0$ sin pasos de bajada. La entrada de [Extremos](EXTREMOS_TIPOS.md) desde $C$ y la cuenta por tipos de [Todos los tipos, §2](TODOS_LOS_TIPOS.md) solo requieren estas condiciones. No se usa el umbral de tamaño de aquel teorema. Una recta interna larga ya está contabilizada en la base y cada terna que toca el exterior descuenta una sola caja con sus tres pesos.

## Ronda 7. Recuento de los índices sin generar las listas de niveles

Como control independiente de cobertura obtuve la siguiente fórmula. Fijados $x$ y las reservas, sean $I=\{i:x_i\ge2\}$ y $J$ su complemento. Siempre $J\ne\varnothing$. Si $I$ es vacío hay cuatro pares de sobrantes terminales. En otro caso, para $v=p,z$ definimos
$$
 D_v=\max_{i\in I}(x_i+v_i)-\max_{j\in J}(x_j+v_j),\qquad
 A_v=\max(0,\min(2,D_v)).
$$
En esa coordenada, exactamente $A_v$ de los dos sobrantes posibles permiten dar un paso. En efecto el máximo de los términos de $I$ baja en dos y el de $J$ permanece. Si $D_v\le0$ resulta imposible, si $D_v=1$ sirve el sobrante uno, si $D_v\ge2$ sirven ambos. El número de pares terminales es $4-A_p A_z$.

Para contar las listas sea $s=|J|$ y $u$ la cantidad de ceros en $x$. Con nivel máximo $l=0$ hay una lista. Para $l>0$, el nivel cero contiene $w$ elementos de $J$ incluyendo al menos un cero. Los de $I$ están forzados al máximo. Quedan $t=l-1$ niveles de aparición obligatoria para las demás letras si $I$ es no vacío y $t=l$ en caso contrario. Por inclusión y exclusión el número de listas es
$$
 N_l(x)=\sum_{w=1}^s\left[\binom sw-\binom{s-u}w\right]
 \sum_{h=0}^t(-1)^h\binom th(l-h)^{s-w}.
$$
La fórmula admite vectores más cortos y la convención $0^0=1$.

Con $E$, las tres posiciones superiores son simétricas en los índices y en el número de pares de sobrantes terminales. Para que $f$ quede estrictamente entre los otros dos valores hacen falta tres cuentas distintas. Entre los casos con tres cuentas distintas, exactamente un tercio tiene a $f$ en el medio, por permutación de las posiciones superiores. Las cuentas $i,j$ coinciden precisamente cuando $x_i=x_j$ y $j_i=j_j$. Para cada par de posiciones superiores de igual resto se resta $N_l$ del vector en que se han identificado las dos posiciones. Si los tres restos son iguales se agrega dos veces $N_l$ del vector que identifica las tres. Se conserva el número de sobrantes terminales del vector original.

Sumé sobre los $5^4-4^4=369$ vectores con algún cero y los 27 perfiles sin $E$ o el único con $E$. El [cálculo propio](rev_tres_sobre_dos_b.py) aplica estas fórmulas sin buscar palabras ni leer datos externos. El [registro](rev_tres_sobre_dos_b.log) da los totales.

| Índices | $l=0$ | $l=1$ | $l=2$ | $l=3$ | Total |
|---|---:|---:|---:|---:|---:|
| Sin $E$ | 6912 | 38 139 | 62 229 | 31 110 | 138 390 |
| Con $E$ antes de la excepción | 218 | 1260 | 2112 | 1074 | 4664 |
| Con $E$ y tres valores distintos | 78 | 762 | 1734 | 1074 | 3648 |
| Con $E$ y $f$ en el medio | 26 | 254 | 578 | 358 | 1216 |
| Requieren testigo de cuatro palabras | 6938 | 38 393 | 62 807 | 31 468 | 139 606 |

En conclusión, los 143 054 índices se dividen en 3448 aplicaciones de la construcción monótona y 139 606 casos de la tabla de testigos. El recuento comprueba el tamaño de la reducción. La verificación de existencia de los testigos es una tarea separada.
