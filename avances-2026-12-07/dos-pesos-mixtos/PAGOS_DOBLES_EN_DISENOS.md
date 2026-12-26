# Pagos dobles para diseños con muchas rectas máximas de ambos colores

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Seguimos [Reparto global de incrementos](REPARTO_GLOBAL_DE_INCREMENTOS.md), §§1–3.
Sea $N$ simple de rango tres, con $m\ge2$ centros de peso común $a$ y $n$ exteriores de peso común $w$.
Los pesos son enteros positivos arbitrarios.
Ninguna recta que toque los exteriores contiene dos centros.
En la restricción exterior $Q$ contamos todas las rectas, incluidas las parejas.
Una recta de $Q$ tiene color uno si su extensión en $N$ contiene un centro, y cero en otro caso.
Sea $b$ el número de rectas de $Q$ y $b_1$ el de color uno.
Se pide
$$
                   m\ge\min(n-1,b_1).
$$
En cada color $e=0,1$ supongamos que el mayor tamaño $K_e$ de una recta es al menos tres.
Sea $B_e$ el número de rectas de ese tamaño y de ese color.

Para $1\le i\le K_e-2$ defina
$$
      R_i^e=\sum_{C\text{ de color }e}(|C|-1-i)^+,\qquad
      r_e=\left\lfloor\sqrt{2R_1^e}\right\rfloor.
$$
Use los parámetros
$$
 h=K_0+K_1-2,\qquad R=r_0+r_1,\qquad D=\min_e(B_e-r_e)-2h .
$$
Hay $h-2$ niveles entre los dos colores.
Cuando $D>0$ escriba
$$
                       P=1+\left\lfloor\sqrt{1+\frac{2304h^2}{D}}\right\rfloor .
$$

**Teorema candidato a mano.**
Si
$$
        D\ge40h,\qquad b\ge R+14h+4hP+\binom{P+1}2,                         \tag{1}
$$
el vector $h$ del dual de la expansión ponderada es una O-sucesión pura.

En particular, en cualquier familia con $b=O(n)$, $K_e=O(\sqrt n)$ y $B_e\ge\epsilon n$ para ambos colores y alguna constante $\epsilon>0$, vale la conclusión desde cierto tamaño.
En efecto, $R=O(n^{3/4})$, $D$ crece al menos linealmente y $P$ queda acotado.
El lado derecho de la segunda desigualdad es $o(n)$, mientras que $b\ge 2\epsilon n$.

El §6 da el caso explícito de planos proyectivos de orden $q\ge2048$ con al menos un tercio de las rectas de cada color.
Se conserva la hipótesis sobre $m$.

## 2. Reglas de pago

Usamos el criterio del §3 de Reparto global.
Por cada color hay que producir cadenas de enteros positivos estrictamente decrecientes.
En la posición $i$ de todas las cadenas de ese color la suma debe ser $R_i^e$, completando con ceros las cadenas cortas.
Para cada etiqueta hay que retirar una capacidad al menos igual a ella, dos capacidades cuando está en la primera posición.
Las capacidades disponibles son los enteros de uno a $n-1$, sin repetición.

Atendemos un color completo y luego el otro.
Mantenemos las deudas aún vivas $\nu_1,\ldots,\nu_p$ del color atendido, inicialmente los $R_i^e$.
Una ronda forma una nueva cadena.
Puede tener pendiente una cola ya pagada en la ronda anterior, que se coloca después de las $p$ posiciones vivas.
Si solo queda la cola, se emite como cadena por sí sola y termina el color.
El orden de las capacidades libres en cada ronda es
$$
        f_0>f_1>\cdots>f_{F-1},\qquad F=\#\{\text{capacidades libres}\}.
$$

**Tramo regular.**
Para un prefijo de longitud $q>0$ se pagan exactamente $f_1,\ldots,f_q$ en ese orden y se retira también $f_0$ por el primer pago.
Si $q=0$ no se retira nada en este tramo.
Una deuda se reduce en su pago.
Las capacidades retiradas fuera de los tramos regulares se llaman reservas.

