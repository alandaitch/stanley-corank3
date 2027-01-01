# Revisión independiente de SECANTES_LOCALES

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [SECANTES_LOCALES](SECANTES_LOCALES.md) a mano. Tomé como insumos el balance y el lema de continuación de [MARCAS_LIVIANAS](MARCAS_LIVIANAS.md). Verifiqué las transiciones del prefijo, el coste y la entrada al tablero.

## 1. Ventana y desplazamientos

Si la masa pasa de $M$ a $M-w$ y $l$ es un corte propio nuevo, se tiene $0<l\le l+w<M$. La falta de un corte viejo en ese intervalo equivale a que esté estrictamente dentro de una parte vieja $[b,b+h]$, es decir $b<l<b+h-w$. Por tanto basta que en cada vieja parte de longitud mayor que $w$ el tramo desde el comienzo hasta $w$ antes del final quede cubierto por una parte nueva. Los extremos del tramo pueden ser cortes.

Al reemplazar una unidad por una liviana de peso $c$ tomada de la lista posterior a todas las pesadas, las pesadas posteriores al reemplazo se trasladan $w-c$ a la izquierda. Se conserva su ancho. Las otras pesadas no se mueven. Todas las demás partes anteriores miden a lo sumo $w$. Así funciona cada paso en el sentido de construcción, aun cuando el recorrido para fijar la disposición inicial se haya definido en sentido inverso. Estas operaciones reponen cualquier orden prescrito.

En una secante con una pesada, la suma $c$ de las livianas satisface $0<c\le w$. La pérdida de longitud junto a la pesada al formar la parte única es $gw-c-(g-1)w=w-c$. En cada uno de los $g-1$ pasos interiores es $w$. En la apertura es $c$. Las pérdidas suman $gw$ y cada una desplaza las pesadas posteriores en una cantidad admisible. La parte activa mantiene su inicio. Al abrir, la pesada cubre el segmento necesario de la parte anterior por $c\le w$. Esto incluye $g=1$ y $c=w$.

Con una secante sin pesadas se agrupan las livianas fuera del alcance de las pesadas. Al abrir, su peso máximo cubre todo el tramo exigido por (2) gracias a la hipótesis local. Las unidades sobrantes se pueden mantener al final. Dos secantes con marcas comunes se procesan en tramos distintos, con una disposición de marcas individuales entre ellos.

## 2. Presupuesto y pegado

El número de unidades preparadas para los futuros incrementos es a lo sumo $rK$. Las sustituciones de livianas piden a lo sumo $r$ unidades adicionales. Las reservas junto a pesadas piden a lo sumo $S$. La longitud elegida deja en particular $K$ unidades para cualquier secante sin pesada. Se usa una cantidad acotada de pasos adicionales porque hay a lo sumo $\binom r2$ secantes.

Se tiene $KT_0=o(n)$ por $SK=o(n)$ y $K=o(n)$. Además $T_0=o(\sqrt n)$ porque $S^2=O_r(SK)$. Si $e=O(nT_0)$, entonces $\sqrt{T_0}=o(n/\sqrt e)$ y se pueden elegir las dos escalas indicadas. La zona de las marcas mantiene masa constante durante todo el prefijo. Su coste extra al alinear y dividir es $O_r(KD)=o(n)$, por $K=O(\sqrt e)$ y $D=o(n/\sqrt e)$. Las cuentas de tamaños y margen de MARCAS_LIVIANAS se mantienen. En la rama de unidades basta el coste $nT_0=o(e)$.

Cada marca ocupa los $S_v$ lugares de sus secantes. En los otros $t-S_v$ pisos iniciales solo se usa su peso propio. Es posible porque $(n-S_v)/K$ supera a $t$ con margen que tiende a infinito. En la transición a la continuación se fusionan las unidades previstas junto a cada marca. En el resto de la composición vieja no hay dos cortes consecutivos de la retícula de paso $w$ que falten. Eso da la ventana hacia todos los cortes posteriores a las torres. El orden final es el de la proyección dada. La prueba queda condicionada a la existencia de esa proyección y a las hipótesis de crecimiento.
