# Revisión independiente de Caminos con dos colores en las aristas

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable para CAMINOS_RANURAS.md. Revisé la prueba a mano sin consultar programas del autor. Tomé como lemas la familia y la entrada de Exteriores con pesos propios (EP), la frontera de Frontera con tres letras y el comienzo y la cuenta de Extremos. De Emparejamientos de centros (EC) solo se necesitan los signos, la observación sobre $k$ y la frontera del §7. No se requiere la tabla de terminales de EC ni su comprobación automática.

### Geometría e inventarios

Cada terna con dos centros define una sola arista. Dos aristas que comparten centro y tienen la misma marca deben usar letras inferiores distintas, por unicidad de la recta por el centro y una letra fija. La misma unicidad impide que una letra de una arista incidente aparezca en el emparejamiento de letras inferiores de ese centro. Por ello, si $d$ aristas de marca $i$ inciden en $a$, se tiene $s_a+2u_{ai}\le b_i-d$. Con una llegada y $b_i-s_a$ par ya se obtiene (1). Con diferencia impar, (1) excluye solo el caso de una única letra disponible. Dos aristas incidentes de la misma marca lo excluyen automáticamente.

Al recorrer cada camino consecutivamente, un centro recibe como máximo una arista. Si la recibe, en su fila se empareja la letra del centro anterior con una inferior. Si además emite otra, en la fila siguiente se usa el centro que acaba de entrar. No hace falta conservar el pago anterior. Pueden cambiar los nombres de las letras inferiores de una fila a la siguiente, pues los inventarios realizan los pesos de cada terna en su propia fila. La hipótesis de que no hay ternas de tres centros excluye otros cierres con letras antiguas.

### Situación 1

Para $s=0$ los tramos de ambos colores son no vacíos incluso con $\min(b,c)=1$. El resultado de Frontera con tres letras da una frontera con las sueltas de cada color impar que lo necesite. En un color par siempre se puede abrir la pareja del borde al recibir arista, porque la letra reservada reduce el máximo efectivo en uno. Basta el intervalo de centros entre ambos colores. Insertar en su extremo apropiado no exige que la marca anterior coincida con la nueva. Si no hay centros basta el arranque y la bajada de las filas de $B$.

### Situaciones 2 y 3

En la segunda situación, los tamaños centrales son al menos tres y las mixtas caben por $s_a\le M-4$. Los dos pares laterales de cada color añaden dos cierres al núcleo de EP. El cupo total es $\lfloor(b_i-s_a)/2\rfloor$. Un pago pierde exactamente un cierre disponible del color requerido, aunque haya una suelta en el núcleo. La hipótesis (1) cubre precisamente esa pérdida. En la tercera situación el núcleo tiene ambos tamaños positivos y ya ofrece todas las puras necesarias por la cota impuesta a cada color. El pago usa una de las sueltas laterales sin tocar el núcleo.

El orden de las letras en cada lado persiste tras abrir el pago anterior. Una nueva inserción puede hacerse aun en el mismo lugar del pago que se abre, situando el nuevo centro más cerca del color. Para un corte antiguo identifico su posición en la lista de letras individuales. Tras insertar el centro de peso $w$ se desplaza en cero o $w$. Si se pierde por un cierre nuevo con desplazamiento cero, el extremo final añade una letra que pesa a lo sumo $w$. Si se pierde con desplazamiento $w$, el comienzo del cierre resta a lo sumo $w$. Esto vale para las puras y para la pareja del propio centro entrante. Una letra anterior de peso mayor que $w$ queda suelta. Los dos límites del núcleo siguen siendo cortes y el desplazamiento de su comienzo es cero a la entrada derecha y $w$ a la entrada izquierda. Con los signos de EP salen las ventanas sin imponer monotonía de los pesos. El peso excepcional solo interviene como espesor final si se lo pone último como indica el enunciado.

### La fila de entrada y la serie

Con alguna mixta superior se tiene $2H+\sum_a s_a\le bc$ para $H=\#BBC$. Si $b\le c$ ya $k\le b-1$. Si $b>c\ge2$ y $k=c$, la minimalidad de $k$ da $H>(c-1)(b-c/2)$. El segundo miembro es entero y la diferencia entre $bc/2$ y él es $1-(b-c-1)(c-2)/2\le1$. Entonces $H\ge bc/2$, contradicción. Así se obtiene $k<M$ en todos los usos de las situaciones 2 y 3. Si todos los $s_a$ se anulan basta la situación 1, aun cuando $k=M$.

En la situación 2, para $k\le4$ queda $0\le k'\le2\le M-5$ y para $k\ge5$ queda $1\le k'=k-4\le M-5$. Esto incluye $M=7,k=4$. Se retiran cero, dos o cuatro mixtas para los lados, y la paridad de ambas cantidades sobrantes se preserva. A la izquierda el paso $XX$ a $[BB][CC]$ da avance $\beta-\gamma$. A la derecha $XX$ a $[CC][BB]$ da $\beta+(\gamma-\beta)=\gamma$ por el aumento central. Las copias de puras usando todos los cortes inferiores abiertos admiten respectivamente el final y el comienzo de la pareja. En la situación 3, $1\le k-2\le M-3$, de modo que necesariamente $M\ge4$ si hay mixtas superiores. Cada lado recibe una $X$ inferior sin corte interior.

En las dos situaciones $k'>0$ cuando se requiere contacto con una $C$ suelta y $c'-k'$ tiene la paridad de $c-k$. En la fila completa hay exactamente $k$ mixtas y se conservan los máximos de puras de ambos colores. La bajada se realiza con los tamaños originales, no con los del núcleo. La pieza inicial de $C$ permite rectas largas internas e ideal vacío en rango bajo. La cuenta por último punto exterior de Extremos resta una vez el producto de los tres factores de cada terna, incluidas las aristas, y las ventanas dan el pegado puro. No encontré objeciones.
