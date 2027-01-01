# Mezclar los huecos y las bandas en una misma tabla

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Mantenemos las hipótesis geométricas de [PARES_PROPORCIONALES](PARES_PROPORCIONALES.md), abreviada PP. En un matroide simple de rango tres los centros de una recta completa tienen pesos enteros positivos arbitrarios y los $n$ exteriores tienen un peso común entero positivo. Toda otra recta contiene a lo sumo tres exteriores.

En un perfil $(t,s)$ hay $t$ rayos de tres exteriores y $s-t$ de dos. Su coste es $2t+s$. Llamamos activos a los centros con $t\ge1$ y $s\ge2$. Escribimos
$$
 F_0=\binom n2-\sum_{\text{activos}}(2t+s).
$$
Cuenta el coste de todos los perfiles binarios, los de perfil $(1,1)$ y los pares de exteriores sobre rectas que evitan a los centros.

**Teorema.** En cualquier sucesión con $n\to\infty$, basta que para algún $c>0$ fijo y alguna sucesión $u_n=o(n)$ se cumpla
$$
 F_0+\sum_{\substack{\text{activos}\\s\le u_n}}(2t+s)\ge c n^2
 \tag{1}
$$
para que, desde cierto índice, el vector $h$ del dual de la expansión sea una O-sucesión pura.

No se pone ninguna restricción adicional a los perfiles de $s>u_n$. En particular basta que $F_0$ sea una fracción positiva de la cuenta de pares, con cualquier mezcla de tamaños. La prueba es a mano. No calcula el umbral.

Usamos [LINEAL_HUECOS](LINEAL_HUECOS.md), abreviada LH, [ESCALAS_HUECOS](ESCALAS_HUECOS.md), abreviada EH, y [BANDAS_ROTATIVAS](BANDAS_ROTATIVAS.md), abreviada BR. Un estado de longitudes $S\subseteq[1,n-1]$ da la suma de prefijo en cada fila $r=0,\ldots,n-1$ por
$$
 H_S(r)=\#\{l\in S:n-l\le r\}.
$$
Por tanto el coste es $\sum_{l\in S}l$. Cada prefijo debe corresponder a un estado. Es la condición (P) de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md).

## 2. Un triángulo sin paredes prescritas

Extraemos un hecho puramente de tablas. Hay una constante absoluta $C_0$ para el siguiente enunciado. Con $m$ filas de sumas $0,\ldots,m-1$ se dan columnas de perfiles $(t,s)$ con $1\le t\le s$, $s\ge2$ y $L=\max s$. Además se dan $U$ unos y $V$ doses sueltos, que se pueden agrupar en columnas de base nula. Suponemos
$$
 \sum(2t+s)+F=\binom m2,\qquad
 F=U+2V\ge10^6m,\qquad U\ge V,\qquad m\ge C_0 L .
 \tag{2}
$$
Entonces se puede cumplir (P) sin alterar ninguna multiplicidad. En ausencia de perfiles tomamos $L=0$.

Detallamos este uso de LH porque los datos de (2) no tienen por qué venir de una geometría. Sin perfiles tenemos $m\ge2\cdot10^6+1$ por (2). Emparejamos longitudes consecutivas desde arriba, dejando eventualmente la longitud uno para un uno libre. Cada par $a<b$ admite de cero a $a$ doses por el relleno de [VIAJE_HUECOS, §5](VIAJE_HUECOS.md). La suma de los menores es al menos $(F-m)/2\ge F/3$. Así se puede cumplir (P). Si faltara una constante habría entonces una sucesión de fallos con $L\ge2$, $m\to\infty$ y $L=o(m)$. La cuenta (2) ya da todos los fondos libres. No se retira ningún centro y no se reserva columna final. En particular el conjunto $E$ de EH es vacío.

