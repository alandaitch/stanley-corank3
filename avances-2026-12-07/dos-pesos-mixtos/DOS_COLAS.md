# Dos colas de etiquetas y parejas en las posiciones de solapamiento

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Una condición en un solo extremo

Conserve las hipótesis de [Torres por corridas](TORRE_POR_CORRIDAS.md), en adelante TC.
En un matroide simple de rango tres dos puntos $p,q$ reciben pesos enteros positivos propios.
Los $n$ puntos restantes forman $Q$ y reciben peso entero positivo común.
Trabajamos con $Q$ de rango tres.
Si el rango es menor basta [Cubo](../h-salto/CUBO.md).

Entre las rectas de $Q$ use los dos mayores tamaños $K\ge M$, contando repeticiones.
Ponga $k=n-K$ y $J=M-2$.
Llame rayos a los grupos de $Q$ formados por las rectas de cada centro.
Elija los nombres para que un rayo máximo de ambos centros salga de $p$.
Su tamaño es $A$.
La lista $P$ contiene los tamaños de los demás rayos de $p$.
La lista $S$ contiene los de $q$ fuera del común.
Si $A=K$, el rayo apartado es la recta final $L_0$ en $Q$.
En otro caso elija como final cualquier recta de tamaño $K$.
Las secundarias son todas las demás rectas de $Q$.
Llame $E$ a su cantidad.
Use las demandas
$$
\begin{aligned}
 U_j(F)&=\sum_{h\in F}(h-j)^+,\qquad c_j(F)=\#\{h\in F:h>j\},\\
 R_i&=\sum_{L\ \mathrm{secundaria}}(|L|-i-1)^+,\qquad
 D_i=R_i-U_{i+1}(P),\qquad Y_i=D_i-U_{i+1}(S)\qquad(i\ge1).
\end{aligned}
$$
Los rayos no unitarios de $P$ y $S$ son secundarias distintas.
Así $D_i$ e $Y_i$ provienen de listas de rectas.
Ponga
$$
             b=\max(\{0\}\cup\{i:D_i\ge k\}),\qquad
             s=\max(\{0\}\cup\{h-2:h\in P\cup S\}).
$$

**Teorema candidato a mano.**
Para Stanley en el dual de la expansión basta la condición siguiente.
Si $i>b$ y $c_{i+1}(S)>0$, pida
$$
      Y_i\ \ge\ (i+1)\min\left(c_{i+1}(S)-1,
                               \left\lceil\frac{Y_{i+1}}{i+2}\right\rceil\right).
                                                                     \tag{1}
$$
Basta que $q$ tenga hasta un rayo mayor que $b+2$ fuera del común.
También basta que las secundarias restantes tras quitar ambos grupos midan a lo sumo $b+3$.

Si $s\le b$, ya sirve TC.
Para $b\le1$ sirve [Salto extremo](SALTO_EXTREMO.md).
En adelante
$$
                  2\le b<s\le J\le\min(K-2,k-1).
$$
El método usa dos cadenas, una en cada extremo.
Se reservan simultáneamente las etiquetas de ambas por encima de $b$.
El coste de estas reservas se recupera parcialmente con parejas tardías.

## 2. Las dos colas

Use peso uno en $Q$.
Seguimos [Dos prefijos](PREFIJOS_DOBLES.md), en adelante DP.
El tablero tiene $K$ filas de largo $k$ y una de cada largo inferior positivo.
Cada cadena paga una etiqueta en cada nivel que cubre.
Necesita una fila suficiente por etiqueta y una segunda para la primera.
Las etiquetas positivas decrecen estrictamente, salvo empates en $k$.

Ponga $w=K-s-2$.
A la primera cadena $\lambda$ asígnele $k$ en los niveles uno a $b$.
Esto usa $b+1$ filas de largo $k$.
En los niveles $i>b$ use
$$
                  \lambda_i=D_i,\qquad \mu_i=U_{i+1}(P),
$$
donde $\mu$ será la segunda cadena.
Omita los ceros.
Llame $X,Z$ a los respectivos números de etiquetas en estas colas.
Son a lo sumo $J-b$ cada uno.
Todas las etiquetas de las colas son inferiores a $k$.
En efecto, si $U_j(P)>0$, entonces
$$
                         U_j(P)\le k-j .                              \tag{2}
