# Dos prefijos para aproximar las paredes desde cadenas distintas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos centros

Sea $N$ un matroide simple de rango tres.
Dos puntos $p,q$ reciben pesos enteros positivos propios arbitrarios.
Los $n$ puntos restantes forman $Q$ y reciben peso entero positivo común.
Suponga que $Q$ tiene rango tres.
En rango menor basta [Cubo](../h-salto/CUBO.md).

Los rayos son los grupos de $Q$ sobre rectas de un centro.
El común tiene tamaño $d$, posiblemente cero.
Llame $A$ al mayor tamaño de rayo de ambos centros.
Elija los nombres para que ese rayo salga de $p$.
Forme las listas siguientes, contando repeticiones.

- $P$ contiene los tamaños de los demás rayos de $p$.
- $S$ contiene los tamaños de los rayos de $q$ fuera del común.

Use $K\ge M$ para los dos mayores tamaños de rectas de $Q$.
Ponga $k=n-K$ y $J=M-2$.
Elija como final $L_0$ cualquier recta de tamaño $K$.
Si $A=K$, elija el rayo apartado de $p$.
Las demás rectas de $Q$ se llaman secundarias.
Para $i\ge1$ escriba
$$
 R_i=\sum_{L\ \mathrm{secundaria}} (|L|-1-i)^+,\qquad
 C_i(F)=\min\left(k,\left(\sum_{\substack{h\in F\\h\ge i+2}}h-i-1\right)^+\right).
$$
Aquí $x^+=\max(x,0)$.
Use $s=\max(\{0\}\cup\{h-2:h\in P\cup S\})$.
Entonces $s\le J$ porque todo rayo contado de tamaño mayor que dos es secundario.

**Teorema candidato a mano.**
Bastan las condiciones siguientes para Stanley en el dual de la expansión.
Para todo $1\le i\le s$ pida
$$
          R_i\ge C_i(S),\qquad R_i\ge k+C_i(P)\quad\text{si }C_i(P)>0.       \tag{1}
$$
La primera desigualdad se exige siempre.
En particular, basta $R_s\ge2k$ si $s>0$.

Los extremos de las dos primeras cadenas sirven para pegar dos paredes.
El caso de tres filas máximas para la segunda aparece en [Cuartetos H](CUARTETOS_H.md), §5.
Aquí repartimos las filas mayores entre las dos cadenas para todo $s$.
El pago adaptado conserva el presupuesto de [D′](../../continuacion-2026-11-27/informe.md), salvo un coste lineal.

## 2. Dos prefijos en el tablero de D′

Trabaje primero con peso común uno.
Hay $K$ filas de largo $k$ y una de cada largo entre uno y $k-1$.
Las necesidades iniciales son $R_i$ para $1\le i\le J$.
Una cadena contiene etiquetas positivas decrecientes estrictamente, salvo empates permitidos en $k$.
Una etiqueta en posición $i$ paga esa cantidad al nivel $i$.
Necesita una fila al menos así de larga.
En el primer nivel necesita dos.
No se repiten filas.
Las etiquetas ausentes se leen como ceros.

**Lema de los dos prefijos.**
Sea $1\le s\le J$ arbitrario y ponga $w=K-s-2$.
Existe un pago completo cuya primera cadena $\lambda$ y segunda cadena $\mu$ cumplen
$$
 \lambda_i=\min(k,R_i),\qquad
 \mu_i\ge \min\left((R_i-k)^+,\, k-(i-w)^+\right),\qquad 1\le i\le s.         \tag{2}
$$
La segunda puede estar vacía.

**Datos de D′.**
Sea $E$ el número de secundarias y $\beta_i=R_i-R_{i+1}$.
Para $1\le i\le J$, $\beta_i$ cuenta las de tamaño al menos $i+2$.
Por el Lema 1 de D′,
$$
\begin{aligned}
 & J\le\min(k-1,K-2),\qquad R_i-k\le\binom{\beta_i}2-i\beta_i,\\
 & Kk+\binom k2=E+2R_1+\sum_{i\ge2}R_i,\qquad
 E\ge\max\big(k+K-1,(K-1)(J+1)+1\big).