Si $F\ge m^2/8$, basta el arranque de [CRUCE_HUECOS, §§2 a 4](CRUCE_HUECOS.md) ocupando las longitudes iniciales hasta $3L-1$ o $3L$ con unos, con la paridad de $m-1$. Cuando $L<4$ se usa cuatro en su lugar. Su coste es $o(m^2)$ y el resto de la prueba solo usa $s\ge2$, $t+s\le2L$ y el presupuesto. Si no hay columnas de perfil se omiten los recorridos y se rellenan directamente los pares de huecos. Si $L$ está acotado el mismo comienzo cuesta $O(1)$, de modo que basta $F\ge10^6m$.

En otro caso $L\to\infty$ por paso a una subsucesión. Se elige la clase de LH, §2, con $m$ en lugar de $n$. Como $F<m^2/8$, los perfiles de las escalas hasta la elegida suman al menos $m^2/4$. No hace falta la cadena de coste $10^6m$ pues ya se cuenta con ese margen. Usamos como única reserva inicial la longitud $8S$ con unos, donde $S$ es la escala elegida. No se prescribe una pared. En particular la longitud baja $g$ de EH es cero.

- En la clase 2 de LH, §3, se hace la misma elección de $T_0$ y de los $25T_0$ centros iniciales. Con $g=0$ se conserva $b\ge7T_0$, la misma cota superior y el control de incrementos de $b$. Se usan todas las longitudes de $[1,b]$ en la tabla baja y la mayoración de EH, §4, con el total como último índice.
- En las clases 3 y 4 sirven EH, §§4 y 5. En la clase 5 se aplican LH, §§4 y 5. Los cálculos interiores no tocan la reserva $8S$ ni usan una segunda longitud alta.

Los dos recorridos de EH, §8, dan la tabla. La diferencia al llegar a $8S-1$ es que solo se añade al intervalo ocupado la longitud reservada $8S$. La paridad se ajusta con una más si hace falta. El presupuesto de $11000m$ de ese apartado alcanza y el relleno de [VIAJE_HUECOS, §5](VIAJE_HUECOS.md) cubre los doses porque $V\le F/3$. Todo este argumento solo emplea las columnas y las cantidades de entradas de (2). Esto demuestra la existencia de $C_0$.

## 3. Una curva con tramo constante para las bandas

Fijemos $0<\beta<1$. En el lema de PP, §§2 a 5, permitimos también $t_i=0$ y reemplazamos la hipótesis sobre las sumas de fila por
$$
 k_r\ge0,\qquad \sum_r k_r=np\lambda,\qquad
 k_r/p=2\lambda B(r/n)+o(1),\qquad
 B(v)=\frac{\min(v,1-\beta)}{1-\beta^2}.
 \tag{3}
$$
Se mantiene $\sigma_i=s_i/n\ge\eta$ con $\eta>0$ fijo. La cota $k_r\le 2p\lambda$ es automática desde cierto índice porque $\max B=1/(1+\beta)<1$ y $\lambda\ge\eta$. El lema da las mismas conclusiones con las fronteras y $b$ elegidos en función de $\eta,\beta$.

### Media y dispersión

La integral de $B$ es $1/2$. Para todo $\mu\in[\eta,1]$ se cumple
$$
 U_B=\int_0^1(2\mu B(v)-1)^+\,dv
 \ \le\ \int_0^1(2\mu v-1)^+\,dv=U .
$$
En efecto, $B$ y la identidad se cruzan en $v_0=1/(1+\beta)$. Para un umbral $a\ge v_0$ la parte positiva de $B-a$ se anula. Si $a<v_0$, la parte positiva de $a-B$ está acotada por la de $a-v$ punto a punto. La igualdad de medias da la comparación para $B-a$ y $v-a$.

En las fórmulas de PP, §2, reemplazamos $q=\mu v$ por $q=\mu B(v)$ y $U$ por $U_B$. Las integrales de $q$ y de $f$ siguen siendo $\mu/2$ y $\tau$. Se mantienen $U_B\le3\tau/4$ y todas las cotas de los residuos. Si $\tau=0$, entonces $a=0$ como residuo en base uno y jamás se pone un dos en la columna.

