# Revisión de los cinco tipos mixtos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [CINCO_TIPOS_TRES_COLORES](CINCO_TIPOS_TRES_COLORES.md). No usé enumeración.

## 1. Capacidades

Se tiene $S(k)-S(k-1)=b-k$. Si $H>0$, basta $k\le b-1$ porque $S(b)=S(b-1)$. El indicador agrega exactamente $u$ unidades y $b-u\ge k$. Las bajadas de $h_s$ ocurren al pasar de $s=b-u$ al siguiente piso y luego, si corresponde, desde $s=k-1$ hasta cero. Desde la segunda bajada se tiene $s=h_s$ antes de bajar.

Al crecer $s$, los valores positivos de $s-h_s$ crecen de a uno con a lo sumo una repetición. Solo el valor uno causa déficit al comparar $3\lfloor d/2\rfloor$ con $d$. Por ello el triple de la capacidad de $BB$ es al menos $3F-2$. Si la capacidad fuera menor que $F$, sería a lo sumo $F-1$, contradicción.

La pérdida de capacidad de $CC$ por piso respecto de $\lfloor c/2\rfloor$ es $\lceil h_s/2\rceil$ con $c$ par y $\lfloor h_s/2\rfloor$ con $c$ impar. En el primer caso la pérdida total es a lo sumo $H$. En el segundo es cero para $H\le b-1$ y a lo sumo $H-(b-1)$ en otro caso porque hay $b-1$ términos positivos. Esto alcanza por las dos cotas de $Y$. Los dos cupos usan letras de clases disjuntas tras reservar el prefijo. Para $H=0$ se conservan las capacidades completas. Si $r=\min(b,c)$ la condición sobre $H$ es automática, pues para $c<b$ se tiene $2S(c)-bc=c(b-c-1)\ge0$.

## 2. Entrada y conservación

Las $k$ parejas iniciales ya están cerradas en la última columna de $A$. La frontera con la cola es un corte. La orientación de las otras $d$ parejas deja todas las letras de $C$ agrupables de dos en dos, excepto la primera si $q$ es impar. Esto incluye $d=0$ y $q=0$. El transporte de los cortes de $p$ unidades a $p-1$ unidades es no decreciente, se mueve cero o una unidad y solo admite un destino impar en el extremo final. Por tanto ninguna pareja prevista de $BB$ se separa. Las parejas consecutivas de $C$ viajan al mismo corte y mantienen el orden. Con $p=1$ todo va al corte cero. Los testigos en la palabra abierta se convierten en testigos de la fusionada avanzando al final o retrocediendo al comienzo de la pareja, con salto a lo sumo $\beta$.

Mientras $h_s$ se mantiene, borrar la última $B$ de la cola conserva la agrupación de ambas clases y la posible $C$ suelta inicial. En la primera bajada se agrega una $C$ a la izquierda, que puede juntarse con esa suelta. En las siguientes ya no hay $B$ en la cola. La palabra abierta solo pierde una letra máxima por paso, así que se pueden volver a elegir las fusiones de cada piso sin perder la ventana.

La salida de $C$ y el pegado usan [TRES_COLORES_PARES_INFERIORES](TRES_COLORES_PARES_INFERIORES.md). La corrección adicional en Tutte es $-H[\beta]^2[\gamma]$. El resultado sigue condicionado a $H\le S(r)$.
