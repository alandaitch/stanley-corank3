# Tres colas y dos puntos de pesos propios

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y notación

**Teorema candidato asistido por cómputo.**
En un matroide simple de rango tres distinga dos puntos $p,q$.
Expanda esos puntos con dos pesos enteros positivos arbitrarios.
Expanda los demás con un peso entero positivo común cualquiera.
Entonces el vector $h$ del dual es una O-sucesión pura.

Se trabaja con peso uno fuera de los dos centros distinguidos.
La dilatación al peso común se hace al final.
Sean $Q$ la restricción sin ambos centros y $n$ su número de puntos.
Suponemos rango tres en $Q$ por [Cubo](../h-salto/CUBO.md).
Usamos [Dos colas](DOS_COLAS.md), [Torres por corridas](TORRE_POR_CORRIDAS.md) y [Dos prefijos](PREFIJOS_DOBLES.md).
Los abreviamos DC, TC y DP.

Conserve las convenciones del §1 de DC.
Los dos mayores tamaños de rectas en $Q$ son $K\ge M$, contando repeticiones.
Ponga $k=n-K$ y $J=M-2$.
Las rectas de cada centro parten $Q$ en rayos, permitiendo tamaños uno.
Elija $p$ con un rayo de tamaño máximo $A$ entre ambos centros.
Sea $P$ la lista de sus otros tamaños.
Sea $S$ la lista correspondiente a $q$, excluyendo el rayo común.
Si $A=K$, tome ese rayo apartado como recta final $L_0$.
En otro caso elija para $L_0$ cualquier recta de tamaño $K$.
Las $E$ rectas secundarias son todas las de $Q$ salvo $L_0$.

Para cualquier lista $F$ ponga
$$
 U_j(F)=\sum_{h\in F}(h-j)^+,\qquad c_j(F)=\#\{h\in F:h>j\}.
$$
Para $i\ge1$ use las demandas
$$
 R_i=\sum_{L\ \mathrm{secundaria}}(|L|-i-1)^+,\qquad
 D_i=R_i-U_{i+1}(P),\qquad Y_i=D_i-U_{i+1}(S).
$$
Las rectas de tamaños al menos dos de ambas listas son secundarias distintas.
Por eso $Y_i$ corresponde a una lista restante de rectas, llamada $Y$.
Use $s,t,u$ para los máximos tamaños menos dos en $S,P,Y$, respectivamente.
Incluya siempre cero en esos máximos.
En particular $J=\max(s,t,u)$.
Ponga $b=\max(\{0\}\cup\{i:D_i\ge k\})$.

Suponemos que falla (1) de DC en $\chi>b$.
De lo contrario ya tenemos el resultado.
Suponemos además $b\ge4$ por [Cuartetos tardíos](CUARTETOS_TARDIOS.md) y sus antecedentes.
Así
$$
 c_{\chi+1}(S)\ge2,\qquad Y_{\chi+1}>0,\qquad s\ge\chi,\quad u\ge\chi+1 .
$$
En particular $J\ge6$.

El tablero de DP tiene $K$ filas de largo $k$.
Tiene también una fila de cada largo inferior positivo.
Recordamos las relaciones de DP, (3),
$$
 \begin{aligned}
 J&\le\min(K-2,k-1),\qquad E\ge\max(k+K-1,(K-1)(J+1)+1),\\
 Kk+\binom k2&= E+2R_1+\sum_{i\ge2}R_i.
 \end{aligned}                                                       \tag{1}
$$
Para demandas $H_i$ de cualquier sublista de secundarias vale
$$
 H_i-k\le\binom v2-iv,\qquad v=H_i-H_{i+1}.                            \tag{2}
$$
En efecto, cada recta activa aporta al menos $|L|-1$ puntos fuera de $L_0$.
Los puntos repetidos cuestan hasta uno por pareja de rectas.
Si $H_i\ge k$ entonces $v\ge2i+1$.

## 2. Una tercera cadena

Ponga
$$
 \beta_i=Y_i-Y_{i+1},\qquad e=\min\{i\ge1:\beta_i\le i\}.
$$
Se cumple $b<e\le\chi$.
En efecto, para enteros $h\ge0$ vale
$$
        (i+1)\left\lceil h/(i+2)\right\rceil\le h+i.
$$
Así $\beta_\chi<\chi$ por el fallo de DC.
Para la otra dirección, con $v=\beta_i$ y $c=c_{i+1}(S)$ se tiene
$$
 D_i-k\le\binom v2-iv+(v-i)c.                                        \tag{3}
$$
Aquí los rayos de $S$ son disjuntos entre sí en la cuenta de (2).
Para $i\le b$ se tiene $v>0$ y $D_i\ge k$.
Por ello $v>i$.

Reserve para la tercera cadena al menos
$$
 h_i=\begin{cases}Y_e+e-i&i<e,\\Y_i&i\ge e.\end{cases}