### Elección de las filas

Solo se necesita una banda extrema inicial $[0,\epsilon]$. Usamos los turnos interiores de BR hasta el final, incluida la última banda. Ahora $B(v)$ queda en un compacto de $(0,1)$ para $\epsilon\le v\le1$. El intervalo para las correcciones de márgenes es
$$
 I=[(1-\beta^2)/4,\ 3(1-\beta^2)/8].
$$
Está en el tramo lineal y $1/4\le B\le3/8$ allí. La cantidad de filas de cada base en cada columna de $I$ queda acotada inferiormente por un múltiplo positivo de $n$ que depende de $\eta,\beta$.

Precisamos los cambios en PP. Sea $\delta=1-\max B>0$. En todos los bordes prohibimos doses en las columnas con $\tau_i<\delta/12$. En ellas $2\mu_i B\le(1+\delta/4)(1-\delta)\le1-3\delta/4$. Las demás tienen margen $1-\mu_i B\ge\delta$. El conteo de bases comunes en PP, §4, conserva así el extremo superior. Para el inferior las uniones tienen media $\lambda B(v_j)$ salvo los errores de la partición y las concentraciones. En el primer borde a un lado hay solo bases cero. El objetivo es $2\lambda B(v_j)+o(1)$ y queda margen para todos los bordes. No se necesita la selección especial de la última banda de PP, §3.

El ajuste de fila usa solo bases cero en las bandas interiores, que ocupan al menos una proporción $\delta/2$. En la banda inicial se usa el promedio. Como $B$ es Lipschitz con constante fija, la estimación relativa de doses de PP, §5, sigue valiendo. Para $\tau_i<\delta/12$ la parte positiva de $2q_i-1$ se anula y se divide solo cuando $\tau_i>0$. En caso nulo las dosis ya son exactas. Así se conservan las correcciones de columna, el número acotado de vectores por banda, el orden de prefijos y el paso entero de BR. Esto prueba la variante (3).

## 4. Reducción a dos costes positivos

Supongamos una sucesión de fallos de (1). Pasamos a subsucesiones cuando haga falta. Retiraremos todos los centros binarios en una cadena y los de perfil $(1,1)$ en otra. Si en el matroide original hay a lo sumo un centro activo ya basta [RECTA_PERFILES](RECTA_PERFILES.md). Las dos cadenas se reinsertarán al final por paredes opuestas.

Primero tratamos la posibilidad de que haya algún $\zeta>0$ fijo tal que los activos con $s\ge\zeta n$ sumen una cantidad de coste de orden $n^2$. También podemos obtener esta situación si $F_0$ es de orden $n^2$. Para ello las rectas libres dan inicialmente $U_0$ unos y $V_0$ doses, con $U_0\ge V_0$ y $U_0+2V_0=F_0$. Formamos columnas adicionales de base cero. Sean $l=\lfloor n/4\rfloor$.

- Si $3V_0\ge F_0/2$ usamos hacia abajo una cuarta parte de las ternas libres, en grupos completos de $l$ ternas. Cada grupo da una columna $(l,l)$.
- En otro caso $U_0-V_0>F_0/2$. Usamos hacia abajo una cuarta parte de ese exceso de unos, en grupos completos de $l$ unos. Cada grupo da una columna $(0,l)$.

En ambos casos se destina coste de orden $n^2$ a columnas grandes. La cantidad de partes positivas de cada tamaño se conserva y queda al menos la mitad del coste libre anterior con al menos tantos unos como doses. Los perfiles nuevos tienen $2s+t\le n$. El balance de [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md) admite estas columnas de base cero. Si ya hay suficientes activos con $s\ge\zeta n$, no se necesitan columnas adicionales.

