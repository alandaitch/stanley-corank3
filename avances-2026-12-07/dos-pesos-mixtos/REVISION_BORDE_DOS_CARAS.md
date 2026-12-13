# Revisión del borde de las dos caras

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** La corrección propuesta es válida. El argumento para este borde solo requiere $v\ge8$. El resultado general de [DOS_CARAS_GRANDES](DOS_CARAS_GRANDES.md) conserva su umbral de $200$.

Sean $K$ y $J+2$ los tamaños de las dos mayores rectas, ambas de tamaño al menos tres, con $K+J=v-1$. Suman $v+1$, de modo que comparten un punto y cubren los $v$ puntos. Toda otra recta tiene a lo sumo un punto en cada una. Por tanto las restantes son pares.

Con $N=v-2$, $D=v-5$, $a=N-K=J-1$ y $b=N-J-2=K-3$ se tiene $a+b=D$. Además $K\ge\lceil(v+1)/2\rceil$ da $b\ge2$. Si $T_i=\binom{i+2}{2}$ para $i\ge0$ y $T_i=0$ para $i<0$, el interior pedido en grado $0\le i\le D$ tiene tamaño $T_i-T_{i-a}-T_{i-b}$.

Si $a\ge1$, restringimos el símplice de grado a lo sumo $D$ a $x<a$, $y<b$. La intersección de los dos conjuntos excluidos consta solo de $(a,b,0)$. El recuento excede en uno al objetivo únicamente en grado $D$. Eliminamos $(0,0,D)$, que pertenece al recorte. Es maximal y su único divisor inmediato $(0,0,D-1)$ conserva el sucesor $(0,1,D-1)$ porque $b\ge2$. Todo otro punto de grado menor conserva el sucesor en $z$. El traslado por $(0,1,1)$ y la unión con las caras concluyen como en la §1.

Si $a=0$, entonces $b=D$. El interior pedido en grado $D$ vale $T_D-T_D-T_0=-1$. Si $K=v-1$, el casi lápiz tiene $h_1=2$, pero las dos caras exigen tres monomios de grado uno. Ambas obstrucciones son necesarias sin suponer ninguna forma particular del interior.

Así, junto con los demás casos de la nota, para $v\ge200$ las únicas obstrucciones son una recta de $v-1$ puntos o una recta de $v-2$ puntos acompañada de una terna. Con una única recta de $v-2$ puntos y solo pares fuera de ella, el interior vacío sirve.

**Límite.** Para $v=7$, dos rectas de cuatro puntos que se cortan en uno dan $a=b=1$. El interior exige $(1,1,0)$ y la corrección pierde la pureza. Esta excepción queda fuera del rango considerado.
