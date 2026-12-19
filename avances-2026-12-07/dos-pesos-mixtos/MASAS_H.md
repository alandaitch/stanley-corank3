# Insertar centros en un eje después de H

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Dos excepciones

Sea $Q$ un conjunto de $n$ puntos de peso común $w$. Agregamos dos puntos $p,q$ de pesos propios $a_p,a_q$ en un matroide simple de rango tres. Sean $d=|Q\cap pq|$ y $h$ el tamaño máximo, en puntos de $Q$, de una recta por $q$ distinta de $pq$.

**Corolario.** Vale Stanley si
$$
 a_p\ge (h-1)w.
$$
No se exige nada más sobre las rectas de la geometría ni sobre $a_q$. Se pueden intercambiar $p,q$. La cota mejora en algunos casos por §2. Si $Q$ tiene rango menor que tres basta el caso de una recta y hasta dos exteriores de [CUBO](../h-salto/CUBO.md).

## 2. Más centros, sin exigir colinealidad

Sea ahora $Q$ de rango tres. Insertamos puntos $p_1,\ldots,p_r$ de pesos enteros positivos $a_1,\ldots,a_r$, con $r\ge2$. En cada paso consideramos la restricción formada por $Q$ y los puntos ya insertados, incluido el nuevo. Las clases de $p_i$ son las clases paralelas al contraerlo en esa restricción. Escribimos $M_i$ para la mayor masa de clase.

Para $i=1$ ponemos $m_1$ igual a la cuarta mayor masa de clase, o a $w$ si hay menos de cuatro. Para $i\ge2$ ponemos

- $a_{i-1}+d_i$ para la masa de la clase que contiene a $p_{i-1}$,
- $L_i$ para la mayor masa de las demás clases,
- $m_i=\min(a_{i-1}+d_i,L_i)$.

Sea $g_{i-1}$ el máximo común divisor de $w,a_1,\ldots,a_{i-2}$, con $g_1=w$. Definimos
$$
 D_i=\begin{cases}
 M_{i-1}&d_i\le m_{i-1},\\
 m_{i-1}&d_i>m_{i-1}.
 \end{cases}
$$
Sea $S_i$ la suma de las masas de las clases de $p_i$ que no contienen a $p_{i-1}$ y que miden más de $a_{i-1}+g_{i-1}$.

**Teorema.** Si para cada $2\le i\le r$ se tiene
$$
 S_i\le a_{i-1}+D_i, \tag{1}
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

La idea de reservar un extremo para la clase que contiene al punto previo viene de [PR-C](../../avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md). Aquí se arranca con una base de peso común de geometría arbitraria. La pared inicial puede tener maximales bajos. Se usa el otro extremo para las clases que exceden el salto básico. No se afirma una pila real.

*Prueba.* Insertamos $p_1$ mediante [PARED_H, §1](PARED_H.md) y el pegado del Lema 14 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md), con dilatación del fondo por $w$. En el eje de inserción la cara de coordenada cero del ideal resultante es la pared $B_1$ de la contracción, dilatada por $w$. Pusimos el centro precisamente sobre esa pared. No se necesita que sea pura.

Sea $W$ la masa de los puntos anteriores a $p_1$. Las dos longitudes de $B_1$ son $W-wg_f$ y $W-w\max_{j\ne f}g_j$, con $g_j$ los tamaños de los rayos en puntos de $Q$. Uno de los dos descuentos es $M_1$. El otro es al menos $m_1$. En efecto, en PARED_H se puede elegir como final el primer rayo o el cuarto por tamaño. Los pegados directos de RY usan el primero. Los dos tableros de [UMBRAL_H](UMBRAL_H.md) usan el primero y el cuarto. En [SALIDAS_H](SALIDAS_H.md) se usa el cuarto o el pegado directo. En [EXTERIOR_H](EXTERIOR_H.md) se hace lo mismo. Si todas las exteriores miden dos, elegimos el primero. Con menos de cuatro rayos basta la positividad de ambos descuentos.

Pasemos al punto $p_i$, $i\ge2$. Ahora escribimos $W$ para la masa anterior a $p_{i-1}$. Suponemos que la cara $B_{i-1}$ sobre el eje usado mide $W-M_{i-1}$ en una dirección y a lo sumo $W-m_{i-1}$ en la otra. Además tiene grado a lo sumo $W-2$ y está formada por bloques de lado $g_{i-1}$ en la grilla de ese paso. Ya se comprobó para $i=2$.

Si $d_i>0$, esos puntos de la recta $p_{i-1}p_i$ constituían una clase al contraer $p_{i-1}$ antes de insertar $p_i$. Así $d_i\le M_{i-1}$. Podemos nombrar las dos coordenadas de la cara como $z,y$ de forma que todo punto de la cara cumpla
$$
 z<W-d_i,\qquad y<W-D_i.
$$
Ordenamos las clases de $p_i$ con las de $S_i$ al principio, después las demás salvo la de $p_{i-1}$ y al final esta última. Antes de la clase final colocamos las clases por masa no creciente. Su primera masa es $L_i$.

La escalera nueva tiene masa $W+a_{i-1}$. Una parte de masa $l$ con prefijo previo $c$ ofrece altura $W+a_{i-1}-c-l$ sobre $c\le z<c+l$. Todo punto de la cara queda antes de la última parte. En el tramo inicial de masa $S_i$ la altura ofrecida es al menos $W-D_i$ por (1). En cada parte restante antes de la última, $c$ es múltiplo de $g_{i-1}$. Si un punto de la cara tiene $z\ge c$, su bloque incluye una celda de abscisa al menos $c+g_{i-1}-1$ y la misma ordenada $y$. Por grado
$$
 y+1\le W-c-g_{i-1}\le W+a_{i-1}-c-l,
$$
donde se usó $l\le a_{i-1}+g_{i-1}$. Esto prueba la inclusión.

Pegamos por [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). La nueva cara de coordenada cero es esta escalera, de grado $W+a_{i-1}-2$. Sus descuentos son $a_{i-1}+d_i$ y $L_i$, es decir, $M_i$ y $m_i$ en algún orden. Cada parte es múltiplo de $g_i$, así que la nueva grilla también sirve. La inducción queda cerrada. $\square$

En §1 tomamos $p_1=p$ y $p_2=q$. Si $a_p\ge(h-1)w$ entonces $S_2=0$, como se quería.

## 3. Un caso con pesos arbitrarios y otro límite

Para dos centros de pesos cualesquiera supongamos que $q$ tiene un solo rayo de tamaño $s\ge3$ fuera de $pq$ y todos los demás son unitarios. Supongamos además que $p$ tiene un rayo de tamaño al menos $s$ y que $d$ no supera el cuarto tamaño por $p$, usando uno si no hay cuarto. Entonces $D_2=M_1\ge sw$ y $S_2\le sw$. Basta (1). Si $a_p\ge w$ se pueden admitir además pares en los demás rayos de $q$.

**Intento fallido.** No se puede cubrir una cantidad arbitraria de clases grandes usando solo la longitud vertical inicial. Con $w=1$, $a_p=2$ y $Q$ formado por ocho puntos en dos rectas de cuatro disjuntas, agreguemos $p$ libre y $q$ común a las prolongaciones de las dos rectas. Las demás rectas son pares. Aquí $d=0$, $D_2=1$, $S_2=8$. La primera clase de cuatro ya excede $a_p+D_2=3$. Esta obstrucción se refiere al orden indicado. Al intercambiar $p,q$ los rayos por $p$ son unitarios y sí alcanza el criterio.

[Revisión independiente](REVISION_MASAS_H.md).