\end{aligned}                                                         \tag{3}
$$
Por promedio, usando $K\ge J+2$, resulta
$$
                   E\ge\lfloor k/2\rfloor+\binom J2+2J+1.              \tag{4}
$$

**Primera ronda.**
Defina
$$
 r=\max\big(\{0\}\cup\{i\le s:R_i\ge2k-i\}\big),\qquad
 w'=K-r-2,\qquad
 c_i=\begin{cases} k&i\le s,\\ k-(i-w')^+&i>s.\end{cases}
$$
Pague $\lambda_i=\min(c_i,R_i)$ con filas de largo exacto.
Es posible porque las etiquetas menores que $k$ decrecen estrictamente.
La primera vale $k$ salvo que ya termine todo en una ronda.
En esa excepción, pague la copia extra en la menor fila suficiente restante.
La primera etiqueta positiva tiene esa segunda fila porque $K\ge2$.

Llame salidas a los niveles con $R_i\le c_i$.
Sus filas son reservas.
Para los otros niveles el pago es regular.
Los positivos pendientes $\nu_i=(R_i-c_i)^+$ forman un prefijo estrictamente decreciente.
En efecto, si $\nu_i>0$ entonces $R_i>k-i$.
Por (3) se tiene $\beta_i\ge2i+1$.
Para $1\le v\le 2i$ vale $\binom v2-iv\le-i$.
Por tanto $R_{i-1}-R_i\ge2i+1$ si $i>1$, mientras $c_{i-1}-c_i\le i$.

**Segunda ronda.**
Suponga que queda un prefijo positivo hasta $p'$.
Sean $f_0\ge f_1\ge\cdots$ las filas libres.
Como se retiraron $J+1\le K-1$ filas, $f_i\ge k-i$ hasta $J$.
Además
$$
                    f_i\ge k-(i-w)^+\quad(0\le i\le r).                \tag{5}
$$
En efecto, si $r\le w$, entonces $w'\ge s$.
La primera cadena retira hasta $w'+1$ copias de $k$.
Quedan al menos $r+1$.
Si $r>w$, las etiquetas posteriores a $s$ valen a lo sumo $k-(r-w)-1$.
Antes de ellas se retiraron $s+1$ filas.
Aun retirando las mayores, quedarían $w+1$ copias de $k$ y los largos siguientes.
Esto da (5).
También $f_0-f_1\le1$ cuando $r>0$.
Si queda una sola copia de $k$, necesariamente $s=K-2$.
Las primeras $s+1$ filas medían $k$.
En ese caso no hay niveles posteriores a $s$.

Los niveles $1,\ldots,r$ están activos porque $R_i\ge2k-i$ en ese tramo.
Pague
$$
                   \mu_i=\min(f_i,\nu_i)\quad(1\le i\le r)
$$
retirando precisamente $f_0,\ldots,f_r$ si $r>0$.
Hasta $r-1$ se paga $f_i$.
En efecto, si $r\ge2$, entonces $\beta_r\ge2r+1$ porque $\nu_r>0$.
Por tanto $\nu_{r-1}\ge k-r+2r+1>k$.

Para $i>r$ use la regla comprimida de D′.
Las ofertas son
$$
                     u_i=\min(k,f_{p'}+p'-i).
$$
Pague $u_i$ si $\nu_i\ge u_i$, retirando $f_i$.
Estos pagos son regulares.
Los demás niveles salen pagando $\nu_i$ con la menor fila suficiente libre.
En caso de $r=0$ use D′ completo, duplicando la fila del primer nivel.
El nivel $r>0$ sale si $\nu_r<f_r$ y en otro caso es regular.

Las ofertas cumplen $k-i\le u_i\le f_i$.
Hasta $r$ las etiquetas positivas decrecen estrictamente salvo empates en $k$.
En los niveles posteriores los restos estrictamente decrecientes y las ofertas prueban lo mismo.
En efecto, las ofertas bajan cero o uno, así que las salidas forman un sufijo.
Si $r>0$, el primer pago posterior es a lo sumo $f_{r+1}$ y $\nu_{r+1}$.
Si $\mu_r=f_r$ basta comparar las filas libres.
Si $\nu_r<f_r$, entonces $\nu_{r+1}<k-r-1$ siempre que siga activo.
Para esto use $\beta_{r+1}\ge2r+3$ y $c_r-c_{r+1}\le r+1$.
Así $\nu_r-\nu_{r+1}\ge r+2$.
Todos los niveles posteriores salen y las etiquetas conservan el orden.
Cada salida ordinaria podría usar $f_i$.
Elegir la menor suficiente preserva la factibilidad por intercambio.

Si $r<s$, entonces $\nu_{r+1}<k-r-1$ por definición de $r$.
Por tanto todos los niveles siguientes salen.
Junto con (5) esto prueba (2).

**Rondas posteriores.**
Siga con D′ ordinario.
Al comienzo de cada ronda exija $p'+1$ filas para $p'$ niveles activos.
Las §§3–4 prueban que las demandas conservan el orden y nunca faltan filas.

## 3. Diferencias de necesidades

Usamos inducción hasta un supuesto primer fallo por falta de filas.
Solo necesitamos considerar $i\ge2$ cuyo resto siga positivo.
Cuente los pagos regulares inferiores a $k$ ya hechos en $i$.
Sea $l$ su cantidad tras excluir la primera ronda.
Considere uno de esos pagos.
Si faltaban $a$ de ellos, incluyendo el actual, vale al menos
$$
                       1+(i+1)(a-1).
$$
En efecto, si vale $u<k$, quedaban a lo sumo $i+u$ filas.
Para la oferta comprimida esto se sigue de $p'+f_{p'}=i+u$.
Para la segunda ronda con pago $f_i$ basta contar los largos menores que $f_i$.
Cada uno de esos pagos retiró al menos $i+1$ filas.
Así, con $v=\beta_i$,
$$
 l+(i+1)\binom l2 < R_i-c_i
          \le \binom v2-iv+i=\frac{(v-1)(v-2i)}2 .                   \tag{6}
$$
Luego $l\le v-2i$.
En efecto, sustituyendo $l=v-2i+1$ se contradice (6).
Para $a=v-2i\ge1$ la diferencia entre el lado izquierdo y el derecho,
multiplicada por dos, vale $ia^2+(4-i)a+2>0$.

La diferencia inicial $R_{i-1}-R_i$ era al menos $v$.
La primera ronda perdió a lo sumo $i$ en ella.
La segunda perdió a lo sumo $i$ porque su oferta en $i$ alcanza $k-i$.
Si perdió algo, su pago en $i$ cuenta entre los $l$.
Las restantes solo pierden uno por pago inferior a $k$.
Así la diferencia actual es al menos
$$
                       v-i-l-(i-1)\ge1 .
$$
Esto vale también antes del supuesto fallo.
En particular las necesidades positivas forman un prefijo.
El argumento permite un predecesor que acaba de agotarse por pago regular.
La desigualdad lo excluye cuando el nivel siguiente sigue positivo.
Si el predecesor salió con pago inferior, salieron todos los posteriores en esa ronda.

## 4. Filas suficientes

Este es el conteo del Lema 2 de D′ con dos cambios iniciales.
Podemos suponer que no terminamos en las dos primeras rondas.
La primera no desperdició área.

**Pagos especiales.**
Si $r>0$, los pagos iniciales de la segunda, hasta $r$, desperdician a lo sumo $r+1$.
Para $r=1$ se tiene $\nu_1\ge k-1$, por lo que bastan dos unidades.
Para $r\ge2$ se pierde $f_0-f_1\le1$ y a lo sumo $r$ por el nivel $r$.

Una fila regular de la primera ronda pudo dejar filas mayores sin usar.
Si es menor que $k$, tiene largo $k-i+w'$ para algún $i>\max(s,w')$.
Los niveles regulares forman un prefijo.
Por tanto se consumieron regularmente todas las longitudes distintas desde ese largo hasta $k-\max(0,s-w')-1$.
Antes se tomaron $\max(s,w')+1$ copias de $k$.
El número de filas mayores que pudieron quedar libres es a lo sumo
$$
          K-\max(s,w')-1+\max(0,s-w')=K-w'-1=r+1 .
$$
Cuando $r=0$ no hay fila regular inferior a $k$ en la primera ronda.
En otro caso, todas esas filas mayores se retiran en los pagos especiales.
Esto incluye las retiradas necesarias antes de cualquier salida ordinaria de la segunda ronda.
Por ello, después de los pagos especiales, ninguna fila regular retirada deja libres filas mayores.

**Conteo ordinario.**
Suponga un primer fallo con $p'$ niveles activos y $m\le p'$ filas libres.
Sea $z$ el número de reservas previas.
Cada una corresponde a un nivel salido distinto, luego $z\le J-p'$.
El nivel uno nunca salió porque todavía hay demanda.
Las filas restantes miden menos que $k$.
Si sobreviviera una copia de $k$, también sobrevivirían las menores salvo reservas.
Eso daría $m\ge k-z>p'$ por (3).

Una ronda comprimida con pagos regulares hasta $q'$ retira $f_0,\ldots,f_{q'}$.
Aquí $f$ se refiere a las filas libres de esa ronda.
Escriba $u_0=\min(k,f_{p'}+p')$ con el número de activos de esa ronda.
El desperdicio de esos pagos es
$$
                 (u_0-u_1)+\sum_{i=0}^{q'}(f_i-u_i).
$$
En la segunda ronda con $r>0$ solo se suma desde $i=r+1$.
Todos los términos $u_0-u_1$ suman a lo sumo $\lfloor k/2\rfloor$.
Cuando aparece el primer uno quedaban hasta $k$ filas, pues $p'+f_{p'}\le k$.
Desde ahí, cada ronda con ese coste retira dos filas o más.

Si $f_i>u_i$, faltan al menos $f_i-u_i$ largos entre $f_{p'}$ y $f_i$.
Esos largos son reservas previas porque $f_i$ seguía libre.
Esto vale en la segunda ronda por el conteo especial anterior.
Cargue una unidad a cada reserva usada y asóciela con $f_i$.
En una salida ordinaria de valor $v$ y fila asignada $w_0$, cargue los largos $[v,w_0)$.
Estos también son reservas previas porque se eligió la menor suficiente.
En cada reserva se asocian así filas mayores distintas.

A estas cargas añada cada par de una reserva con una fila libre mayor.
Su número $X$ satisface
$$
                  \text{área libre}=\binom{m+1}2+X,
$$
pues bajo una fila libre solo hay filas libres y reservas.

La reserva número $\ell$ recibe a lo sumo $J-\ell$ unidades, incluidos sus pares finales.
Considere la primera ronda posterior con tantas filas mayores como activos o menos.
El fallo asegura que existe esa ronda.
Antes solo pudieron cargarla otras salidas, incluidas las posteriores en su misma ronda.
Un cargo regular de una ronda posterior exigiría $f_{p'}$ inferior a la reserva.
Habría entonces a lo sumo $p'$ filas mayores, contradiciendo la elección.
Si al comienzo de la ronda elegida hay $z'$ reservas y $p''$ activos,
antes hubo a lo sumo $z'-\ell$ cargos.
Quedan hasta $p''$ filas mayores, y $z'+p''\le J$.
Esto prueba la cota.

Llame $W$ al desperdicio acumulado.
Sumando las reservas obtenemos
$$
 W+X\le r+1+\lfloor k/2\rfloor+\binom J2-\binom{p'}2 .
$$
La demanda ponderada pendiente, por (3), es el área libre más $W-E$.
Así resulta a lo sumo
$$
                r+1+\lfloor k/2\rfloor+\binom J2+p'-E\le0
$$
por (4) y $r,p'\le J$.
La contradicción prueba el lema. $\square$

## 5. Aplicación a las dos paredes

Use el lema si $s>0$.
Si $s=0$, sirven las cadenas ordinarias de D′ y no se exigen extremos.
Como en D′, §4, forme composiciones de los $k$ pisos de masas $n-j$.
La cadena de etiquetas $\gamma_i$ aporta en el piso $j$ una parte de tamaño
$$
                 1+\#\{i:\gamma_i\ge j\}
$$
mientras esa cantidad sea al menos dos.
Cuando ya no aporta, no se le reserva ninguna posición.
Complete con unidades.
Tome $\lambda$ en el extremo inicial y $\mu$ en el final mientras vivan.
En el paso ordinario cada parte afectada $h$ se convierte en $h-1,1$.
La última afectada se convierte solo en $h-1$.
Si ninguna baja, se quita una unidad.
Así se conservan los extremos mientras se requieren.
Hay al menos dos partes por piso, porque toda parte mide hasta $J+1<K$.
El balance y las ventanas dan el ideal puro de $Q$ por D′.

La pared de $q$ usa como final el común, con la convención habitual para $d=0$.
La de $p$ usa como final el rayo de tamaño $A$.
En ambas ordene los rayos restantes por tamaño no creciente.
Cada rayo de tamaño $h$ produce consecutivamente los valores $h-1,\ldots,0$.
Son torres sin esquinas defectuosas de [Rayos](../../avances-2026-11-29/rayos/RESULTADO.md), §10.
Para cada valor $i+1\ge2$, su última aparición está en la posición
$\sum_{h\ge i+2}h-i-1$ de la respectiva lista, si aparece.
Hasta esa posición o hasta $k$, basta una parte extrema de tamaño al menos $i+1$.
Para los valores cero y uno basta cualquier parte.

En el lado de $q$, (1) y (2) dan $\lambda_i\ge C_i(S)$.
En el de $p$, toda la lista $P$ suma $n-A$.
Como $A\ge s+2$, se tiene
$$
           C_i(P)\le\min(k,(n-A-i-1)^+)\le k-(i-w)^+ .
$$
Por (1) y (2), $\mu_i\ge C_i(P)$.
Esto verifica la proyección en ambas paredes.
Sus largos formales son $n-d$ y $n-A$, ambos al menos $k$.
Para $d>0$ la primera alcanza la arista.
Para $d=0$ se omiten sus columnas vacías finales.
Dilate por el peso común y aplique [Cubo](../h-salto/CUBO.md)
como en [Dos bordes](DOS_BORDES.md).
Esto prueba el teorema candidato. $\square$

## 6. Planos proyectivos

En cualquier plano proyectivo de orden $m\ge3$ sirven pesos propios en dos puntos cualesquiera.
Se tiene
$$
 n=m^2+m-1,\quad k=m^2-2,\quad K=M=m+1,\quad A=m,\quad d=m-1,\quad s=m-2 .
$$
Hay $m(m-1)-1$ secundarias de tamaño $m+1$.
Las restantes son $2m$ de tamaño $m$ y una de tamaño $m-1$.
Por tanto
$$
                R_s=2(m^2-m-1)+2m=2k+2.
$$
Con la notación de [Cuartetos tardíos](CUARTETOS_TARDIOS.md) se tiene
$D_s=R_s-(m-1)\ge k$ y $D_{s+1}=m^2-m-1<k$.
Así el índice $b$ de la demanda no tiene cota en esta familia.

**Límite.**
La condición (1) puede fallar.
Tome tres rectas disjuntas de $h\ge4$ puntos cada una.
Haga pasar las prolongaciones de dos de ellas por $q$ y la restante por $p$.
Todas las otras rectas siguen siendo ordinarias.
Entonces $k=2h$, $R_{h-2}=2$ y $C_{h-2}(S)=h+1$.
Si se intercambian los centros, $C_{h-2}(P)>0$ exige también más de dos.
Este fallo del criterio no excluye otras construcciones.

## 7. Control independiente del argumento a mano

El [programa](control_prefijos_dobles.py) en Python 3 produce este [registro](prefijos_dobles.log).
Sus comprobaciones son datos y no se usan en la prueba.

Para $3\le K\le7$ y $2\le k\le10$ enumeré perfiles de tamaños secundarios.
Sus tamaños están entre dos y $K$, con alguno mayor que dos.
Sus pares suman $Kk+\binom k2$.
De 29386 listas pasaron 12402 al exigir (3).
No se requiere que existan geometrías con esos perfiles.
Para cada una usé todos los índices $1\le s\le J$.
En 36444 ejecuciones se comprobaron (2), los pagos, sus capacidades y las cadenas.
En 52 hubo alguna fila regular inferior a $k$ en la primera ronda.
En 1695 la segunda ronda pagó menos que $f_r$ en un nivel $r>0$.

También comprobé los perfiles proyectivos numéricos de órdenes 3 a 42.
No supuse la existencia de planos de esos órdenes.
Hasta orden 18 construí además las composiciones y comprobé las ventanas y ambas torres.
Se revisaron así 2072 pisos.