$$
Con $A=K$ basta que $P$ sume $k$.
Con $A<K$ hay al menos $K-1$ rayos en $P$, considerando $L_0$.
Descuente $j$ de un rayo y uno de los otros.
Resulta $U_j(P)\le n-A-j-(K-2)\le k-j$ porque $A\ge s+2$.

**Filas que deben quedar.**
Atienda las colas usando para cada pedido la menor fila suficiente libre.
Después ordene las filas libres $f_0\ge f_1\ge\cdots$.
Afirmamos que las colas caben y
$$
                      f_i\ge k-(i-w)^+\qquad(0\le i\le b).             \tag{3}
$$
Basta incorporar esos $b+1$ pedidos auxiliares y comprobar la capacidad desde cada largo $x$.
Esta prueba por umbrales vale ordenando todos los pedidos de mayor a menor.
Atender primero cualquier pedido con la menor fila suficiente preserva la factibilidad por intercambio.

Para $x\le k-b$ hay $K-b-1+k-x$ filas de largo al menos $x$.
Se excluyen aquí las del prefijo de $\lambda$.
Las colas piden a lo sumo $K-b-2$ plazas para $\lambda$ y
$(k-x-b-1)^+$ para $\mu$, por (2).
Caben también las $b+1$ adicionales.

Para $x>k-b$ la cola de $\mu$ no tiene pedidos.
La otra tiene a lo sumo uno.
En efecto, si $D_{b+2}>k-b$, hay al menos $2b+5$ rectas activas en ese nivel.
Esto usa la desigualdad de incidencias
$$
                 D_i-k\le\binom v2-iv,\qquad v=D_i-D_{i+1}.           \tag{4}
$$
Para $1\le v\le2i$ el lado derecho no supera $-i$.
La desigualdad (4) vale contando parejas de rectas fuera de $L_0$, como en TC, §4.
Se seguiría $D_{b+1}\ge D_{b+2}+2b+5>k$, imposible.
Hay hasta $w+1+k-x$ pedidos auxiliares desde $x$.
Todos caben porque $w\le K-b-3$.
Esto prueba (3).

**Coste y solapamiento.**
Llame $C$ al exceso total de las filas asignadas a ambas colas sobre sus pedidos.
Como en [Dos bordes](DOS_BORDES.md), §4,
$$
                              C\le XZ .                              \tag{5}
$$
En efecto, considere primero todos los enteros positivos como largos disponibles.
Asigne la primera cola en sus propios largos.
Para cada pedido $a$ de la segunda elija el entero libre de índice $a$.
Los índices empiezan en uno sobre la lista tras la primera asignación.
Los pedidos de esta segunda cola son distintos y cada desplazamiento es hasta $X$.
Elegir las menores suficientes minimiza el total por intercambio.
Trunque en $k$ solamente los largos elegidos por esa regla voraz.
Los largos obtenidos coinciden con la asignación voraz finita y el coste no aumenta.
Las copias disponibles alcanzan por la factibilidad ya comprobada.

Para $1\le j<k$ sea $r_j$ el número de pedidos de ambas colas iguales a $j$.
Ponga
$$
            m_1=0,\qquad m_{j+1}=(m_j+r_j-1)^+ .
$$
Al recorrer los largos en orden creciente, $m_j$ son los pedidos menores todavía sin fila.
Se usa una fila del largo actual siempre que haya algún pedido disponible.
Esto coincide con atender los pedidos en orden creciente en las menores filas suficientes.
Por tanto
$$
                  \sum_{j=1}^k m_j=C,\qquad
                  \#\{j:m_j>0\}\le X+Z .                             \tag{6}
$$
La suma cuenta cada unidad de espera una vez.
Cada índice con $m_j>0$ exige el uso de una fila distinta de largo $j-1$.

## 3. Presupuesto de parejas

Ponga
$$
 B=D_1-D_2,\quad T=\lfloor\sqrt{bB+k}\rfloor,\quad
 W=b(X+Z)+\binom b2,\qquad
 \delta=\max\left(0,\left\lceil\frac{T+W+C-E}2\right\rceil\right).
$$
La letra $B$ solo se usa para esta frecuencia.
Por (4) se tiene $B\ge D_b-D_{b+1}\ge2b+1$.

**Lema.** Se cumple
$$
               \delta\le B/5,\qquad
               2\delta\le C-X-Z\quad\text{si }\delta>0.                \tag{7}