Queda aparte el caso donde $F_0=o(n^2)$ y para cada $\zeta>0$ los activos de $s\ge\zeta n$ cuestan $o(n^2)$. Lo trataremos en §8. La distinción se justifica tomando una subsucesión de coste proporcional si existe alguna.

Fijamos $\eta>0$ pequeño. Es menor que $\zeta$ y que $1/5$ y lo elegimos de modo que $C_0\eta<\sqrt{c}/4$. Las columnas con $s\ge\eta n$ serán las grandes. Las restantes activas serán las pequeñas. Llamamos $E_P,E_G$ a sus costes totales. El fondo libre después de las posibles columnas adicionales es $F$. El número $p$ de grandes es de orden $n$. Pasamos a una subsucesión con
$$
 \frac{2(E_P+F)}{n^2}\longrightarrow\beta^2,\qquad 0<\beta<1 .
$$
En efecto $E_P+F\ge c n^2/2$ por (1), pues los activos de $s\le u_n$ son pequeños desde cierto índice. En particular $\beta\ge\sqrt c$.

## 5. Fondos y tamaño del triángulo pequeño

Fijamos las constantes de §3 para $\eta,\beta$. Sea $b$ el radio y sean $v_1,\ldots,v_m$ los bordes. Podemos suponer $b$ par. Elegimos una constante entera
$$
 D>10^7(1+bm) .
$$
Queremos disponer de $F\ge (D+10^7)n$ unidades de coste libre. Si hace falta, seleccionamos una cadena de los pequeños con $s\le u_n$ y el mismo $t$. Existe una de coste mayor que $(D+10^7)n$. En efecto, si el fondo es insuficiente, esos centros tienen coste de orden $n^2$ y hay a lo sumo $u_n=o(n)$ valores de $t$. Retiramos de ella hasta alcanzar el fondo deseado por primera vez. Esta cadena se añade a la de $(1,1)$ por ser todos sus perfiles mayores. Sus rayos pasan al fondo libre. Este cambio mantiene $E_P+F$ y deja $F=U+2V$ con $U\ge V$. Si ya se alcanzaba la cota no retiramos ningún centro adicional.

Sea $k$ el mayor entero con
$$
 \binom{k+1}2\le E_P+F-Dn .
$$
Tenemos $k/n\to\beta$ y queda por gastar fuera del triángulo pequeño una masa de
$$
 R=E_P+F-\binom{k+1}2,\qquad Dn\le R<(D+1)n .
$$
Reservamos para fuera
$$
 V_{\rm ext}=\min(V,\lceil R/3\rceil)
$$
doses y $R-2V_{\rm ext}$ unos. Quedan dentro $U_{\rm int}\ge V_{\rm int}$ porque, si quedan doses, $F-R\ge3(V-V_{\rm ext})$. Se pueden hacer las reservas. Si $V_{\rm ext}=V$, los unos pedidos no superan $U$ por $R\le F$. En otro caso $U\ge F/3$ también alcanza. En el triángulo de $k+1$ filas el coste libre es $F-R\ge10^6(k+1)$. El máximo $s$ de las columnas pequeñas es menor que $\eta n$, de modo que $k+1\ge C_0\max s$. Aplicamos §2.

## 6. Cambiar unos pocos saltos

Extendemos la tabla pequeña a $n$ filas anteponiendo filas de ceros. Termina en el estado de longitudes $[1,k]$. En el lenguaje de instantes, sus incrementos son uno en $n-k,\ldots,n-1$ y cero antes. Anteponemos además a todas sus columnas una columna libre de un solo salto en el instante uno. Usa $n-1$ unos reservados para fuera. Conserva (P) porque en esa transición la tabla pequeña todavía es nula.

