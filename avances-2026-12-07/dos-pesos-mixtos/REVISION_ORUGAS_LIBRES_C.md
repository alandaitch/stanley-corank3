# Revisión de Marcas libres con exceso impar del lado liviano en orugas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión independiente en papel sin consultar programas ni registros. No hay prueba general.

Dictamen favorable para [Marcas libres con exceso impar del lado liviano](ORUGAS_LIBRES_C.md).

## Ronda 1. Patrones, inventarios y extremos

Tanto $G$ como $K$ tienen pasos de tamaño uno, contando la excepción $K(1)=1$ y el origen. En el primer grupo $K$ da $1,0,-1,-2$ y $G$ da $-1,-2,-3,-2$. En los demás grupos la primera entrada de $K$ se sustituye por $-1$. En todas las longitudes se cumple $0\le K(m)-G(m)\le2$ con valores pares y el corte vecino $K(m+1)$ dista exactamente uno de $G(m)$. Estos signos permiten conservar todas las comparaciones de [Orugas con marcas libres](ORUGAS_MARCAS_LIBRES.md).

Las primeras dos filas coinciden con las fórmulas de Orugas impares, incluida $CCX^{2n+1}$. En la tercera, desde $BS$ se parte con $-1$ en longitud tres. Las $X$ conservan ese valor en los impares. La terminación antes de $U$ es $C$ desde residuo tres si $j$ es par y $BS$ desde residuo uno si es impar. Ambas terminan en residuo cero con $-2$. En la cuarta, para $j$ par y $h>0$, el inicio $BCS$ da el primer grupo de $K$. Cada $LS$ sigue su patrón y $LC$ llega a $-1$ en residuo tres. Para $h=0$ alcanza $BCC$ en ese mismo residuo. Con $j$ impar y $j\le2n$, desde residuo dos con exceso cero, cada copia de $SL$ recorre $-1,-2,-1,0$. Luego $C$ deja $-1$ en residuo tres. Para $j=2n+1$ se llega allí directamente mediante $XC$. El resto de $X$ conserva $-1$ en los impares y la última $C$ termina en $-2$.

La tercera fila cuenta las máximas puras después de reservar $B$. La cuarta, con $j$ par, deja una $B$ y tres $C$ individuales, más $h$ parejas de cada tipo. Con $j$ impar deja dos $C$ individuales y $h+1$ parejas de cada tipo en el rango ordinario. En el índice máximo solo quedan las dos $C$. Las dos incidencias de marca $C$ garantizan las dos letras individuales y en el caso par una tercera por paridad. Al reservar una única $C$ para $j=2n+1$ también hay al menos dos por paridad. Todas las disponibilidades pueden asignarse a la parte activa abriendo allí puras antes que en la cola. Para $n=0$ la cuarta fila par es $BCCC$ y la impar $XCC$, que cumplen las mismas reglas.

## Ronda 2. Cierres y cola

Tras abrir las parejas sobrantes, las dos filas $G$ terminan en $B$ o $X$ y las dos $K$ empiezan con $B$ o $X$. Por tanto siguen disponibles los cierres iniciales de peso $\beta$. En el cambio de marca entre hermanos se conserva el lado del progenitor y se aplica el signo de la comparación correspondiente. Cuando el interior espera a derecha se lo coloca entre la parte activa y los centros ya exteriores. La reserva nueva elimina el corte derecho de la parte activa, cuyo sustituto retrocede $\beta$ antes de sumar el peso $w$ de la hoja que entra. Se mantiene $0\le w-\beta\le w$.

La cola queda siempre por fuera de todos los centros. Su origen avanza el peso completo de la letra insertada. Si el corte intermedio de una antigua pareja abierta desaparece, se puede usar el comienzo de esa pareja con avance $w-\gamma\in[0,w]$. La entrada inferior, los aislados sin sueltas y la llegada a una raíz de tipo $G$ son los de Orugas impares para exceso de $C$. No quedan objeciones.