**Ronda con $F\ge32h$.**
El prefijo regular consiste en los niveles con
$$
                           \nu_i>2F-18h .
$$
Para los demás niveles vivos se pagan dos cantidades $P_i,Q_i$ con
$$
                P_i+Q_i=\nu_i,\qquad P_i>Q_i>0.
$$
Se escribe $P_i$ en la cadena actual y $Q_i$ en la siguiente, en la misma posición $i$.
Ambos pagos se reservan ahora con sus valores exactos.
En el nivel uno se retira además, para cada pago, la menor capacidad libre suficiente después de reservar todos los valores exactos.
Esto puede ocurrir solo cuando $q=0$.
La regla para elegir $P_i,Q_i$ está en el §4.
Los niveles con pago doble salen del grupo vivo.
En la siguiente ronda los $Q_i$ forman la cola ya pagada.

**Ronda con $F<32h$.**
Esta etapa continúa hasta el final, incluso si cambia el color.
Se requiere $F>p$ cuando queda alguna deuda viva.
El prefijo regular es el mayor que cumple $\nu_i\ge f_i$ en cada posición.
Para el resto del grupo vivo se paga la deuda entera una sola vez, desde $p$ hacia $q+1$.
Cada vez se reserva la menor capacidad libre suficiente, dos veces para el nivel uno.
Los niveles saldados salen del grupo vivo y no se forma cola nueva.

## 3. Diferencias entre deudas y capacidades

**Cotas válidas en ambas etapas.**
El número total de reservas es a lo sumo $2h$.
En efecto, cada nivel sale una sola vez, reservando hasta dos capacidades, más otras dos en el nivel uno de cada color.
Si una capacidad ya retirada es menor que una aún libre, necesariamente fue reserva.
Esto vale porque en los tramos regulares se retira siempre un segmento inicial del orden decreciente.
En particular
$$
          F-i\le f_i\le F+2h-i.                                              \tag{2}
$$

En cada color hubo hasta $r_e$ tramos regulares no vacíos, porque todos los pagos $f_1$ de ese color son enteros positivos distintos de suma a lo sumo $R_1^e$.
Entre dos niveles vecinos todavía vivos del mismo color, la diferencia inicial era al menos $B_e$.
En una ronda previa de ese color los dos cobros fueron regulares.
Su diferencia $f_{i-1}-f_i$ era uno más el número de reservas anteriores entre ambas capacidades.
Para el mismo par de niveles esos intervalos son disjuntos de una ronda a otra.
Luego, mientras ambos niveles vivan,
$$
                       \nu_{i-1}-\nu_i\ge B_e-r_e-2h\ge D.                  \tag{3}
$$
Estas cuentas son inductivas, aplicadas solo a los pasos ya realizados.
En particular los niveles pagados regularmente en la primera etapa son un prefijo y quedan con deudas positivas por (2).
En la segunda etapa, si una deuda de un nivel regular se anula, es la última de ese prefijo por (2) y (3).
Así nunca hay ceros intermedios.

**Desperdicio.**
Llamamos desperdicio al exceso de capacidad retirada sobre pago, contando el primer pago de cada cadena con multiplicidad dos.
En el tramo regular el único exceso es $f_0-f_1$.
Sus huecos por encima de uno suman a lo largo de todas las rondas a lo sumo $2h$ por la misma disjunción de intervalos.
Los tramos regulares completos gastan por tanto a lo sumo $R+2h$ en exceso.

Cuando se retira la menor capacidad suficiente $d$ para un pago $v$, todos los lugares en $[v,d)$ fueron reservados anteriormente.
El exceso es a lo sumo $2h$.
Hasta entrar en la etapa $F<32h$, esto solo se usa en los duplicados del nivel uno, hasta cuatro veces.
El desperdicio hasta allí está acotado por $R+10h$.

## 4. Elección de los dos pagos