Sea $S$ el estado después de estas columnas. Usamos los bordes $h_j$ por redondeo de $nv_j$. En cada intervalo de $2b$ pasos alrededor de un borde queremos que, antes de las columnas grandes, haya incrementos alternados uno y cero. Para obtener ese estado $S'$ hacemos dos cambios sobre $S$.

1. En esos pasos añadimos los saltos que faltan para el patrón.
2. Cada salto que sobra en esos pasos se sustituye por uno en un instante menor, elegido entre los instantes no usados ni prescritos.

Hay suficientes instantes anteriores porque $n-k$ y todos los $h_j$ son de orden $n$ y solo se modifican $O(bm)$ instantes. Se mantiene $H_{S'}\ge H_S$ fila a fila. El coste adicional $J$ es a lo sumo $2bmn$. Por COLUMNAS_RAYOS, §3, se puede ir de $S$ a $S'$ con $J$ columnas libres de un único uno. En efecto, la matriz de estos márgenes existe asignando un uno por cada posición pedida de la diferencia no negativa.

A la derecha de los grandes queremos una sucesión $B_r$ de unidades de incrementos cero o uno, con los saltos complementarios en esos mismos intervalos. Fuera de ellos elegimos los saltos disjuntos de $S'$. La suma total de $B$ debe ser
$$
 R'=R-(n-1)-J.
$$
Los saltos complementarios fijados cuestan a lo sumo $2bmn$. Para la suma restante $R''$ elegimos una cantidad acotada $a$ de nuevos saltos con longitudes de media estrictamente entre $\beta n$ y $n$, a distancia de ambos límites proporcional a $n$. Precisamos ahora cómo garantizar que haya tal entero $a$.

Aunque ya se fijó $D$, podemos aumentarlo en §5 en función de $\beta$ para que $D(1-\beta)>100(1+bm)$. Esto no cambia $\beta$ ni los bordes. Con $u=(1+\beta)/2$ tomamos $a$ el entero más cercano a $R''/(un)$. La media $R''/a$ difiere de $un$ en menos de $(1-\beta)n/4$. Para realizarla exactamente elegimos $a-2$ longitudes distintas a distancia $O(1)$ de esa media evitando las prohibidas. Las dos últimas se eligen con la suma restante y evitando también las coincidencias reflejadas. Existen a distancia $O(1)$ de la media pues solo hay un número acotado de prohibiciones en esa región. Son mayores que $k$, por lo que no chocan con la parte larga del estado $S'$. Hay en particular más de dos de esas nuevas longitudes.

## 7. Las columnas grandes y el cierre

Usamos §3 con
$$
 A_r=H_{S'}(r),\qquad k_r=r-A_r-B_r .
$$
Los incrementos de $A$ y $B$ son disjuntos, así que $k_r\ge0$ y $A+k$ tiene incrementos cero o uno. En los intervalos de borde $k$ es constante y $A$ aumenta exactamente $b/2$ en cada mitad. Por las cuentas de §5 y §6, $\sum k_r=E_G=np\lambda$. Además
$$
 k_r=\min(r,n-1-k)+O(1)
$$
uniformemente porque $H_{[1,k]}(r)=(r-(n-1-k))^+$ y solo se añadieron o movieron un número acotado de saltos. Como $np\lambda/n^2\to(1-\beta^2)/2$, se deduce (3). Se aplica el lema de bandas. Añadimos al final una unidad por salto de $B$, con lo que todos los prefijos siguen siendo admisibles.

En este tramo final caben al menos $(R'-n)/2\ge V_{\rm ext}$ parejas, por la elección de $D$ y $V_{\rm ext}\le \lceil R/3\rceil$. Las fusionamos en las filas deseadas. Una fusión solo borra un corte y, si era testigo, el otro candidato a distancia cero o $w$ queda disponible como extremo de la pareja. Por tanto se conserva la ventana aunque ya no se necesite (P) después de las fusiones.

La primera parte de cada fila positiva mide al menos $w$ por el salto inicial. Permite reinsertar a los binarios. En la cadena opuesta el mayor perfil $(t_*,s_*)$, si existe, cumple $s_*=o(n)$. Colocamos primero las ternas, después los pares y al final los grupos unitarios. Los comienzos de esos grupos no unitarios se encuentran entre las últimas $o(n)$ filas en orden creciente de $r$. En todas ellas $B_r\ge2$ por las longitudes adicionales de §6. Reservamos una fusión de las dos últimas unidades en cada fila de comienzo de terna. Se puede porque $V_{\rm ext}\ge t_*$ y emparejar desde la derecha no disminuye la capacidad. Refinamos hacia atrás para los demás perfiles de esa cadena. Se pueden aplicar ambas paredes por [VIAJE_HUECOS, §3](VIAJE_HUECOS.md). El balance de COLUMNAS_RAYOS da el resultado y descarta esta sucesión de fallos.

## 8. Si toda la masa se concentra en tamaños sublineales

Quedaba $F_0=o(n^2)$ y, para cada $\zeta>0$, coste $o(n^2)$ en los activos de $s\ge\zeta n$. Podemos tomar $u'_n=o(n)$ de modo que los activos con $s\le u'_n$ tengan coste $(1/2-o(1))n^2$. Basta usar sucesivamente los cortes $n/j$ cuando el coste superior haya bajado de $n^2/j$ para ese $j$ y todos los tamaños posteriores.

Aplicamos ahora el argumento de LH con las siguientes precisiones. Conservamos los centros binarios de $s\ge2$ como columnas y retiramos los perfiles de $s\le1$ como allí. En la selección de LH, §2, usamos solo los activos de $s\le u'_n$. Hay una clase que excede $10^8 n S$ y en las escalas hasta ella hay más de $n^2/3$ de coste. Esto se debe a que las clases bajo el corte cuestan $O(nu'_n)=o(n^2)$. La cadena que se retira de la clase elegida tiene $t>0$ e incluye al principio los retirados de $s\le1$. Su máximo está en escala $S=o(n)$. Así se aplican el arranque, las reservas y el primer recorrido de LH y EH sin tocar las columnas de otras escalas.

Para el segundo recorrido usamos todas las columnas restantes por $s$ creciente. Al usar por primera vez una con $s\ge2S$, incluso si es la segunda de un cruce, ya se pagó más de $n^2/3-O(n)$ de coste. El extremo de las longitudes alcanzadas hasta entonces debe superar $2n/3+10$, pues la suma hasta ese límite es solo $(2/9+o(1))n^2$. Para las columnas siguientes se tiene siempre $t+s\le2n/3$ por $t\le s$ y $2s+t\le n$. Basta esta separación en las reglas de cruce. En detalle, en CRUCE_HUECOS, §3, las contribuciones en el extremo alto deben empezar después de los cortes bajos. En §§3.1 y 3.2 se usa $f-(t+s)\ge7$ y en §3.3 se usa $e>t+s$, también para la segunda columna. Se cumplen ambas cotas. El coste de los ajustes de cruce incluye a lo sumo un término terminal $\max s\le n/2$ y queda bajo los $17n$ previstos. En el relleno final la suma de las diferencias de los pares de huecos es a lo sumo $n/2+\max s\le n$. La estimación de capacidad de EH sigue valiendo. Con la pared de la cadena se concluye como en LH. Se descarta la última posibilidad. $\square$

**Límite.** No se cubre por este método una sucesión en que $F_0=o(n^2)$ y cada conjunto de activos de tamaños $s=o(n)$ tiene coste total $o(n^2)$. PP sirve si todos los activos tienen $s$ proporcional a $n$, con una misma cota inferior. La presencia simultánea de algunos tamaños arbitrariamente pequeños y masa despreciable en esos tamaños todavía requiere otro argumento.

[Revisión independiente](REVISION_MEZCLA_HUECOS_BANDAS.md).