$$
En $i<e$ se cumple $\beta_i\ge e$.
Así $Y_i\ge h_i$ y la diferencia decrece en saltos de al menos $i$.
Se tiene también
$$
             h_1\le k-2e-1.                                         \tag{4}
$$
En efecto, use las $\beta_e=v$ rectas activas y dos rayos de $S$ activos.
Por el mismo conteo,
$$
           k-Y_e\ge ev-\binom v2+2(e+1-v)\ge3e.
$$
La última desigualdad vale en $1\le v\le e$ por concavidad y $e\ge5$.

Ponga
$$
 a=\max(\{0\}\cup\{i:D_i-h_i\ge k\}).
$$
Se tiene $0\le a\le b<e$.
Para $i\ge e$ se usa $D_i-h_i=U_{i+1}(S)$.
Si esta cantidad es positiva, vale a lo sumo $k-i$.
En efecto, cada rayo activo tiene al menos $|L|-1$ puntos exteriores a $L_0$.
Como son disjuntos, basta descontar $i$ por cada uno.
Lo mismo vale para $P$, con la mejora de DC, (2),
$$
               U_{i+1}(P)\le k-i-1\quad\text{si es positivo}.         \tag{5}
$$

Por encima de $a$ pague las tres colas
$$
 \lambda_i=D_i-h_i,\qquad \mu_i=U_{i+1}(P),\qquad \nu_i=h_i.           \tag{6}
$$
Omita los ceros terminales.
Las tres listas positivas decrecen estrictamente y están por debajo de $k$.
Por debajo o en $a$ pague $\lambda_i=k$.
Cada pago positivo pide una fila de largo al menos igual al pago.
El primero de cada cadena pide dos.
Cada fila se usa una sola vez.
Las colas usan las menores filas suficientes libres.

**Lema de capacidad.**
Ponga $w=K-\max(s,t)-2$.
Para $a>0$ quedan suficientes filas tras (6) y el prefijo de $\lambda$.
Las mayores $f_0,\ldots,f_a$ satisfacen
$$
 f_i\ge k-(i-w)^+ \quad(0\le i\le a).                                \tag{7}
$$
Además, tras retirar esas $a+1$ filas quedan otras $a+1$ de largo superior a $h_{a+1}$.
Para $a=0$ caben también los pedidos duplicados.

**Prueba.**
Agregue a las tres colas simples tres grupos auxiliares de $a+1$ pedidos.
El primero pide $k$, el segundo los largos de (7).
El tercero pide $h_{a+1}+1$.
Si $a=0$ esto cubre las duplicaciones.
Basta comparar las cantidades de pedidos y filas desde cada largo $x$.
Una asignación factible permite atender cualquier pedido en la menor fila suficiente por intercambio.
Y si se atienden las colas de ese modo, las mayores filas cubren los auxiliares.

Una $L_0$, un rayo máximo de $S$ y una recta máxima de $Y$.
Añada un rayo máximo de $P$ si $t\ge e$.
Si no, añada otro rayo de $S$ de tamaño al menos $e+2$.
Restando hasta seis intersecciones resulta
$$
                         k\ge s+u+\max(t,e).                          \tag{8}
$$
Para $x\le K-3$ los pedidos totales son a lo sumo $s+u+\max(t,a)+3$.
Hay $K+k-x\ge k+3$ filas suficientes.

Sea ahora $x\ge K-2$ y ponga $y=k-x$.
Si $x\le h_{a+1}+1$, entonces $y\ge2e$ por (4).
Para $\lambda,\mu$ un pedido desde $x$ en $i\ge e$ exige dos rayos activos.
En efecto un solo rayo aporta a lo sumo $K-i-1$.
Con dos activos, descontando $i$ por cada uno, el pedido no supera $k-2i$.
Por tanto $i\le y/2$, lo que vale también para $i<e$.
Ambas colas suman hasta $y-2a$ pedidos desde $x$.
La de $\nu$ suma hasta $u-a-1$, pues $h_u=\beta_u\le e<K-2$.
Incluidos los auxiliares alcanzan $y+u+2\le y+K$ filas.

Si $x>h_{a+1}+1$, no piden nada $\nu$ ni su grupo auxiliar.
Para $y\ge a$ quedan hasta $s-a$ pedidos de $\lambda$ fuera de su prefijo.
Hay hasta $(y-a-1)^+$ de $\mu$ por (5).
Incluidos los dos grupos restantes no se pasa de $K+y$.
Si $y<a$, no hay pedidos de la cola de $\mu$.
En la de $\lambda$ hay hasta uno.
Para verlo, en $a+2\le i<e$ ya se descontó al menos $e-1$ desde $a+1$.
Para $i\ge e$ se tiene la cota $k-i$.
Con los auxiliares basta $1+(a+1)+(w+1+y)\le K+y$.
Aquí se usa $\max(s,t)\ge e\ge a+1$.
Esto prueba el lema. $\square$

