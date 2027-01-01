# Revisión de cuatro colores con rectas internas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [CUATRO_COLORES_INTERNAS](CUATRO_COLORES_INTERNAS.md), en particular la proyección de las piezas y la contabilidad de las rectas internas. No usé enumeración.

## 1. Primer piso y listas superiores

Con masas unitarias y partes uno o dos, el salto máximo de dos garantiza la ventana entera de ancho uno. Si el primer piso es libre quedan $\sum_{r=1}^{n-2}\lfloor r/2\rfloor=\lfloor(n-2)^2/4\rfloor$ lugares para parejas. Cada una resta una unidad de Tutte. La caracterización de §2 es válida en ese formato, incluido $n=2$. Para $n=9$ hay doce lugares y para $n\ge10$ basta la cota por disjunción de pares.

Las rectas internas no alteran los emparejamientos de los tres tipos superiores de [CUATRO_COLORES_TERNAS](CUATRO_COLORES_TERNAS.md). Los pares entre clases siguen sin repetirse. Las construcciones de caminos y triángulo dan la ventana dentro de las listas de masa $M$, sin usar las letras pendientes de $A$. Si el primer corte de la lista nueva mayor que $z$ es $l$, la lista anterior tiene un corte entre $l$ y $l+\alpha$. Por tanto $P_j(z)\le P_{j+1}(z)+\alpha$ y $g_{j+1}(z)\le g_j(z)+\alpha$. La caída de la altura de base compensa ese aumento.

## 2. Proyecciones y ventanas

Para dos listas de masas $S,S-w$, si cada corte nuevo $l$ alcanza uno anterior $p\in[l,l+w]$, entonces
$$
 [0,l)\times[0,S-w-l)\subseteq[0,p)\times[0,S-p).
$$
Esto da la inclusión de las escaleras. La primera de $B$ se obtiene abriendo la última lista de $A$, borrando una letra máxima y, si corresponde, cerrando algunas parejas marcadas. Es precisamente la ventana anterior con $w=\beta$. Por anidamiento cabe toda la proyección de $T$, no solo su primera fila.

En la segunda opción de $B$ la primera lista está abierta y sus saltos miden a lo sumo $\beta$. Puede recibir cualquier segunda lista de la masa indicada. En los pisos posteriores los cortes del prefijo interno tienen sus testigos internos. Los de la cola avanzan exactamente $\beta$ al volver al piso anterior porque solo se van cerrando parejas. El llenado desde el último piso permite todo total hasta $(b-1)\min(c,d)$. Si $b=1$ en esa opción se tiene $Y=0$ y la cola está abierta.

Al entrar en $C$ se borra otra letra máxima de la palabra abierta. La primera composición interna libre permite la intercalación resultante. Sus saltos de a lo sumo $\gamma$ permiten cambiar de orden al segundo piso. Tras el último piso de $C$ quedan las letras de $D$ sueltas, incluso si $c=1$. Para $z$ en la letra de índice $i$ de $D$ desde cero, el grado unitario $d-3$ da altura proyectada de la dilatación a lo sumo $\max(0,(d-2-i)\delta)$, suficiente para la altura $(d-1-i)\delta$ de esa escalera.

En la junta $z=M-1$, la última letra de cada lista da $g_j=0$. La altura $(a-1-j)\alpha$ recibe la pieza de $A$ por la misma cuenta de grado. En rango menor que tres la pieza correspondiente es vacía. En la región central un máximo requiere el final de la columna, el final de un tramo de $g_j$ y el mayor exponente permitido en $y$. Su grado es $a\alpha+M-3$. Las piezas adjuntas alcanzan ese mismo grado tras los traslados.

## 3. Serie

En las columnas superiores, todo soporte que usa al menos dos puntos distintos de $A$ y uno de $T$ genera rango tres, por la hipótesis mixta. Para un único punto de $A$ se usa la escalera de $T$ de esa columna. La fórmula de [COLORES](COLORES.md), §2, permite así partir de las letras separadas. Cada fusión resta la corrección del tipo mixto correspondiente. Las piezas trasladadas cuentan los soportes de una sola de las dos clases de la partición $A,T$.

En el cálculo de $T$, al cambiar la composición interna de una clase manteniendo su masa, se cancela el término $u^S-1$ del numerador de rango dos. Solo cambia la suma de $u^l-1$ de sus partes. Esta diferencia es independiente de las letras añadidas de otras clases y del orden. Al multiplicarla por el factor del pivote y sumar los pisos se recupera la corrección interna de la pila dilatada. Esto también justifica usar composiciones de una sola parte tras una caída de rango, siempre que se mantenga la masa. Las fusiones $CD$ en los pisos de $B$ aportan aparte exactamente $Y$ veces la corrección $-[\beta]_u[\gamma]_u[\delta]_u$. La pieza de $D$ ya tiene su serie interna.

La prueba requiere el primer piso libre de $C$ y la alternativa indicada para $B$. No concluye para cuatro geometrías internas arbitrarias.