$$

**Prueba.**
Suponga $\delta>0$.
Por (5) se tiene
$$
                   W+C\le J^2-\binom{b+1}2.
$$
Por (3) de DP, $E\ge(J+1)^2+1$ y $k\le E$.
De aquí $E-J^2-\sqrt E\ge J$.
Entonces
$$
 2\delta\le \sqrt{bB}-J-\binom{b+1}2+1\le 2B/5,
$$
usando $\sqrt{bB}\le 2B/5+5b/8$.

Para la otra afirmación basta $E-T\ge W+X+Z+1$.
Como $T\le\sqrt{(b+1)E}$, basta
$$
             (J+1)^2-(J+1)\sqrt{b+1}
             \ge 2(b+1)(J-b)+\binom b2+1 .
$$
Se usa la monotonía de $u-\sqrt{(b+1)u}$ para $u\ge(J+1)^2$.
Escriba $a=J-b$.
La diferencia de ambos lados es
$$
      a^2-a\sqrt{b+1}+\frac{b(b+5)}2-(b+1)\sqrt{b+1}
      \ \ge\ -\frac{b+1}4+\frac{b(b+5)}2-(b+1)\frac{b+2}2
      =\frac{3b-5}4>0.
$$
Esto prueba (7). $\square$

## 4. Pagos del resto

Rebaje en $\delta$ la necesidad del primer nivel.
Se ha pagado el prefijo completo de $\lambda$ y se han reservado ambas colas.
Solo quedan las necesidades
$$
                \nu_i= R_i-k-\delta\,\mathbf1_{\{i=1\}},
                         \qquad 1\le i\le b .
$$
Son no negativas.
En particular $D_1-D_2=B\ge\delta$ y $D_2\ge k$.
Son estrictamente decrecientes y $\nu_1>0$.
Si la cola de $\mu$ no es vacía, entonces $\nu_b\ge U_{b+1}(P)>0$.

**Primera ronda tras las reservas.**
Use $\mu_i=\min(\nu_i,f_i)$ para $i\le b$.
Un pago positivo igual a $f_i$ es regular y retira esa fila.
El primero retira también $f_0$ si es regular.
Los niveles con necesidad inferior a su oferta salen pagando la necesidad exacta.
Para cada salida positiva se elige la menor fila suficiente restante.
Si sale el primer nivel se eligen dos.

Estas salidas forman un sufijo.
En efecto, para $i<b$ la diferencia $\nu_i-\nu_{i+1}$ es al menos $4B/5$ si $i=1$.
Para $i\ge2$ es al menos $2b+1$ por (4).
En ambos casos supera $i+1$.
Si $\nu_i\le f_i$ entonces $\nu_{i+1}<k-i-1\le f_{i+1}$.
Por tanto los pedidos positivos pueden asignarse a sus propias filas.
Elegir la menor suficiente en las salidas preserva la posibilidad de esa asignación.
Las etiquetas decrecen estrictamente salvo empates en $k$.
Esto usa la misma propiedad de los $f_i$ y el descenso de las necesidades.
Si hay cola, $f_b\ge k-b>U_{b+2}(P)$ por (2).
También $\nu_b\ge U_{b+1}(P)>U_{b+2}(P)$.
Así las etiquetas enlazan correctamente con la cola reservada.

