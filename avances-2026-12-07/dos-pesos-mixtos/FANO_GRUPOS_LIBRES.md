# Siete grupos de tamaños libres sobre Fano

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Teorema

Sea $N$ simple de rango tres. Repartimos sus puntos en siete grupos indexados por los puntos de Fano. El grupo $i$ tiene $m_i\ge1$ puntos de peso entero común $a_i>0$. Las únicas rectas de más de dos puntos son ternas que usan tres grupos de una recta de Fano, con un punto por grupo.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura. Los siete tamaños y los siete pesos son arbitrarios. No hace falta completar las ternas ni imponer regularidad a sus cantidades.

La prueba es a mano. Permite grupos vacíos por la variante de §5. No trata todas las geometrías con siete pesos. En particular no admite en el enunciado ternas internas de un grupo.

## 2. Copias incompletas

Damos el mecanismo para cualquier orden de grupos en el que las ternas posibles de grupos no repitan pares. En cada grupo borramos todos sus puntos seguidos. Una terna de grupos $p,i,j$, con $p$ primero en el orden, pide $f$ fusiones de la pareja $i,j$ durante los $m_p$ pisos del grupo $p$. Como ningún par real se repite,
$$
 f\le m_p\min(m_i,m_j).
$$
Esas parejas de grupos en un mismo piso son disjuntas.

Usamos copias numeradas $t=1,\ldots,\max m_i$. En los pisos de $p$ la copia $t$ tiene una letra de cada grupo posterior $i$ con $m_i\ge t$. No depende de si $m_p\ge t$. Podemos fusionar una pareja solo cuando están ambas letras. Como en [REPLICAR_PILAS, §4](REPLICAR_PILAS.md), escribimos $f=um_p+v$ con $0\le v<m_p$. Dejamos la pareja cerrada en las primeras $u$ copias. Si $v>0$, en la siguiente copia la cerramos en los últimos $v$ pisos del grupo. Se reparten así todas las demandas.

Concatenamos las copias por $t$ creciente. En el primer piso de $p$ ponemos un separador de peso $a_p$ tras cada copia con $t<m_p$. Los quitamos de a uno hasta el último piso de ese grupo. Los pasos dentro del grupo solo suprimen un separador y cierran parejas. Se conserva la ventana.

Al pasar al grupo siguiente $q$, sea $b=a_q$. Para $t\le m_q$ la copia anterior pierde una letra de peso $b$. Ambas copias empiezan en la misma posición por los separadores de las copias anteriores. Para $t>m_q$ no pierde ninguna letra, pero el comienzo anterior está $b$ más adelante que el nuevo. Por tanto para un corte local nuevo $l$ pedimos un corte local viejo $c$ con
$$
 l\le c+\epsilon_q\le l+b,\qquad
 \epsilon_q=\begin{cases}0&t\le m_q,\\ b&t>m_q.\end{cases} \tag{1}
$$
Todo extremo de una copia sirve para el extremo correspondiente, incluso en una lista vacía. Los separadores no introducen otros cortes. Para verificar (1) alcanza tomar la lista anterior con todas las parejas posibles cerradas y la nueva con todas abiertas. En efecto las aperturas conservan los cortes existentes.

## 3. Listas para Fano

Usamos el etiquetado de [Fano en conos, §2](../../avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md). Los puntos 1 y 2 son los dos de menor peso en ese orden. El punto 5 completa su recta. De los cuatro restantes, 6 tiene peso máximo. Las rectas por 6 con $1,2,5$ determinan los terceros puntos $4,3,0$ respectivamente. Así
$$
 a_1\le a_2\le a_3,\qquad a_2\le a_4\le a_6,
$$
y las ternas posibles de grupos son $013,024,056,125,146,236,345$.

Borramos los grupos en el orden $5,6,4,3,2,1,0$. En cada copia $t$ ponemos $x_i=a_i$ si $t\le m_i$ y $x_i=0$ si no. En la tabla se escriben índices. Se suprimen las letras ausentes. Los paréntesis indican parejas que podemos cerrar y el orden dado rige al abrirlas. Si queda un solo miembro de una pareja va individual. No se forman parejas nuevas.

| Grupo borrado | Lista en la copia |
|---|---|
| 5 | $(0,6),(1,2),(3,4)$ |
| 6 | $0,(1,4),(2,3)$ |
| 4 | $(0,2),1,3$ |
| 3, si $x_3>0$ | $(0,1),2$ |
| 3, si $x_3=0$ | $2,(0,1)$ |
| 2, si $x_2x_3>0$ | $0,1$ |
| 2, si $x_2x_3=0$ | $1,0$ |
| 1 | $0$ |
| 0 | vacía |

