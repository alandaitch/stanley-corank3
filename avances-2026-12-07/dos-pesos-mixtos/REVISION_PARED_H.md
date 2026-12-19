# Revisión independiente de la pared de H

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

Revisé [PARED_H](PARED_H.md). La deducción es válida con el cierre asistido de H. Revisé la extracción de las piezas y sus pegados. No repetí el cómputo de [CIERRE_H](CIERRE_H.md), que tiene [otro control](REVISION_CIERRE_PROGRAMA.md).

## 1. ¿Alcanza lo que probó H?

La afirmación de H sola no proporciona una pared elegible. Revisé la cadena de reducciones. Con núcleo simple de rango tres, un fallo de los tres procedimientos de §1 permite repetir las cotas necesarias de H.

- Para $H=2$ usamos el tablero ordinario con cero niveles exteriores. Basta $z<n-2$ por grado. Así no se precisa una recta máxima en este caso del Corolario 20 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md).
- Para $H=3$ sirven los Corolarios 18 o 19 de RY. Para $4\le H\le B+1$ se usa [SALIDAS_H](SALIDAS_H.md). Solo emplea esos pegados de RY o el tablero ordinario de cuarto rayo. Aquí $B$ es el segundo tamaño de rayo.
- Para $H\ge B+2$ con $H_2\le B+1$ se usa el tablero de [EXTERIOR_H](EXTERIOR_H.md) o el pegado de RY. El resto usa los dos tableros de [UMBRAL_H](UMBRAL_H.md), los mismos pegados y la variante de la fila duplicada de CIERRE_H. Cambiar $z_1$ por $z_2+1$ como segunda fila que paga $z_2$ no cambia ninguna etiqueta de la cadena forzada.

En particular, las contradicciones obtenidas bajo fallo de H siguen valiendo bajo fallo de todos estos procedimientos. En la torre mixta la posición inicial es el máximo valor disponible. Si no hay parte alta, esto se debe al orden decreciente de los descensos por su tope. Por tanto, el menor de los dos largos de la pared es exactamente $n-A$.

## 2. Extraer la pieza de núcleo del tablero ordinario

Los largos positivos $z_i$ decrecen estrictamente y son menores que $k$. Al restituirlos tenemos una fila para cada etiqueta y una segunda para la primera, pues $z_1>z_2$ si ésta existe. La contribución de nivel $i$ es $z_{i+1}$. Con las exteriores se obtiene la suma de $(|F|-1-i)^+$ sobre todas las rectas de $Q$ menos el rayo final si tiene al menos dos puntos. Restando niveles se obtiene el conteo (C) de RY para las partes de tamaño al menos dos. Para un rayo final unitario, $n-k=1$ y la corrección de (C) es cero.

Con $n-s$ partes unitarias disponibles como capacidad de cada piso, la transición de RY, Lema 4, tiene siempre pérdida uno. Podemos poner primero el ladrillo de una cadena ordinaria que alcance el último nivel exterior $H-2$ si éste es positivo. Al principio mide al menos $H-1$. Incluso si no hay cortes, la altura horizontal es a lo sumo $n-1-(H-1)=n-H$. El anidamiento conserva esa cota. El ladrillo forzado va al final. Mientras vive, cada vez que decrece es el último afectado y no deja un uno detrás.

El posible piso de una sola parte aporta cero a la fórmula de serie. Sus sucesores no pueden tener cortes propios. En efecto, un testigo de un corte propio nuevo tendría que estar entre uno y el total anterior menos uno. En los pisos $s\le z_2$ la parte final es $j_s\ge2$ y satisface $s+j_s\le n-g_f<n$. Así esos pisos tienen cortes. En ellos las alturas del núcleo y de la torre sobre la cara coinciden. Después, $j_s\le1$ y la altura de la torre basta. Todas las esquinas defectuosas están en la zona de coincidencia.

## 3. El segundo pegado

Para dos excepciones sea $d$ el número de ordinarios sobre su recta. Si $d>0$, el rayo correspondiente por $p$ mide $d$ y por tanto $d\le A$. El largo menor de la primera pared es $n-A\le n-d$. Tomamos ese eje como común. La segunda pared termina en la clase de tamaño $d$ y alcanza $n-d$. Esto cubre el extremo de la arista deficiente aun cuando la primera pared sea más corta. Para $d=0$ no se exige igualdad. El núcleo se proyecta en $j<n-d$ y por grado satisface $x+1\le n-2-j$. La segunda pared ofrece $n-e(j)$ en esa posición. Alcanza porque la clase allí tiene tamaño a lo sumo dos. Tras dilatar, el largo de arista es $w(n-d)$, y la inclusión de los maximales deficientes de la primera pared se mantiene por bloques.

Para una recta completa, llamemos $a$ al peso de $p$, $D$ a la masa de su lista opuesta y $W=nw$. La caja ocupa $[0,a)\times[0,D)\times[0,W)$ en el orden $x,y,z$. La pared de $p$ se traslada por $D$ en $y$. Su largo en $z$ es a lo sumo $W$, suficiente para descender a la caja. Si un maximal suyo tiene grado bajo, al subir en $x$ desde $a-1$ se llega al núcleo trasladado, pues su proyección contiene ese maximal.

El último centro opuesto puede colocar su único rayo largo al final si la cota es en $z$, o al comienzo si es en $x$. En ambos casos el tamaño de ese rayo es a lo sumo $H$. En los demás bloques basta la desigualdad de grado anterior. El resto de la lista usa refinamiento hacia atrás o tamaños largos crecientes con una sola orientación. En el tramo largo de salida el extremo de llegada no baja. Fuera de él basta un peso de llegada al menos $w$ en el segundo método. No se intercambian los ejes a mitad de la lista.

La revisión confirma las dos familias indicadas. Una segunda excepción con varios rayos largos arbitrarios queda fuera de este argumento.
