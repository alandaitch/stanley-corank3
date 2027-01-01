# Revisión independiente de los emparejamientos exteriores

19 de diciembre de 2026. Revisión por IA, Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [Emparejamientos de centros](MATCHING_EXTERIORES.md). Revisé el argumento sin consultar el programa del autor. Incluyo mi [control independiente](rev_matching_tabla.py), que se ejecuta con Python 3 en la carpeta de la nota y lee las palabras de su tabla. No encontré objeciones pendientes.

## Ronda 1. Hipótesis, signos y aristas

La condición de rectas largas garantiza que toda recta no contenida en $C$ con al menos tres puntos sea una terna. La unicidad de la recta por un par garantiza que al reservar la letra inferior de una arista se la puede descontar en los perfiles de sus dos extremos. Que dos aristas disjuntas compartan ese punto no cambia la cuenta. El centro de peso libre es uno solo, aislado y último. Así jamás se usa su peso para avanzar a otra fila.

Tomé las tres variables no negativas $\beta-\gamma,\gamma,w-\beta$. El peso de una $B$ tiene coordenadas $(1,1,0)$, el de una $C$ tiene $(0,1,0)$ y el del centro entrante tiene $(1,1,1)$. Para verificar un avance comparé cada coordenada con cero y con la coordenada del ancho de ventana. Estas desigualdades cubren empates y cualquier cociente entre pesos.

El control comprobó 149 terminales en las 21 filas de la tabla, incluidas las variantes, con máximos de puras después de restar la reserva. Verificó 767 comparaciones orientadas. Las de $C$ a $N$ se omiten en las principales que tienen variante, exactamente donde hay al menos una arista de marca $B$ en medio. En cada comparación del mismo tipo con $q,q'\ge2$ exigí la posibilidad de cambiar de signo al invertir el orden. Si el número de paquetes $XX$ ordinarios cambia, se tiene $q\le1$ en el lado con menos de esos paquetes. Esto fuerza el signo apropiado o deja ambos disponibles. Por tanto orientar una arista no restringe la orientación de otra.

También comprobé directamente 215 cierres permitidos de arista. Se incorpora el peso $w$ y se fusiona la reserva con el entrante antes de buscar los nuevos cortes. La comparación incluye los extremos, de modo que subsisten los testigos de enlace con las dos listas exteriores. En la transición siguiente ambos elementos vuelven a separarse. Probar la ventana desde la fila antigua sin ese cierre cubre todos los cortes de la fila que sí lo tenía.

## Ronda 2. Entrada y terminales izquierdos

Con alguna $s_a>0$ vale $2H+\sum s_a\le bc$ por disjunción de los pares $BC$. Si $c\ge2$ y $b>c$, la diferencia $bc/2-(c-1)(b-c/2)$ no crece con $b$ y vale 1 para $b=c+1$. Por integridad del segundo término se excluye $k=c$. Si $b\le c$ se tiene $k\le b-1$. El caso $c=1<b$ requiere probar $j=1$ con $r=1$ y $p=2,3$, incluido en el control.

Probé por permutación de bloques 198 entradas ordinarias de tamaño $(p-1,r)$ y revisé las tres entradas que pierden una pareja. Para I probé además 22 entradas con igual inventario y dos $X$, y ocho entradas $XX$ con desfase final $\gamma$. Verifiqué los ordinarios y los paquetes fijos por separado, incluidos los desfases iniciales $0,\gamma,\beta$. Como contraste ensamblé 1 486 empalmes completos posibles según las reglas de la tabla para $b+c\le12$. Este último control es suplementario.

- En D, para $m=2$ y $k>0$ par, el terminal inferior sin mixtas tiene $r$ par. No deja una $C$ aislada lejos de las $X$. Para $m=3$ y $k>0$ par se retienen dos mixtas y el contacto se verifica directamente.
- En I, $k\ge2$ implica $h\ge1$ y $k-2\le2h-1$. Si se reservan dos $X$ bajo el terminal con igual inventario, el especial pierde una $B$ con $BS$ o $XC$. Si usa $XC$, el terminal tiene $r$ par y esa $C$ suelta toca la única $X$ local. Si $r=3$ y $k$ es par, la suelta queda junto a una $X$ del terminal.
- En I con $r=3$ y $k\ge3$ impar siempre se tiene $p=2$. Bajo el terminal $XX$ consume una $C$ menos. En el especial $XS$ consume una $C$ más y una $B$ menos. El desfase final es $\gamma+(\beta-\gamma)=\beta$. Desde los cortes abiertos de $XS$ los avances internos hacia $LS$ son $\beta,\beta-\gamma$, y hacia $XX$ son $\gamma,0$. No sobra ninguna suelta.
- En la excepción de I con $k=0$, los tamaños $b,c$ son pares y $b\ge2$. La palabra inferior empieza con $CBC$, por lo que borrar primero la $B$ central produce $CC$. Se recupera de inmediato la pareja perdida, sin afectar ninguna $BB$. La pérdida inicial cabe pues $H=0$, $bc$ es par y $2\#BCC+\sum s_a\le bc$.

Para el resto del descenso coinciden las hipótesis de [Exteriores con pesos propios, §5](EXTERIORES_PESOS.md). El contacto solo se pide al comenzar con alguna mixta. Las retiradas previas de letras $B$ ajenas a mixtas mantienen el contacto de la eventual $C$ impar con una $X$.

## Ronda 3. Frontera y serie

Con $s_a=0$ para todos los centros, [Frontera con tres letras, §1](FRONTERA_TRIPLES.md) admite $s=0$ y deja a ambos colores en la frontera. Un tamaño uno da directamente una suelta. Un tamaño par positivo da una pareja de borde que puede abrirse, pues la arista excluye una letra de su color del emparejamiento del centro con la base. Los cierres anteriores no inmovilizan el borde en la fila siguiente. Al insertar el centro en su intervalo, cada corte viejo se desplaza en cero o en $w$. Para un cierre que tape el corte desplazado se llega al final en el primer caso y se retrocede al principio en el segundo. Esto usa el peso de una sola letra del cierre y nunca hace falta acotar el de un centro anterior.

La primera fila de $B$ consta de unidades y dobles de $\gamma$, incluso si $b=1$ o $C$ tiene rango bajo. Le corresponde la proyección de [Extremos](EXTREMOS_TIPOS.md). Cada arista resta su producto con los dos pesos concretos de sus centros y el peso de la reserva. Las otras ternas exteriores a $C$ se cuentan por sus tres pesos como en la pila virtual. Conservo la distinción entre pesos propios de los centros y cantidades por color de la base. El argumento de serie y pureza de esa referencia solo necesita las ventanas y la cuenta por último punto exterior, que aquí se verifican.