Los ceros de peso son solo una convención de cálculo. En particular no exigimos que las desigualdades de los $a_i$ se mantengan al reemplazarlos por $x_i$.

## 4. Todas las ventanas

En cada paso damos el testigo **ya aumentado** en $\epsilon_q=a_q-x_q$ de (1). Es suficiente que el testigo menos el corte nuevo esté entre cero y $a_q$. Contamos los extremos. La supresión de letras de peso cero solo puede hacer que algunas sumas coincidan.

**De 5 a 6.** Los prefijos interiores de la nueva lista abierta son
$$
 x_0,\quad x_0+x_1,\quad x_0+x_1+x_4,\quad x_0+x_1+x_4+x_2 .
$$
Para los dos primeros usamos $x_0+a_6$, pues $x_1\le a_6$. Para el último usamos $x_0+a_6+x_1+x_2$, pues $x_4\le a_6$. Para el tercero, si falta 4 es el segundo corte. Si está 4 sirve el mismo testigo del último porque $x_2\le a_4=x_4\le a_6$.

**De 6 a 4.** Los prefijos son $x_0,x_0+x_2,x_0+x_2+x_1$. Para el primero usamos $x_0+\epsilon_4$. Para el último usamos $x_0+x_1+a_4$, pues $x_2\le a_4$. El segundo coincide con el primero si falta 2. Si está 2 usamos el testigo del último, pues $x_1\le x_2=a_2\le a_4$.

**De 4 a 3.** Si está 3 los cortes son $x_0,x_0+x_1$. Los testigos son $x_0+x_2,x_0+x_2+x_1$. Basta $x_2\le a_3$. Si falta 3 los cortes son $x_2,x_2+x_0$. Los testigos son $a_3,a_3+x_0+x_2$. El primero es el extremo inicial viejo trasladado, válido por la misma desigualdad.

**De 3 a 2.** Si ambos están, el corte $x_0$ usa $x_0+x_1$ y $x_1\le a_2$. Si falta alguno, el corte $x_1$ usa $a_2$. En efecto, si falta 2 es el extremo inicial viejo trasladado. Si solo falta 3, la lista anterior empieza por 2.

**De 2 a 1 y de 1 a 0.** Las listas nuevas no tienen cortes interiores en las copias. Los extremos cumplen (1).

Queda probada la ventana global. En cada piso la masa es la de todos los puntos aún presentes después del borrado. La corrección virtual por cada pareja cerrada es el producto de los tres factores de pesos con signo negativo, como en REPLICAR_PILAS, §4. Coincide con la corrección de cada terna real. Las ventanas dan el cierre por divisores y cada esquina al final de su piso tiene grado igual a la masa original menos tres. Esto prueba el teorema. $\square$

## 5. Grupos vacíos y límite del orden fijo

Asignamos $a_i=0$ a cada grupo vacío antes del etiquetado, desempatando los mínimos y máximos de modo arbitrario. En su lugar intercalamos una única lista auxiliar sin separadores ni fusiones, sin espesor. No hacemos la división por $m_i$ en un grupo vacío. Todas sus demandas son nulas. En el paso que entra en esa lista no se pierde ninguna letra ni se traslada el inicio de ninguna copia. Vale (1) con $a_i=0$. El §4 solo usa desigualdades débiles y la condición $x_i>0$ para letras realmente presentes. Por composición de ventanas, los pasos de ancho cero se pueden suprimir. Si hay listas auxiliares iniciales o finales se descartan directamente. Las listas sin espesor no contribuyen a la serie. Se admiten así grupos vacíos.

Mantener el orden original en todas las copias, suprimiendo solo las letras ausentes, falla ya localmente. Tomemos $a_0=10$, $a_1=1$, $a_2=a_3=a_4=3$, $a_5=4$ y $a_6=11$. Supongamos en la segunda copia que falta 3 y están 0, 1 y 2. La lista vieja de 4 con la pareja cerrada es $(13,1)$ en masas. El orden original abierto de 3 pediría primero 10. Los cortes viejos con traslado son $3,16,17$, fuera de $[10,13]$. Por ejemplo, se pueden tomar todos los tamaños dos salvo $m_3=1$ y las cuatro ternas del diseño transversal sobre $0,2,4$ como únicas ternas. Entonces la copia anterior existe y exige esa fusión. Todo corte anterior a esa copia en la lista vieja tiene coordenada trasladada a lo sumo 3. Su final queda más allá de la ventana. No ayuda ningún corte exterior. El orden alternativo del §3 evita este fallo.

[Revisión independiente](REVISION_FANO_GRUPOS_LIBRES.md).