Considere una ronda con $F\ge32h$, con o sin salidas dobles.
Escriba $Q_*$ para la primera etiqueta de la cola que se debe incorporar a la cadena actual, o cero si no hay cola.
Si hay cola, la ronda anterior empezó con $F'$ capacidades libres y retiró a lo sumo $2h$.
Su primera deuda de pago doble era a lo sumo $2F'-18h$, luego
$$
                   Q_*\le F'-9h-1\le F-7h-1.                              \tag{4}
$$
En particular, un último pago regular es mayor que $Q_*$.
Esto vale también al entrar en la segunda etapa cuando se recibe una cola de la primera.

Toda deuda viva en la ronda considerada es al menos $12h$.
En la primera ronda de su color se debe a $B_e\ge40h$.
En otra ronda viene de una deuda mayor que $2F'-18h$ reducida por un pago de hasta $F'+2h$.
Queda más de $F'-20h\ge12h$.
Cuando hay cola y al menos un nivel vivo, la deuda anterior de ese último nivel, digamos $v$, superaba o igualaba a la primera deuda de salida doble más $D$.
Se cumple
$$
 \nu_p-Q_*\ge v-(F'+2h)-(v-D)/2>D/2-11h\ge9h .                            \tag{5}
$$
La misma cuenta vale al entrar en la segunda etapa.

Esto justifica el paso si todos los pagos son regulares.
Si hay salidas dobles, para cada una defina
$$
       d_i=\max(\lfloor\nu_i/2\rfloor+1,Q_*+1).
$$
Ensaye $P_i$ en el intervalo entero $[d_i,d_i+5h]$ y ponga $Q_i=\nu_i-P_i$.
Se tiene $d_i\le F-7h$ por (4) y la condición de salida.
También $\nu_i-d_i\ge6h-1$ por (5) y la cota inferior de las deudas.
En consecuencia
$$
       1\le Q_i<P_i\le F-2h.
$$
Los candidatos están por debajo de cualquier pago regular de la ronda.
Las cantidades $\nu_i-d_i$ decrecen con saltos de al menos $\lfloor D/2\rfloor$.
En efecto se toma el mínimo de $\lceil\nu_i/2\rceil-1$ y $\nu_i-Q_*-1$.
Por tanto los intervalos candidatos de $Q_i$ para los distintos niveles son disjuntos y descienden con $i$.

Procese los niveles desde $p$ hasta $q+1$.
En cada uno empiece por el menor entero a partir de $d_i$ estrictamente mayor que el $P_{i+1}$ ya elegido, si existe.
Avance de uno en uno hasta que ambos valores $P_i,Q_i$ estén libres y resérvelos.
Veamos que no se alcanza el final de un intervalo sin éxito.

En todos los ensayos los candidatos $P_i$ son estrictamente crecientes en el orden de procesamiento.
Los $Q_i$ de los ensayos son también distintos por la disjunción anterior y porque varían de uno en uno dentro de cada intervalo.
Cada valor ocupado que puede impedir el ensayo es una reserva previa, incluso si se hizo en la ronda actual.
En efecto, antes de la ronda las capacidades menores que $F$ estaban libres o reservadas.
Las regulares de la ronda actual no bajan de $F-h$.
Hay entonces hasta $4h$ rechazos en total, contando una vez cada reserva por cada función que puede cumplir, la de impedir un $P_i$ o un $Q_i$.
Además, exigir crecimiento estricto de los $P_i$ agrega a lo sumo una unidad por nivel anterior al exceso acumulado sobre $d_i$, pues $d_i$ no disminuye en el orden de procesamiento.
Hasta el primer posible fallo se agregaron así menos de $h$ unidades más.
Esto asegura éxito dentro de los intervalos.

El resultado respeta la cola anterior por $P_i>Q_*$.
La cola nueva decrece estrictamente por la separación de los candidatos.
Si se salió del nivel uno quedan disponibles al menos dos capacidades mayores que todos estos pagos, pues $f_0,f_1$ no se usaron.
Así se satisfacen los duplicados exigidos.
Con esto queda justificada toda la primera etapa.

## 5. Últimos niveles

En una ronda con $F<32h$ suponga $F>p$.
Si hay salidas, en el primer nivel $i=q+1$ de salida se tiene $\nu_i<f_i$.
En el resto de la cola viva se cumple la misma desigualdad por (2) y (3), pues dos capacidades vecinas difieren a lo sumo en $1+2h$.
Por tanto los pagos tienen inicialmente asignación factible en $f_i$ y, cuando hace falta, también en $f_0$ para duplicar el primero.
Usar la menor capacidad libre suficiente mantiene la factibilidad por intercambio.
Los pagos de salida decrecen y respetan el tramo regular anterior.
Si se recibe una cola de la primera etapa, el último pago nuevo la supera por (4) o (5).
Las rondas sin deudas vivas solo emiten una cola ya pagada, si la hay.

**Cantidad de niveles.**
Sea $T$ la suma de deudas vivas, con doble peso en la posición uno de cada color.
Los pagos ya reservados para la siguiente cadena no forman parte de $T$.
Al inicio se tiene $T=\binom n2-b$ porque una recta de tamaño $l$ aporta $\binom l2-1$.
En cualquier momento entre rondas, si $W$ es el desperdicio acumulado, se tiene
$$
                 T=\sum_{f\text{ libre}} f+W-b .                            \tag{6}
$$

Si se entra en la segunda etapa, sea $p_*$ la suma de las cantidades de niveles vivos de ambos colores en ese momento.
Por (3) y la suma de cuadrados de esas dos cantidades,
$$
                 T\ge D p_*(p_*-2)/4 .
$$
Por otro lado (6), la cota $W\le R+10h$ y (1) dan
$$
                 T\le \binom{F+1}2+2hF<576 h^2 .
$$
Para la última desigualdad usamos $F\le32h-1$.
Se sigue que $(p_*-1)^2<1+2304h^2/D$ y por tanto $p_*\le P$.

**Disponibilidad.**
En una primera ronda fallida, con $F\le p$, se tiene $p\le p_*$ y el desperdicio de las reservas de la segunda etapa es a lo sumo $2h(p_*+2)$.
En efecto, cada nivel que sale de esta etapa requiere una reserva, más a lo sumo dos duplicados.
La cota $R+10h$ del §3 cubre los tramos regulares de ambas etapas y los duplicados de las reservas de la primera.
Además $\sum_{f\text{ libre}} f\le\binom{p_*+1}2+2hp_*$.
Por (6),
$$
                 0<T\le \binom{p_*+1}2+4hp_*+R+14h-b .
$$
Esta desigualdad es imposible por (1) y $p_*\le P$.

Cada ronda con deuda viva retira al menos una capacidad.
Así se termina y se cumple el criterio de cadenas de Reparto global.
Esto prueba el teorema. $\square$

## 6. Planos proyectivos

Sea $Q$ un plano proyectivo de orden $q\ge2048$ y suponga que hay al menos $n/3$ rectas de cada color.
Entonces
$$
      b=n=q^2+q+1,\qquad K_0=K_1=q+1,\qquad h=2q.
$$
Por Cauchy
$$
      R\le 2\sqrt{n(q-1)}<2q^{3/2}.
$$
Así
$$
      D\ge n/3-2q^{3/2}-4q\ge q^2/4\ge40h .
$$
Se tiene $P\le193$, pues $h^2/D\le16$.
La segunda desigualdad de (1) se sigue de
$$
     R+14h+4hP+\binom{P+1}2
       \le 2q^{3/2}+1572q+18721<q^2 .
$$
En la última comparación basta usar $2q^{3/2}\le q^2/20$ y $18721<10q$.

En estos planos, dos rectas marcadas diferentes necesitan centros distintos porque ya se cortan en un exterior.
Luego $m\ge b_1$ es automático.
Las geometrías existen, por ejemplo tomando un centro nuevo por recta marcada y haciendo colineales a todos esos centros.
Se pueden tomar los planos sobre cuerpos finitos de orden $2^k$ con $k\ge11$.
En cambio, para el criterio (1) de [Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md) los parámetros son $J=2q-1$ y $L=0$, y ya $\binom{J+1}2>b$.
Esto muestra la diferencia entre las dos condiciones suficientes.

La prueba no trata todas las distribuciones de colores.
En particular, si un color tiene una sola recta de tamaño máximo, no se cumple (1) de esta nota.

## 7. Control numérico

El [programa](control_pagos_dobles_en_disenos.py) produce el [registro](pagos_dobles_en_disenos.log).
Implementa las rondas y reconstruye las cadenas por orden de emisión.
Comprueba la positividad, el decrecimiento estricto, las sumas por nivel, el presupuesto (6), las capacidades sin repetición, la separación de las deudas y las cotas de paso entre etapas.
No expande las filas ni construye los matroides.
El control usa los tamaños y los colores.

Se toman dos perfiles con $q=2048$.

- En el plano proyectivo se marcan $\lceil n/3\rceil$ rectas.
  Hay 3984 salidas dobles y 110 simples.
- En el plano afín de ese orden se quitan $q/2$ puntos de una recta.
  Se dejan de color cero las $q^2/2$ rectas que pierden un punto.
  Se marcan las $q^2/2+q-1$ rectas que siguen completas y la que pierde $q/2$ puntos.
  Las cantidades resultan de las $q$ direcciones transversales y las $q-1$ paralelas restantes.
  Los dos tamaños máximos son distintos.
  Hay 4002 salidas dobles y 89 simples.

Estos datos no intervienen en la prueba.

## 8. Planos de orden al menos 8192 con cualquier reparto

**Ampliación candidata a mano.**
Conserve las hipótesis geométricas y de pesos del §6.
Si $q\ge8192$, se admite cualquier cantidad de rectas marcadas.
Esta es una segunda condición suficiente, junto a la del §6 para $q\ge2048$.

Escriba $B$ para el menor de los dos números de rectas por color.
En todo el apartado se tiene $n=b=q^2+q+1$ y se usa $h=2q$.
Incluso si $B=0$ se puede usar ese $h$ como cota.
La condición de centros del §1 es automática como en el §6.

### Ambos colores con al menos $100q$ rectas

La función $x-\sqrt{2x(q-1)}$ crece para $x\ge100q$.
Por tanto
$$
           D\ge100q-\sqrt{200q(q-1)}-4q\ge80q.
$$
En consecuencia
$$
        P\le1+\sqrt{1+576q/5}\le (54/5)\sqrt q,\qquad
        \binom{P+1}2\le59q.
$$
En la segunda comparación de $P$ basta elevar al cuadrado después de restar uno y usar $\sqrt q>90$.
Como $R\le2q^{3/2}$, el lado derecho de la segunda desigualdad de (1) queda acotado por
$$
                    (442/5)q^{3/2}+87q<q^2 .
$$
Se aplica el teorema.

### El color menor tiene menos de $100q$ rectas

Atendemos primero este color.
Sus deudas iniciales son $B(q-i)$ para $1\le i\le q-1$.
Si $B=0$ no hace falta ninguna cadena.
Si $1\le B<q$, tomamos esos valores en una sola cadena con esas mismas capacidades y la capacidad $B(q-1)+1$ para el duplicado.
Las capacidades se consideran reservas y el desperdicio es uno.

Para $q\le B<100q$ usamos el algoritmo del §4 de [Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md).
En cada ronda con $p$ niveles vivos tomamos las ofertas
$$
               u_i=f_p+p-i,\qquad 0\le i\le p .
$$
El prefijo regular es el mayor prefijo $1,\ldots,k$ con $\nu_i\ge u_i$ en cada posición.
Para $k>0$ se pagan los $u_i$ de dicho prefijo con $f_0,\ldots,f_k$, duplicando el pago del nivel uno.
Después se reserva el resto exacto de cada deuda de salida, desde $p$ hasta $k+1$, usando la menor capacidad libre suficiente.
Se duplica la primera en caso de $k=0$.
Así se retiran $p+1\le q$ capacidades por ronda y hay en total a lo sumo $q$ reservas, pues cada nivel sale a lo sumo una vez.

**Cantidad de rondas y separación.**
Use $T=11$ cuando $B<10q$ y $T=102$ en el otro caso.
Tras $t<T$ rondas quedan al menos $q^2+q-tq$ capacidades libres.
Si sigue habiendo niveles vivos, $f_p$ existe y las ofertas son al menos $q^2-Tq$.
Los niveles vivos eran regulares en todas las rondas anteriores, luego sus deudas forman una progresión decreciente de paso $B-t>1$.
El primer nivel que sale tiene deuda menor que su oferta.
En los siguientes también se cumple esto por los pasos de las dos progresiones.
Así hay capacidad suficiente, aun tomando $f_i$ para la salida de cada $i$ y $f_0$ para el duplicado si corresponde.
La elección mínima funciona por intercambio.
La cadena decrece estrictamente.
Los niveles con deuda positiva siguen formando un prefijo por la separación.

Una ronda sin tramo regular termina el color.
Si se hicieran $T$ rondas con tramo regular, el nivel uno pagaría al menos $T(q^2-Tq)>B(q-1)$, por las dos elecciones de $T$ y $q\ge8192$.
Por tanto hay a lo sumo $T$ rondas.

**Cargos.**
Al retirar una reserva $d$ para un valor $v$, los sitios de $[v,d)$ son reservas ya retiradas.
Así $0\le d-v\le q$.
Para contar las reservas en un intervalo de longitud a lo sumo $2q$ basta contar las deudas de salida en un intervalo de longitud a lo sumo $3q$.
Por la progresión de paso $B-t$, cada ronda aporta a lo sumo $C$ de esas deudas, donde
$$
            C=4\text{ si }q\le B<10q,\qquad C=1\text{ si }10q\le B<100q .
$$
En el primer caso $4(B-t)>3q$ y en el segundo $B-t>3q$.
Además puede contarse una vez el duplicado de la última ronda.
El desperdicio de cada reserva es por tanto a lo sumo $CT+1\le103$.

En una ronda con $k>0$ el tramo regular desperdicia
$$
                  1+\sum_{i=0}^k(f_i-u_i).
$$
Cada diferencia cuenta reservas previas entre $f_p$ y $f_i$.
Dicho intervalo tiene longitud a lo sumo $p+q\le2q$.
Tras $t$ rondas previas hay a lo sumo $Ct$ reservas en él, pues el duplicado que es reserva solo se usa en la última ronda.
La suma de los desperdicios regulares es a lo sumo
$$
               T+qC\binom T2\le 102+5151q .
$$
Con las reservas y los casos $B<q$, el desperdicio total $W_0$ del color menor cumple
$$
                          W_0\le5255q.                                      \tag{7}
$$

### Completar con el color mayor

Justificamos el uso de los §§2–5 desde el estado parcial alcanzado.
Las retiradas regulares previas siguen siendo mayores que toda capacidad libre.
Hubo a lo sumo $q$ reservas y el color restante añadirá a lo sumo $2q$.
El total es menor que $2h$, como requiere la prueba de (2).
El número de niveles del nuevo color más dos es a lo sumo $h$.
En las cuentas sobre las diferencias y los cargos se siguen incluyendo las reservas previas en la cota $2h$.

Use ahora
$$
 R=\lfloor\sqrt{2(n-B)(q-1)}\rfloor,\qquad
 D=n-B-R-2h,\qquad b'=b-W_0 .
$$
La identidad (6) se mantiene con $b'$ en vez de $b$ si desde este punto $W$ cuenta solo los excesos nuevos.
Esto resulta restando el valor de las capacidades retiradas al atender el primer color, igual al importe de sus pagos con duplicados más $W_0$.
Ninguna parte de la prueba de los §§2–5 exige niveles vivos en dos colores.
La cota sobre $p_*$ admite que uno de los sumandos sea cero.

Por $B<100q$ y $R<2q^{3/2}$ se tiene $D\ge q^2/4$, luego se puede usar $P\le193$.
El importe exigido en (1) queda acotado por $2q^{3/2}+1572q+18721$ como en el §6.
Sumando $5255q$ sigue siendo menor que $q^2$ para $q\ge8192$.
Basta usar $2q^{3/2}<q^2/45$ y $18721<3q$.
Por (7) alcanza $b'$.
Se terminan los pagos del color mayor y el criterio de cadenas da la conclusión. $\square$

**Control adicional.**
El [programa de la minoría](control_minoria_en_planos.py) verifica la contabilidad de esa primera etapa para nueve valores de $B$ a orden 8192, entre ellos los cercanos a los dos cambios de estimación.
Para el color mayor solo comprueba las desigualdades de entrada de los §§2–5 con $b'$.
En otros dos casos comprueba las de (1) para ambos colores.
El [registro](minoria_en_planos.log) contiene los valores exactos.
La demostración no depende de estos datos.

## 9. Planos recortados y dos tamaños consecutivos

**Teorema candidato a mano.**
En el marco geométrico del §1, conserve $m\ge\min(n-1,b_1)$.
En lugar de las restricciones de tamaños y de (1), suponga que para algún entero $q\ge8192$ se tiene
$$
      n\ge q^2-q,\qquad q^2\le b\le q^2+q+1 .
$$
Sea $K$ el tamaño máximo de recta en $Q$.
Pida $K\le q+1$ y que todas las rectas de $Q$, salvo a lo sumo una, tengan tamaño $K$ o $K-1$.
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura para todo reparto de colores.

El resultado incluye borrar cualquier número de puntos colineales de un plano proyectivo o afín de orden $q$.
Aquí sigue siendo necesaria como hipótesis la cota de centros.
En el proyectivo quedan $q^2+q+1-d$ puntos al borrar $d$ de una recta.
Las demás rectas tienen tamaños $q+1$ y $q$.
En el afín quedan $q^2-d$ puntos al borrar $d$ de una recta.
Las demás tienen tamaños $q$ y $q-1$.
La recta de los puntos borrados se cuenta si le quedan al menos dos puntos.
En cada caso las cantidades cumplen las cotas y, si desaparece el mayor tamaño, se usa como máximo el nuevo.

**Cambios en la prueba para colores con muchas rectas.**
Ponga $h=2q$ y conserve $r_e$ como en el §1 para los colores que se atenderán por pagos dobles.
Se usa esta parte de la prueba solo para colores con $b_e\ge100q$.
Se tiene $K\ge4$, pues con $K\le3$ debería ser $\binom n2\le3b$.
Así cada color atendido aquí tiene al menos una recta de tamaño tres o mayor.
Para tales colores ponga
$$
       D=\min_e(b_e-1-r_e)-2h,\qquad R=\sum_e r_e
$$
con el mínimo y la suma solo sobre ellos.
Las diferencias iniciales entre deudas consecutivas son al menos $b_e-1$.
En efecto, para $2\le i\le K_e-2$ se cuentan las rectas de tamaño al menos $i+1\le K-1$.
Esto basta en lugar de $B_e$ para la separación (3).
Se mantiene $D\ge80q$ porque $r_e\le\sqrt{2b_e(q-1)}$ y
$$
       100q-1-\sqrt{200q(q-1)}-4q\ge80q .
$$

La única deuda que podría faltar a la cota inicial $12h$ de §4 es la del último nivel de un color.
Si es menor que $12h$ y la primera ronda del color tiene $F\ge32h$, saque ese nivel con un solo pago en esa ronda.
La posición uno no es ese nivel, pues $R_1^e\ge b_e-1$.
Proceda con los demás niveles como en §4 y reserve al final la menor capacidad suficiente para el pago especial.
El pago regular precedente, si lo hay inmediatamente antes del especial, es al menos $F-h$.
Si en cambio le precede un pago doble, su primera parte supera la mitad de una deuda de al menos $D$ y por tanto supera el pago especial.
En esta primera ronda no se había recibido cola.
La nueva cola se detiene antes de la posición especial.

La reserva es posible porque incluso después de todos los otros retiros de la ronda permanecen al menos $F-2h$ capacidades libres.
El número de reservas no aumenta respecto de la cota $2h$ de §3, pues el nivel especial usó una en vez de dos.
Su exceso es a lo sumo $2h$ por la misma cuenta de intervalos.
En los dos colores el coste adicional es a lo sumo $4h$.
Si la primera ronda del color ya tiene $F<32h$, el §5 no requiere ningún cambio.
En suma, basta reemplazar $14h$ por $18h$ en la segunda desigualdad de (1) y $10h$ por $14h$ en la cota inicial de desperdicio del §5.

Si ambos colores tienen al menos $100q$ rectas, se sigue teniendo $R<2q^{3/2}$ por $b\le q^2+q+1$.
Como en el §8 se pide a lo sumo
$$
                     (442/5)q^{3/2}+95q<q^2 .
$$
Así alcanza $b$.

**El color menor con menos de $100q$ rectas.**
Sea $B$ su cantidad.
El §8 sigue funcionando con las siguientes precisiones.

- Si no tiene niveles, no se pide nada.
  Si tiene niveles y $B<q$, la cadena de todas sus deudas iniciales decrece estrictamente por definición de los niveles.
  Su primer valor es a lo sumo $B(q-1)$ y admite la capacidad adicional una unidad mayor.
- Si $q\le B<100q$, el número de niveles es a lo sumo $q-1$.
  Las diferencias iniciales entre niveles son al menos $B-1$ y las deudas tras $t$ rondas regulares sobre esos niveles tienen diferencias al menos $B-1-t$.
  Las ofertas son al menos $q^2-(T+2)q$ durante las primeras $T$ rondas por la nueva cota sobre $n$.
  Para $T=11$ y $B<10q$, o $T=102$ y $B<100q$, se cumple
  $$
                  T(q^2-(T+2)q)>B(q-1)\ge R_1^e .
  $$
  No se necesitan progresiones exactas.
  Como $4(B-1-t)>3q$ en el primer tramo y $B-1-t>3q$ cuando $B\ge10q$, sirven las mismas cotas de las reservas por intervalo.
  Luego (7) se mantiene.

Para el otro color, $D\ge q^2-100q-2q^{3/2}-4q\ge q^2/4$.
La cota de $2h$ sobre las reservas totales incluye las de la minoría, como en el §8.
Al agregar los excesos especiales y (7), la cantidad pedida en total es a lo sumo
$$
                      2q^{3/2}+6835q+18721<q^2.
$$
Basta $b$, lo que concluye la prueba. $\square$

**Control del §9.**
El [programa de recortes](control_planos_recortados.cpp) comprueba las cadenas completas en dos perfiles a orden 8192.
Se compila en C++17 con aserciones activas.

~~~sh
clang++ -O3 -std=c++17 control_planos_recortados.cpp -o planos_recortados
./planos_recortados
~~~

En el plano afín se retiran $q/2$ puntos de una recta.
Se asignan al color cero todas las rectas de tamaño $q-1$ y una de tamaño $q$.
En el proyectivo se retiran $q-1$ puntos de una recta.
Son de color cero $2q-1$ rectas de tamaño $q+1$, otras $98q-1$ de tamaño $q$ y la pareja restante de la recta recortada.
En ambos casos son de color uno las demás.
El primer perfil usa pagos dobles para ambos colores.
El segundo tiene $100q-1$ rectas en la minoría, atendida como en §8.
Los dos requieren la reserva especial, una vez cada uno.
El programa comprueba los cobros por nivel, las capacidades, las etiquetas estrictas y el presupuesto.
El [registro](planos_recortados.log) incluye las cuentas de ambos perfiles, sin construir las tablas de filas.