**Rondas siguientes.**
Use el algoritmo comprimido D′.
Si queda un prefijo positivo de $p'$ necesidades, pida $p'+1$ filas libres.
Escriba sus largos en orden no creciente como $f_0,\ldots,f_{p'}$.
Las ofertas de la ronda son
$$
                  u_i=\min(k,f_{p'}+p'-i),\qquad 0\le i\le p'.
$$
Se paga el prefijo que alcanza sus ofertas en los índices desde uno.
Se retiran las filas correspondientes y, si hay tal prefijo, la de índice cero.
Las demás necesidades salen pagando su valor en las menores filas suficientes.
El primer nivel siempre usa dos filas.
Se continúa suprimiendo ceros terminales.

**Diferencias.**
Como en DP, razone hasta un posible primer fallo por falta de filas.
Cuando $i\ge2$ sigue positivo, ponga $v=R_i-R_{i+1}$.
Se cuenta la demanda original, incluyendo los rayos de $P$.
Sea $l$ el número de pagos regulares inferiores a $k$ en $i$ tras las reservas.
Por DP, §3, y la desigualdad de incidencias de todas las secundarias,
$$
                  l+(i+1)\binom l2<R_i-k\le\binom v2-iv.
$$
En efecto cada pago de valor $u<k$ se hizo con hasta $i+u$ filas libres.
Esto vale también para la oferta exacta $f_i$ de la primera ronda.
Cada ronda contada retiró como mínimo $i+1$ filas.
Así se obtiene la desigualdad sumando los pagos necesarios.

Como $v\ge2i+1$, resulta $l\le v-2i$ por (6) de DP.
La diferencia original con el nivel anterior era al menos $v$.
La primera ronda perdió a lo sumo $i$ y cada ronda comprimida pierde hasta uno.
Solo se pierde si el pago en $i$ es inferior a $k$.
Para $i>2$ queda entonces una diferencia al menos $v-l-(i-1)>0$.

Para $i=2$ se tiene además $l<3(v-1)/5$.
Al sustituir ese valor en $l+3\binom l2-\binom v2+2v$ resulta
$(v^2+28v+21)/25>0$.
Como $R_1-R_2\ge\max(v,B)$, tras la rebaja queda una diferencia inicial de al menos $4v/5$.
Después de los pagos la diferencia sigue siendo al menos
$$
                    4v/5-l-1>(v-2)/5>0 .
$$
Así se conservan el prefijo positivo y el orden estricto.
Como en DP, un nivel anterior agotado por pago regular entra en la misma cuenta.
Una salida anterior implica la salida de todos los niveles posteriores.
Las ofertas comprimidas bajan cero o uno.
Así se justifican en las rondas posteriores el orden de pagos y las salidas.

## 5. Filas suficientes

Suponga un primer fallo con $p'$ niveles positivos.
En esa ronda quedan $m\le p'$ filas libres.
Las reservas ordinarias posteriores a las dos colas son hasta $b-p'$.
Ninguna duplicó el primer nivel, porque este sigue activo.

**No queda una fila máxima.**
Afirmamos
$$
                           X+Z+b<k .                                  \tag{8}
$$
La mayor recta de la lista de $D$ mide $b+X+2$, incluso con $X=0$.
Si $Z=0$ alcanza $b+X\le J<k$.
En otro caso hay también un rayo de $P$ de tamaño $b+Z+2$.
Cada una de esas dos rectas pierde a lo sumo un punto sobre $L_0$.
Fuera de $L_0$ se cortan a lo sumo una vez.
Así $k\ge2b+X+Z+1$.

Si quedara una copia de $k$, solo las reservas podrían haber retirado filas menores.
Habría por tanto al menos $k-X-Z-b+p'>p'$ filas libres, imposible.

**Coste posterior.**
Usamos el conteo de DP, §4.
El desperdicio especial de las colas ya suma $C$.
Todo pago regular exacto de la primera ronda solo puede desperdiciar $f_0-f_1\le1$.
En las rondas comprimidas el coste análogo es $u_0-u_1$.
La suma de esos términos es a lo sumo $T$.
Cada cobro requiere un pago del primer nivel inferior a $k$.
Si ese pago es $u$, quedan antes del retiro hasta $u+1$ filas.
Si hay $l$ de esos pasos, sus pagos suman al menos $l^2$ contando hacia atrás.
Además
$$
                  \nu_1\le D_1-k+U_2(P)< bB+k ,
$$
pues $D_1-D_{b+1}\le bB$ y $D_{b+1}<k$.
Esto da la cota requerida.

Las demás pérdidas regulares y de salidas se cargan a reservas previas.
Una unidad se asocia a cada largo intermedio ausente de la cuenta de DP.
Como las rondas regulares retiran prefijos, esos largos solo pueden faltar por reservas.
En cada reserva, las cargas corresponden a filas mayores distintas.
Añada los pares de una reserva con una fila libre mayor.
Si hay $L$ de esos pares, el área libre es $\binom{m+1}2+L$.
Aquí se usa que las filas libres son distintas y menores que $k$.

Cada reserva de las dos colas admite hasta $b$ cargos, incluidos sus pares finales.
En efecto, considere la primera ronda posterior con tantas filas mayores como activos o menos.
Existe por el supuesto fallo.
Antes de ella solo salen cargos de salidas ordinarias, como en DP.
Si ya hubo $a$ de esas reservas ordinarias, quedan a lo sumo $b-a$ activos.
Hasta allí hubo a lo sumo $a$ cargos y quedan hasta $b-a$ filas mayores.
Por lo mismo, la reserva ordinaria número $\ell$ admite hasta $b-\ell$ cargos.
Se descuentan las salidas que precedieron a esa reserva, incluida ella.

Así el desperdicio acumulado más $L$ no supera
$$
 C+T+b(X+Z)+\binom b2-\binom{p'}2
 = C+T+W-\binom{p'}2.
$$
Por (3) de DP, la rebaja aumenta el margen de $E$ a $E+2\delta$.
La demanda ponderada pendiente es el área libre más desperdicio menos margen.
No superaría
$$
                    C+T+W+p'-E-2\delta\le p'.
$$
Es imposible porque hay $p'$ necesidades enteras positivas y la primera pesa doble.
Queda probado que se terminan los pagos.

## 6. Recuperar parejas y pegar las paredes

Construya las composiciones de DP, §5.
Coloque la cadena $\lambda$ primero y $\mu$ al final.
Mantenga la regla de partir cada bloque afectado $h$ en $h-1,1$, salvo el último afectado.
Este se acorta sin dejar una unidad.
Si no hay afectados se quita una unidad.

**Una sola corrida de unidades.**
En el piso $j$ se pueden marcar $m_j$ unidades consecutivas inmediatamente después de $\lambda$.
La cadena $\lambda$ vive siempre.
Si $r_j=2$, ambas cadenas de los extremos pierden una unidad por sus colas.
La primera deja una unidad nueva y las ya marcadas siguen juntas.
Si $r_j=1$, algún extremo pierde y no se borra ninguna unidad previa.
Con $r_j=0$ se requiere una unidad marcada menos, salvo que no hubiera ninguna.
Cuando haga falta se borra una unidad del extremo de la corrida.
Basta entonces (6) por inducción desde el primer piso.
Las unidades nuevas que no hagan falta se pueden dejar sin marca, conservando la adyacencia.
En particular, si aparece una unidad junto a $\lambda$, tome las primeras $m_{j+1}$ disponibles.

Por (6) y (7) caben $\delta$ parejas disjuntas en estas corridas.
Cada piso con marca pierde a lo sumo una posición al agrupar por parejas.
Fusione esas parejas como en [Parejas tardías](PAREJAS_TARDIAS.md), §2.
Solo se eliminan cortes aislados.
Por tanto se conserva al menos un apoyo para cada corte posterior.
Así se recupera el nivel uno sin alterar los demás.
Toda parte mide menos que $K$, luego quedan al menos dos por piso.
El balance y las ventanas dan el ideal puro para $Q$.

**Pared de $q$.**
Use la torre del §2 de TC con lista $S$.
Para los valores $j$ con $j-1>b$ ajuste con las etiquetas $T_j=D_{j-1}$.
Si faltan etiquetas por encima de la demanda, se toman ceros.
El argumento del §3 de TC vale con $D_i$ en lugar de $R_i$.
Su diferencia con $U_{i+1}(S)$ es $Y_i$.
La hipótesis necesaria para ese argumento es (1).
Para $j-1\le b$ se tiene $T_j=k$ y se usan descensos completos.

**Pared de $p$.**
Use la lista $P$ y $T_j=\mu_{j-1}$, completando con ceros.
Para $j-1>b$ se tiene $T_j=U_j(P)$.
Aplique el ajuste de TC en esos niveles.
En ellos no se inicia ninguna corrida completa.
Todas las fichas de $j$ quedan seguidas en posiciones de altura exacta.

Para los pagos regulares de $\mu$ en $j-1\le b$ use descensos completos.
Son una cola en el recorrido de valores decrecientes.
Por (3), donde existan fichas de valor $j$,
$$
           T_j\ge k-(j-1-w)^+\ge\min(k,n-A-j).
$$
Así se permite la posición de los descensos completos, como en TC, §4.

En las salidas anteriores a esa cola, con $i=j-1\le b$, use el ajuste.
Se tiene
$$
           T_j=U_j(P)+V_j,\qquad V_j=D_i-k-\delta\,\mathbf1_{\{i=1\}}\ge0 .
$$
El primer nivel de salidas más alto puede ser $j=b+1$.
Allí no se requieren corridas completas porque $T_{b+2}=U_{b+2}(P)$.
Entre dos niveles de ajuste consecutivos con $i<b$,
$$
             V_j-V_{j+1}\ge j-1 .
$$
Esto se sigue de (4), y en $i=1$ de $B-\delta\ge4B/5$.
Por ello el número actualizado de corridas de (3) de TC es a lo sumo
$\lceil V_{j+1}/(j+1)\rceil$, tomando $V_{b+2}=0$.
En efecto, cada actualización anterior tenía numerador menor o igual y denominador mayor.
Para $a\ge0$ entero se cumple $j\lceil a/(j+1)\rceil\le a+j-1$.
Por tanto la posición final de (4) de TC es a lo sumo $T_j$.
Esto prueba las dos condiciones de pared.

Las fusiones de parejas no afectan extremos de tamaño al menos dos.
Los extremos de tamaño uno solo pueden aumentar.
Se preservan las coincidencias necesarias para toda esquina defectuosa.
Como en DP, §5, use final común en $q$ y el rayo apartado en $p$.
La dilatación y el pegado de [Cubo](../h-salto/CUBO.md) concluyen la prueba. $\square$

## 7. Aplicación y límite

Considere un plano proyectivo de orden $m\ge4$ con dos centros $p,q$.
Elija dos rectas por cada centro distintas de la común.
Añada $u$ puntos en cada recta elegida de $p$.
Añada $v$ en cada elegida de $q$, con $2\le v\le u\le m$.
Las demás rectas nuevas son ordinarias.
Esto define un espacio lineal porque ninguna pareja recibe dos rectas distintas.
Tome
$$
 K=M=m+u,\qquad k=m^2-1+u+2v .
$$
La lista de $D$ contiene las $m(m-1)$ rectas de tamaño $m+1$ que evitan ambos centros.
Contiene además los rayos de $S$ y las nuevas parejas no reservadas.
Por eso
$$
 D_{m-2}=2m(m-1)+m+2v\ge k,\qquad
 D_{m-1}=m(m-1)+2v<k .
$$
En particular $b=m-2$ y $s=b+u$.
Cada recta restante tras quitar los rayos de $P,S$ mide a lo sumo $b+3$.
El teorema aplica.
La primera condición de TC falla porque el segundo rayo de $p$ mide $m+u$.
En esta aplicación ambas colas pueden tener largo arbitrario.

**Una configuración fuera de (1).**
Tome un plano proyectivo de orden $m\ge5$ y cinco rectas disjuntas externas.
Cuatro tienen $h=m+4$ puntos y la quinta $h+1$.
Prolongue dos de las cuatro hacia $p$ y las otras dos hacia $q$.
Todas las otras parejas no cubiertas determinan rectas ordinarias.
Se tiene $K=h+1$ y $k=m^2+m+1+4h$.
El rayo de $p$ apartado de $P$ sigue entre las secundarias.
Así $D_{m-2}\ge2(m^2+m+1)+3(h-m+1)\ge k$.
En $i=h-3$ se tiene $D_i=6<k$, $Y_i=2$, $Y_{i+1}=1$.
Hay dos rayos contados de $q$.
La condición (1) pide $2\ge h-2$, imposible también intercambiando los centros.
Aquí falla el criterio suficiente, sin excluir otras construcciones.

## 8. Control finito

El [programa](control_dos_colas.py) usa los controles de [DP](control_prefijos_dobles.py) y [TC](control_torre_por_corridas.py).
Su [registro](dos_colas.log) es ilustrativo y no se usa en la prueba.

Se comprobaron 451 perfiles del primer ejemplo para $4\le m\le14$.
No se exigió existencia del plano de cada orden numérico.
Se verificaron el pago completo y el balance de tamaños de las composiciones.
Se comprobaron las ventanas, las torres y sus esquinas en 66011 pisos.

En otros siete perfiles aritméticos se activó la rebaja $\delta>0$.
Se usaron dos secundarias de tamaño $K=J+2$.
Las demás miden $b+2$ o dos.
Los pares $(J,b)$ fueron $(60,8),(75,10),(100,6),(100,8),(100,10),(120,8),(120,10)$.
En estos datos no se supone una geometría subyacente.
El programa comprobó las mismas propiedades en 6286 pisos, recuperando en total 100 parejas.
