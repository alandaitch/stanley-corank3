# Revisión independiente del giro con piezas exteriores

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé la prueba de [GIRO_EXTERIORES](GIRO_EXTERIORES.md), incluyendo el orden reflejado y el caso de masa extrema. Los tres grupos forman la partición del matroide. No se requiere que sus tres pesos sean distintos.

## Primer piso

Para $R_1(V)<k$ y $k>1$, los $k-1$ pisos interiores tienen masas $n-2,\ldots,K$. Las etiquetas positivas de la única cadena decrecen estrictamente y la mayor es a lo sumo $k-1$. La parte resultante mide a lo sumo $J+1\le K-1$. Cabe dejando otra parte en cada uno de esos pisos. Si $k=1$ no hay etiquetas positivas ni pisos interiores.

Las cantidades de partes de tamaño al menos $i+1$ en los primeros $k$ pisos coinciden con $R_i(V)$ para $i\ge1$. Así se fijan todas las multiplicidades de tamaño mayor que uno. La suma de masas fija las unidades. En la serie de las escaleras el término de cada parte depende de su masa, con desplazamiento que cancela el índice del piso. Esto justifica conservar la serie sin realizar una restricción sobre $n-1$ puntos.

La primera composición de la pila intercalada usa $m$ letras de peso $a$ y $n-1$ de peso $b$. Si $m\ge n$, después de las primeras $n-1$ parejas queda el tramo de $m-n+1$ letras de peso $a$. Sus cortes propios se trasladan en $b$ dentro de $P$. Si $m<n$, la letra final nueva de $P$ no elimina cortes del tramo suelto. La primera composición admite cualquier segunda composición de masa menor en $b$ porque sus saltos son a lo sumo $b$. Desde entonces las letras de $U$ quedan al final. Incluso en el paso a una sola parte de $V$ su borde derecho se apoya en el anterior con diferencia $b$. La junta con la pieza interna de $U$ es la de [PILA_ARCOIRIS](PILA_ARCOIRIS.md).

## Giro y piezas internas

Cuando $R_j(X)\ge k_X$, los $j$ pagos máximos de la primera cadena mantienen un bloque de al menos $j+1$ unidades. En el piso $s$ el extremo correspondiente deja altura a lo sumo $t-s-1-j$. La dilatación da (1), incluyendo los dos extremos enteros de las coordenadas. Si un punto cumple la cota global $y+z+2\le D-c$, el intervalo $[z+1,D-y-1]$ es interior y su longitud es al menos $c$. Por eso contiene un corte propio cualquiera sea el orden de las partes de $P$.

En el giro directo, la pieza de $U$ queda antes de $L=(m-1)a$ por (2). La de $V$ se gira completa. En su junta con $z=L-1$ hay que cubrir $y=a+v$, con $i=\lfloor v/b\rfloor$. La cota (2) da $y<nb$. La altura que ofrece la cuadrícula menos $(n-2-i)b$ es
$$
 a+b+ib-b\lfloor(a+v)/b\rfloor\ge a+b-b\lceil a/b\rceil\ge0.
$$
Esta cuenta sigue siendo válida si el peso llamado $a$ después de reflejar supera al llamado $b$. La proyección usa solo la suma $y+z$, invariante bajo el giro. La rotación de toda la región conserva las esquinas de grado $D-3$ y la serie. Para $m=1$ no hay junta que verificar.

Si $b>ma$, (2) obliga a que la pieza de $U$ sea vacía. La cuadrícula orientada como en §4 queda bajo el corte inicial $c$. La pieza de $V$ alcanza la junta por la cota unitaria de grado en [SERIE](SERIE.md) y su proyección por (2). Cuando $m=n=1$ la base es vacía.

Finalmente puede usarse $P$ con todas las parejas aun si las ternas reales son menos. Abrir parejas solo agrega cortes. Por ello el argumento de [GIRO_DOS_RECTAS, §3](GIRO_DOS_RECTAS.md) sirve incluso con cero ternas y sin ordenar $A$ respecto de $a,b$.

**Alcance.** El dictamen se refiere al argumento matemático. No repetí el control de los 48 ejemplos. Sigue fuera de este criterio el caso denso en $V$ con $U$ de rango tres y $R_{\lceil b/a\rceil}(U)<k_U$.