## 3. Las dos rondas adicionales y las paredes

Con $a=0$ terminan todos los pagos en (6).
En otro caso retire las $a+1$ copias de $k$ del prefijo de $\lambda$.
Numere las filas libres $f_0,f_1,\ldots$ de mayor a menor, como en (7).

**Primera ronda adicional.**
Pague
$$
       \mu_i=\min(f_i,R_i-k-h_i),\qquad 1\le i\le a.
$$
La segunda entrada es $U_{i+1}(P)+D_i-k-h_i\ge U_{i+1}(P)$.
Si excede estrictamente $f_i$, llame regular al pago y retire $f_i$.
Los regulares forman un prefijo hasta $r$, admitiendo $r=0$.
En efecto, la segunda entrada baja al menos $2a$ en cada paso anterior.
Esto usa (2) para $D_a\ge k$ y el salto unitario de $h$.
Las filas consideradas están entre $k-a$ y $k$.
Si $r>0$ retire también $f_0$.

Para las salidas use las menores filas suficientes.
Duplique todo pago positivo en $i=1$.
Omita ceros.
Las propias filas $f_i$ habrían alcanzado, y la elección voraz conserva esa factibilidad.
Las etiquetas bajan estrictamente salvo posibles empates en $k$.
Si hay cola superior de $\mu$, ambas entradas en $a$ superan $\mu_{a+1}$.
Esto usa (5), (7) y el descenso de $U_{i+1}(P)$.

**Segunda ronda adicional.**
Ponga
$$
                N_i=R_i-k-\mu_i\ge h_i\qquad(1\le i\le a).
$$
Estos números decrecen estrictamente.
Dentro del prefijo regular anterior la diferencia es al menos $2a+1-a$ por (2).
En el sufijo se tiene $N_i=h_i$, lo que también resuelve el enlace.

Sean $f'_0,\ldots,f'_a$ las mayores filas libres.
Todas superan $h_{a+1}$ por el lema, pues se retiraron hasta $a+1$ filas.
En particular $f'_i\ge h_i$, porque debajo de $k$ los largos no se repiten.
Llame $l$ al mayor índice con $N_i>f'_i$, o cero si falta.
Entonces $l\le r$.
Si $l>0$ pague regularmente
$$
               \nu_i=\min(k,f'_l+l-i)\qquad(1\le i\le l)
$$
retirando $f'_0,\ldots,f'_l$.
Estos pagos son estrictamente inferiores a las necesidades por descenso desde $l$.
Para $l<i\le a$ use $\nu_i=N_i$.
Estas salidas usan las menores filas suficientes, duplicando en $i=1$ cuando corresponda.
Se mantiene la factibilidad pues $N_i\le f'_i$ en el sufijo.
Las etiquetas decrecen estrictamente salvo empates en $k$.
En el enlace se usa $N_{l+1}\le f'_{l+1}\le f'_l$ si $0<l<a$.
Todas las etiquetas superan $h_{a+1}$.
Si $l=0$ ya terminan los pagos.

**Pared de $q$.**
El extremo inicial de cada composición usa la primera cadena $\lambda$.
La torre de TC, §2, emplea la lista $S$.
Para $i=j-1>a$ el ajuste de TC usa
$$
          T_j=\lambda_i=U_j(S)+Y_i-h_i .
$$
La diferencia con $U_j(S)$ se anula desde $e$.
Para $i<e$ baja al menos $i=j-1$ hacia el siguiente nivel.
Por tanto se cumple la hipótesis del ajuste de TC, §3.
Esto usa $j\lceil z/(j+1)\rceil\le z+j-1$ para $z$ entero no negativo.
Para $i\le a$ basta el descenso completo porque $\lambda_i=k$.

**Pared de $p$.**
El extremo final usa la segunda cadena $\mu$ y lista $P$.
En $i=j-1>a$ hay ajuste con $T_j=\mu_i=U_j(P)$.
En las salidas de la primera ronda adicional use
$$
             T_j=U_j(P)+D_i-k-h_i.
$$
El exceso es no negativo y baja al menos $2a$ entre salidas.
Al enlazar con $i>a$ el exceso siguiente es cero.
De nuevo vale la prueba del ajuste.
Para $i\le r$ se tienen descensos completos por (7), como en DC, §6.
En efecto $f_i\ge\min(k,n-A-j)$ porque $A\ge\max(s,t)+2$.
Las etapas sin fichas no exigen nada.

## 4. Reservas y rebaja

En adelante $1\le l\le r\le a$.
Son reservas iniciales todas las etiquetas de (6) y las salidas de ambas rondas adicionales.
Sus cantidades por cadena son
$$
 X=s-a,\qquad Z\le z-r,\quad z=\max(a,t),\qquad L=u-l,\qquad H=X+Z+L.
$$
No hay duplicaciones entre estas reservas de una misma cadena.
Todas tienen largo pedido menor que $k$, salvo posibles salidas con pago exacto $k$.
Si hay varias salidas con pago $k$, cuentan con sus multiplicidades.
Cada cadena tiene a lo sumo una salida en $k$ por descenso de las necesidades.

Sea $C$ el exceso total de filas asignadas a estas reservas sobre sus pedidos.
Tomarlas en las menores filas suficientes equivale a hacerlo antes de los retiros regulares.
En efecto, estos retiraron prefijos de filas mayores.
Ninguna fila así retirada mejora la elección posterior de un mínimo suficiente.
Por tanto DC, §2, da
$$
 C\le XZ+XL+ZL.                                                      \tag{9}
$$
Considere todos los largos enteros positivos.
Asigne cada lista en los índices pedidos entre los largos aún libres.
La segunda pierde hasta $X$ por etiqueta, la tercera hasta $X+Z$.
La asignación voraz mejora o iguala ese coste.
Al truncar en $k$ sus largos se obtiene la asignación finita, factible por construcción.

Sea $r_j$ la multiplicidad de $j$ en las tres listas reservadas.
Como en DC, (6), se tiene
$$
 m_1=0,\qquad m_{j+1}=(m_j+r_j-1)^+\ (1\le j<k),\qquad
                         \sum_{j=1}^k m_j=C.                          \tag{10}
$$
Cada pedido espera desde su largo hasta recibir una fila, posiblemente en $k$.
Los pedidos de largo $k$ no esperan.

Ponga
$$
 \begin{aligned}
 B&=D_1-D_2,\qquad
 T=2+\lfloor\sqrt{aE-1}\rfloor,\qquad W=lH+\binom l2,\\
 \delta&=\max\left(0,\left\lceil(C+T+W-E)/2\right\rceil\right).
 \end{aligned}
$$
Los §§6 y 7 justificarán
$$
 \begin{aligned}
      W+T+\lfloor(7H+5L)/6\rfloor &\le E,                              \tag{11}\\
      \delta&\le B-5-\lfloor\sqrt{2(a-1)E/3}\rfloor\quad(l\ge2).        \tag{12}
 \end{aligned}
$$
En (12) solo se requiere la desigualdad para $\delta>0$.

Las necesidades restantes son $\rho_i=R_i-k-f_i-\nu_i>0$ para $1\le i\le l$.
Rebaje el primer nivel en $\delta$.
Si $l=1$ rebaje solo $\min(\delta,\rho_1)$ y termine si se agota el nivel.
La rebaja se recuperará después de construir las composiciones.

## 5. Terminación de los pagos

En cada ronda con $v$ niveles activos pida las mayores $v+1$ filas $g_0,\ldots,g_v$.
Use D′ comprimido como en DC, §4.
Las ofertas son $d_i=\min(k,g_v+v-i)$.
Pague el prefijo que alcanza las ofertas retirando sus filas, incluyendo $g_0$ si procede.
Las demás necesidades salen con su valor exacto en las menores filas suficientes.
La primera usa dos filas.
Siempre se suprimen ceros terminales.

**Conservación del orden.**
Razonamos hasta un eventual primer fallo por falta de filas.
Para un nivel $i\ge2$ que sigue positivo use $v_i=R_i-R_{i+1}$.
Es al menos $2a+1$ por (2).
Cuente los pagos regulares inferiores a $k$ en $i$, incluidas ambas rondas adicionales.
Si son $c$, el argumento de DC, §4, da
$$
          c+(i+1)\binom c2<R_i-k\le\binom{v_i}2-iv_i .
$$
En efecto, si la etiqueta era $d<k$, había hasta $i+d$ filas libres.
Después de ese pago desaparecieron al menos $i+1$ filas.
Resulta $c\le v_i-2i$ como en DP, (6).
En la primera ronda adicional el salto entre pagos adyacentes era a lo sumo $i$.
Luego es hasta uno.
Solo hay pérdida en esta diferencia si el pago en $i$ es menor que $k$.
Antes de la rebaja queda por tanto diferencia al menos $v_i-c-(i-1)>0$.

Para $i=2$ y $\delta>0$ necesitamos otra cuenta.
Se tiene
$$
              \rho_1<aB,\qquad \rho_2<(a-1)v_2\quad(l\ge2).            \tag{13}
$$
En efecto $D_{a+1}<k+h_{a+1}$ y los saltos de $D$ no crecen al aumentar el índice.
De $D_i-k+U_{i+1}(P)$ se descuentan $f_i\ge k-i$ y $\nu_i>h_{a+1}$.
Aplique (5) para concluir.
La primera desigualdad vale también si $l=1$.

Tras las rondas adicionales considere $d$ pagos inferiores a $k$ en el nivel dos.
Si ese nivel sigue positivo, exigen
$$
              d+3\binom d2<(a-1)v_2 .
$$
Así $d\le1+\lfloor\sqrt{2(a-1)E/3}\rfloor$.
En esa frontera las rondas adicionales gastaron hasta tres.
Por (12) y $R_1-R_2\ge B$ queda diferencia estrictamente positiva.
El mismo argumento vale justo después de la rebaja.
Esto justifica el orden, incluso contra un predecesor recién agotado por pago regular.
Como las ofertas bajan cero o uno, las salidas forman sufijos.
Las etiquetas son estrictamente decrecientes salvo empates en $k$.

**Conteo hasta el fallo.**
Se aplica DC, §5, con $l$ en lugar de $b$ y las $H$ reservas iniciales.
Si fallara con $v$ niveles positivos, quedarían hasta $v$ filas libres.
No puede quedar ninguna de largo $k$.
En efecto los pagos regulares retiran prefijos y solo hubo hasta $l-v$ reservas posteriores.
Por (8) se tiene $k>H+l$, lo que dejaría más de $v$ filas.

Las reservas iniciales ya desperdiciaron $C$.
El primer retiro regular de $\mu$ añade hasta $f_0-f_1\le1$ por (7).
En el de $\nu$ se añade hasta uno entre ofertas de índices cero y uno.
Las diferencias análogas posteriores se cobran solo con pago del nivel uno inferior a $k$.
Si hay $d$ pagos así, su suma es al menos $d^2$ por DC, §5.
Por (13) todos estos términos, incluidos los dos adicionales iniciales, cuestan hasta $T$.

El resto del coste regular se carga a reservas previas intermedias, como en DP, §4.
Esto incluye la ronda de $\nu$.
Allí se comprimió desde $l$ y se retiraron las primeras $l+1$ filas.
Los largos intermedios ausentes se pueden asociar con filas mayores distintas.
En particular una reserva con cargo en esa ronda no conserva filas libres mayores.
Si faltaban largos previos al tomar una salida ordinaria, cárguense también a sus reservas.
Incluya por último los pares de cada reserva con una fila libre mayor.
Si hay $I$ pares así, el área libre es a lo sumo $\binom{v+1}2+I$.

Cada reserva inicial admite hasta $l$ cargos contando esos pares.
En efecto, al cargarse en la ronda regular de $\nu$ había hasta $l$ filas superiores.
Si no se cargó allí, use la cuenta de DC, §5.
Considere la primera ronda posterior con tantas filas superiores como activos o menos.
Antes solo pudieron cargarla salidas ordinarias, cada una restando un nivel activo.
Después ya bastan las filas superiores que quedaban.
Igualmente la reserva ordinaria número $j$ admite hasta $l-j$ cargos.
Por tanto el desperdicio más $I$ no supera
$$
                  C+T+W-\binom v2.
$$
Por (1) el margen de área es $E+2\delta$.
La rebaja truncada que agota el nivel uno no llega al supuesto fallo.
La demanda ponderada pendiente sería a lo sumo
$$
                      C+T+W+v-E-2\delta\le v,
$$
imposible porque hay $v$ necesidades positivas y la primera pesa doble.
Así terminan los pagos. $\square$

## 6. Presupuesto para recuperar parejas

En este apartado se verifica (11).
Escriba $E_0=(J+1)^2+1$.
Siempre se puede usar una de las tres filas siguientes.
$$
\begin{array}{c|cc}
 g&E\ \text{al menos}&H\ \text{a lo sumo}\\\hline
 2&E_0&3J-a-2l-2\\
 1&(J+2)(J+1)+1&3J-a-2l-1\\
 0&(J+2)^2+1&3J-a-2l
\end{array}
$$
En efecto, $H\le s+z+u-a-2l$.
Si $s+z+u\ge3J-1$ entonces $t=z\ge J-1$ pues $a\le J-2$.
El rayo apartado de $p$ tiene tamaño $A\ge J+2$ porque $\max(s,t)=J$.
Es disjunto del mayor de $P$.
Sus pares cruzados dan al menos $(J+2)(t+2)$ rectas distintas.
Junto a esos dos rayos alcanzan aun descontando $L_0$.

Para $J\ge256$ use
$$
 W\le 3Jl-5l^2/2\le 9J^2/10,\quad
 (7H+5L)/6\le13J/3,\quad T\le2+E/\sqrt J .
$$
Como $E\ge J^2$, esto da (11).

Para $6\le J<256$ usamos un control entero finito.
Basta tomar el mínimo $F$ de $E$ y el máximo $H_*$ de cada fila.
En efecto $E-\lfloor\sqrt{aE-1}\rfloor$ no decrece para $E\ge E_0$.
El programa comprueba para $1\le l\le a\le J-2$ en cada fila
$$
 lH_*+\binom l2+2+\lfloor\sqrt{aF-1}\rfloor+
 \lfloor(7H_*+5(J-l))/6\rfloor\le F .                                  \tag{14}
$$

## 7. Presupuesto para conservar las diferencias

Suponga $l\ge2$.
De (9), con $\sigma=sz+su+zu$, resulta
$$
 C+W\le \sigma-a(z+u)-r(s+u-a)+lu-\binom{l+1}2
 \le G:=\sigma-a(z+u)-2(s-a)-3.                                      \tag{15}
$$
Para (12) con $\delta>0$ basta
$$
                    G+12+\tfrac83\sqrt{aE}\le E+2B .                 \tag{16}
$$
En efecto $1+2\sqrt{2/3}<8/3$.

**Cuatro rectas si $t\ge a$.**
Use $L_0$ y una recta máxima de cada lista $S,P,Y$.
En ese orden elija $K,s+1,t,u-1$ puntos, evitando las rectas anteriores.
Cada recta pierde a lo sumo un punto por recta anterior.
Contamos las parejas entre grupos diferentes.
Suman
$$
                K(s+t+u)+\sigma-s+u-1.
$$
Cada secundaria tiene presupuesto uno, o seis si está entre las $B$.
Fuera de las cuatro elegidas, una recta tiene hasta un punto por grupo.
Así cubre hasta seis parejas.
Las de tamaño dos cubren hasta una.
Los otros rayos de $P$ no tocan al rayo elegido de $P$.
Por eso cubren hasta tres parejas, y para exceder una necesitan tocar $L_0$.
A lo sumo $K$ de esos rayos pueden hacerlo.
Su exceso total no supera $2K$.

Ninguna pareja contada está en $L_0$.
En la recta de $S$ quedan hasta $s+1$ parejas, con presupuesto seis.
En la de $P$ quedan hasta $2t+1$, con presupuesto uno.
En la de $Y$ quedan hasta $3(u-1)+3$, con presupuesto seis.
En efecto solo pueden añadir un punto por cada grupo anterior.
No tocan grupos posteriores.
Como $s\ge5$ y $u\ge6$, el exceso conjunto es hasta $s+2t+3u-11$.
Por tanto
$$
 E+5B\ge K(s+t+u-2)+\sigma-2(s+t+u)+10
 \ge F_4:=J(s+t+u-2)+\sigma+6 .
$$
Para el lado derecho de (16) podemos usar $(3E+2F_4)/5$.

**Tres rectas si $t<a$.**
Use solo los grupos en $L_0,S,Y$, con $K,s+1,u$ puntos.
Hay $K(s+u+1)+su+u$ parejas.
El presupuesto por secundaria es uno, o tres si cuenta en $B$.
Los otros rayos de $P$ cuestan nuevamente hasta $2K$ adicionales.
Las rectas elegidas de $S,Y$ contienen hasta $s+1$ y $2u+1$ parejas respectivamente.
Su exceso es hasta $s+2u-4$.
Resulta
$$
 E+2B\ge F_3:=(J+2)(s+u-1)+su-s-u+4.
$$
Podemos usar $(2E+3F_3)/5$ en (16).

**Verificación de (16).**
En ambos casos reemplace $E$ por $E_0$ en la comparación con los promedios.
Es suficiente por monotonía porque $4\sqrt{a/E_0}/3\le2/5$.
Esto usa $a\le J-2$ y $J\ge6$.
Para $6\le J<256$ el programa verifica ambas desigualdades con aritmética entera.
Solo hace falta probar extremos en
$$
 s\in[\max(5,a+1),J],\qquad u\in[\max(6,a+2),J],\qquad t\in[a,J]
$$
para $2\le a\le J-2$.
En el caso de tres rectas se toma $z=a$ y no se usa $t$.
Las expresiones antes de elevar al cuadrado son afines en cada variable por separado.

Para $J\ge256$ vale
$$
                      \tfrac83\sqrt{aE_0}< J^2/5 .
$$
Con tres rectas,
$$
 \frac{2E_0+3F_3}5-su-a(s-a)
 \ge \frac{2J^2+3J(s+u)-2su}5-a(s-a)\ge \frac{2J^2}5.
$$
Se usó $a(s-a)\le s^2/4$.
Esto basta porque $G=su+a(s-a)-2(s-a)-3$.

Con cuatro rectas,
$$
 \frac{3E_0+2F_4}5-\sigma
 \ge \frac{3J^2-\sigma}5
 \ge \frac J5(3J-s-t-u).
$$
En efecto $J(s+t+u)\ge\sigma$.
Sumando $a(t+u)+2(s-a)-9$ se llega al menos a
$$
                2J\min(a,J/5)+2(J-a)-9.
$$
Para $a>J/5$ esto supera $J^2/5$.
En otro caso supera $8\sqrt a(J+2)/3$ porque $8\sqrt a/3\le4(a+1)/3$.
Así queda (16). $\square$

## 8. Dos corridas de unidades

Solo hace falta recuperar parejas cuando hubo rebaja.
Forme las composiciones de DP, §5, con $\lambda$ primero, $\nu$ segundo y $\mu$ último.
Las demás cadenas se ubican entre $\nu$ y $\mu$.
Cada etiqueta $j<k$ de una cadena corresponde a una pérdida sobre el paso $j$.
El tamaño de esa parte baja en uno.
Al llegar a uno pasa al conjunto de unidades.
Las pérdidas especiales son las correspondientes a las $H$ reservas iniciales.
Estas nunca son etiquetas del primer nivel porque $l\ge1$.

Puede elegirse cualquier parte afectada como pivote.
Se acorta sin soltar unidad.
Las afectadas anteriores se parten en $h-1,1$.
Las posteriores se parten en $1,h-1$.
También puede usarse como pivote una unidad, que se borra.
Los cortes antes del pivote permanecen, y los posteriores se trasladan en menos uno.
Cada corte nuevo de una partición tiene testigo en el extremo antiguo correspondiente.
Si no hay pérdidas se borra una unidad.
Existe por la capacidad del piso siguiente.
Así se conservan las ventanas y los extremos mientras hagan falta.

**Seguimiento de unidades.**
Se pueden marcar $m_j$ unidades en el piso $j$ en dos corridas.
La primera, de cantidad $A_j$, está entre $\lambda$ y $\nu$.
La segunda, de cantidad $B_j$, está inmediatamente a la derecha de $\nu$.
En el primer tramo solo hay unidades.
Se permiten unidades no marcadas.
Las marcas se pueden reelegir para que sean consecutivas dentro de cada tramo.
Después de desaparecer $\nu$, ambos tramos quedan contiguos.
Entonces se puede repartir libremente el total entre ambas cantidades.

En cada paso $j<k$ use las reglas siguientes.
Inicialmente no hay marcas.
Se omiten los subíndices de $A_j,B_j$.

- Con $r_j=3$ tome pivote $\mu$.
  Aumentan $A,B$ en uno cada una.
- Con $r_j=2$ tome la última pérdida especial como pivote.
  Aumenta $A$ si pierde especialmente $\lambda$, y en otro caso $B$.
- Con $r_j=0$ baje una cantidad positiva a elección si la hay.
  Si debe borrarse una unidad, bórrela del tramo elegido.
  Si hay pérdidas regulares se puede simplemente desmarcar.
- Con $r_j=1$ se pueden mantener las dos cantidades.
  Use pivote en la pérdida especial e ignore unidades sobrantes.

Hay una opción adicional en el último caso cuando ambas cantidades son impares.
Si pierde especialmente $\lambda$, use una unidad del segundo tramo como pivote.
Aumenta $A$ en uno y puede disminuir $B$ en uno.
Si pierde especialmente $\mu$, tome ese mismo pivote $\mu$.
Podemos disminuir $A$ en uno y aumentar $B$ en uno.
En efecto, si también pierde $\nu$, esta emite una unidad al segundo tramo.
Solo hace falta desmarcar una unidad del primero.
Si $\nu$ sigue presente e intacta, deslícela una posición a la izquierda.
Hay una unidad inmediatamente anterior porque $A>0$, aunque esa unidad no estuviera marcada.
Toma esa unidad y deja una a su derecha.
Sus dos cortes trasladados tienen los antiguos como apoyos.
El extremo antiguo derecho también queda como corte tras la unidad nueva.
Así se puede pasar de dos cantidades impares a dos pares en ambos casos.

**Pérdida de paridad.**
Llamemos pérdida a la suma de las cantidades de corridas impares sobre los pisos.
Afirmamos que puede hacerse a lo sumo
$$
                             (7H+5L)/6.                              \tag{17}
$$
Quite primero los pasos con una sola pérdida especial y correspondiente a $\nu$.
En ellos se mantienen las cantidades.
Suprimir el estado repetido ahorra como máximo dos por paso.
Son hasta $L$ pasos.
Sea $H'$ la suma de $r_j$ para los pasos restantes con $j<k$.
Basta la cota $7H'/6$ para esta secuencia reducida.
En efecto, cada paso retirado se vuelve a insertar sin alterar las demás elecciones.

Agregue al final pasos de baja hasta volver a cero.
Descarte las permanencias en cero sin pérdidas especiales.
Descomponga en excursiones de cero al siguiente cero.
Incluya las permanencias en cero con $r_j=1$ como excursiones.
Cada excursión cuenta el cero inicial pero no el final.
En cada paso vale $m_{j+1}-m_j=r_j-1$ con la numeración actualizada.
Por ello la duración de cada excursión es la suma de sus $r_j$.

En una excursión llame buenos a los estados con ambas cantidades pares.
Llame malos a los estados con ambas impares.
En los demás estados el total es impar y se pierde uno.
Al bajar, quite de una cantidad impar si existe.
Al mantener un estado malo transfiera una unidad como se explicó.
En otros mantenimientos conserve ambas cantidades.

Mire dos estados sucesivos de total par, omitiendo los intermedios de total impar.
Si el primero es malo y se baja inmediatamente, puede evitarse llegar mal al segundo.
En efecto, cabe elegir cuál cantidad queda impar al bajar.
En totales impares intermedios los mantenimientos conservan esa elección.
Los aumentos dobles intercambian cuál es impar.
Al volver al total par, una baja quita la unidad impar.
Si se vuelve subiendo en uno, anticípese a la cantidad que va a aumentar.
Elija desde la primera baja que llegue impar a ese paso.
Son elecciones locales hasta la siguiente visita a total par.

Por tanto, dos estados malos sucesivos en esta lista exigen subir al menos dos.
Además necesitan un total impar intermedio.
Un aumento directo de dos vuelve pares ambas cantidades.
Y las únicas transiciones de total par a otro par inferior terminan bien.

Sean $g,b'$ los números de buenos y malos.
Contamos cíclicamente las transiciones entre estados pares, identificando el cero final con el inicial.
Sean $d$ las de malo a malo y $r'$ las de bueno a bueno.
Entonces $b'-g=d-r'$.
Hay $U\ge d$ transiciones ascendentes y a lo sumo $g$ descendentes.
Cada descenso mide dos y cada ascenso al menos dos.
Por tanto hay al menos $U$ descensos.
Las transiciones directas, de un solo paso, son ascensos o mantenimientos.
Hay hasta $U-d$ ascensos directos.
Los mantenimientos directos terminan bien, así que hay hasta $g-U$.
La duración total de la excursión es al menos
$$
          2(g+b')-(g-d)=3g+3d-2r'\ge6(d-r')=6(b'-g).
$$
La pérdida es esa duración más $b'-g$.
Esto da la cota $7H'/6$ sumando excursiones, y prueba (17).

**Recuperación.**
Por (10) la suma de unidades marcadas es $C$.
La capacidad en parejas es la mitad de $C$ menos la mitad de la pérdida.
Por (11) alcanza para $\delta$ parejas, ya que la capacidad es entera.
Fusione tantas parejas disjuntas como indique la rebaja realmente usada.
Se recupera exactamente el primer nivel.
Solo se quitan cortes aislados, conservando al menos un testigo de cada corte posterior.
Es la operación de [Parejas tardías](PAREJAS_TARDIAS.md), §2.

Las partes no superan $J+1<K$.
Por ello quedan al menos dos partes en cada piso.
El balance y las ventanas dan el ideal puro para $Q$.
Las fusiones no alteran extremos de tamaño al menos dos.
Los extremos de tamaño uno solo pueden crecer.
Así persisten las coberturas y coincidencias de las dos torres de §3.
Sin rebaja se usan directamente las composiciones de DP, incluso si falta $\mu$.
Con el final común para $q$ y el rayo apartado para $p$, aplique DC, §6.
Si el rayo común es vacío, suprima su tramo en la torre de $q$.
Es la convención de DP, §5.
La dilatación y el pegado de Cubo concluyen la prueba. $\square$

## 9. Controles y alcance

**Parte asistida por cómputo.**
El [programa de desigualdades](control_tres_colas.py) implementa los dos controles finitos.
Véase su [registro](tres_colas.log).
En (14) se verificaron 8193375 casos.
El margen mínimo es uno, alcanzado con $(J,g,a,l)=(8,2,4,4)$.
Para (16) hubo 127500 pruebas con tres rectas y 255000 con cuatro.
Esos totales incluyen repeticiones en intervalos reducidos a un punto.
En ambos casos se usó cinco veces la diferencia sin la raíz.
Se comprobó su signo antes de comparar nueve veces su cuadrado con $1600aE_0$.
También se usan los resultados citados con sus propias verificaciones.
Los argumentos restantes de esta nota son a mano.

**Datos ilustrativos.**
El [segundo programa](control_cadenas_triples.py) usa los programas de DP y TC.
Su [registro](cadenas_triples.log) es independiente del control deductivo.
Se verificaron las ventanas de las composiciones, el balance y las torres.
Los primeros treinta casos usan el segundo ejemplo de DC, §7.
El plano tiene orden $q$ en $\{7,11,13,17,19\}$.
Las cuatro rectas iguales tienen $h$ entre $q+4$ y $q+9$.
La quinta tiene $h+1$.
Resultaron 8754 pisos, sin rebajas.

Otros 28 perfiles aritméticos usan cuatro secundarias de tamaño $K=J+2$.
Una pertenece a $P$, dos a $S$ y otra a $Y$.
Las demás miden dos o $b+2$ para un parámetro entero $4\le b\le9$.
No se supone que esos datos provengan de geometrías.
En 4557 pisos hubo 5355 parejas de recuperación.
Además se comprobaron las paridades de las $8^6$ secuencias de pérdidas de seis pasos.
El deslizamiento de $\nu$ se ensayó con las etiquetas $(4,1),(4,1),(4,2,1)$.
Se tomaron $k=4$, $K=7$ y una pareja de recuperación.
