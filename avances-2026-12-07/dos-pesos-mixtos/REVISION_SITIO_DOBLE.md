# Revisión de Una clase adicional en el primer sitio

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

## Ronda 1. Inventarios, preparación e hipótesis

Dictamen favorable para [Sitio doble](SITIO_DOBLE.md) en la versión que pide un conjunto independiente $D$ de peso común. Revisión en papel sin consultar programas ni registros del autor. Verifiqué por separado [Sitios unitarios](SITIOS_UNITARIOS.md).

La condición de independencia se aplica a los centros que aparecen juntos en $F_a$. En particular dos de $D$ no pueden exigir adherencia en una misma fila, aunque varios estén presentes. La identidad de la letra distinguida se puede elegir de nuevo en cada fila porque las otras no tienen adherencia y el peso de la elegida es constante. No se identifica a dos centros distintos. Siempre se usa el centro real exigido por la arista. Si ese conjunto es vacío se usa la referencia directamente. Si el último centro de peso libre pertenece a $D$ nunca aparece como letra y su peso no condiciona las ventanas. En cualquier uso efectivo de un miembro de $D$ se tiene $1\le b\le W$.

Con dos adherencias en el sitio primero queda al menos un sitio libre a su derecha, pues a lo sumo $n$ centros reciben adherencia. El primer sitio aporta dos unidades, los siguientes hasta el sitio omitido aportan una cada uno, y al omitirlo se anula el exceso. Los siguientes sitios libres son suficientes, pues quedan $n-|F_a|$ unidades y el emparejamiento real es disjunto. Los inventarios posteriores conservan exactamente los excesos de cero o uno. Cuando $n=1$ solo se aplica el caso sin doble adherencia. Para los demás sitios el primer sitio modificado solo aporta datos de frontera, masas totales y la separación mínima de los cortes. La verificación de zonas de la referencia admite esos datos incluso leyendo al revés.

La preparación excepcional para una pareja ordinaria depende de datos ya fijados de la fila siguiente. No existe conflicto con la preparación de los sitios posteriores. Si hay una sola mixta puede ir al comienzo cuando no usa la distinguida o al final cuando la usa. Con dos mixtas los centros respectivos son distintos. La regla para una distinguida suelta con una pareja ordinaria al lado deja espacio para todas las demás letras individuales.

El ejemplo de número cromático $n+1$ para $n\ge2$ tiene grafo bipartito de incidencias con grados $n$ y dos en los lados respectivos. Igualando tamaños, los dos déficits de la regularización tienen igual suma. Se pueden cubrir por aristas múltiples. En el multigrafo regular, contar las aristas desde cualquier conjunto de un lado da la desigualdad de Hall. Al quitar cada emparejamiento perfecto se mantiene la regularidad hasta obtener los $n$ colores de aristas. La restricción a las aristas originales impide toda repetición de un par centro-marca. Cada par de centros iniciales se ve completo en una fila posterior, y las ternas así obtenidas completadas con rectas ordinarias dan el rango exigido.

## Ronda 2. Revisión de todas las zonas

Con $A=S+1+R$ y $A'=S+e+1+R'$ el corte $t$ se representa por $u=A-t$, incluso cuando es negativo. Un bloque final de masa $H$ en el destino prohíbe exactamente
$$
 W+R-R'-e<u<H+R-R'-e.
$$
La longitud es a lo sumo uno. Las parejas al comienzo son seguras porque antes del primer corte positivo de la palabra vieja hay al menos una unidad. Las letras individuales no tienen zona.

Para una mixta final $H=b+1$ y $e=W$ los tres desplazamientos $R-R'=-1,0,1$ dan zonas dentro de $(-1,0),(0,1),(1,2)$. Las dos primeras son libres por separación. En la tercera el origen termina en la mixta distinguida o en la ordinaria preparada y en ambos casos el bloque mide al menos dos. Con $e=0$ el peso $b$ ya existía y no se aplicó la preparación excepcional. Cuando $R=R'$ la zona es $(W,b+1)$. Una distancia inicial de $b$ queda fuera y el siguiente bloque la lleva al menos a $b+1$. También sirve comenzar en $b+1$. Si $R=0,R'=1$ basta que el último bloque mida al menos $b$. Si $R=1,R'=0$ el intervalo es $(W+1,b+2)$. La distancia $b+1$ tras la mixta no lo alcanza y desde ahí se llega al menos a $b+2$. Para la antigua ordinaria las dos distancias son $b,b+2$.

Para una ordinaria final se usa $H=2,R'=1$. Con $e=W$ sirven las dos zonas adyacentes a cero. Con $e=0$ se obtiene $(W-1,1)$ o $(W,2)$. La primera está vacía de cortes por separación y en la segunda una sola letra individual no llega a superar el extremo inferior. Una pareja o al menos dos bloques ya llegan a dos.

La ordinaria antes de la distinguida empieza en $s=S+e-b$. Con $e=0$ en el origen siempre hay un corte en $s$ o $s+1$, verificando separadamente $R=0$ con bloque final de masa $b$ o $b+1$, $R=1$ con mixta final de masa $b+1$ y $R=1$ con terminación de masas $2,b$. El destino ordinario excluye la excepción preparatoria anterior. Con $e=W$ el intervalo es $(b-1+R,b+1+R-W)$. Para $R=0$ lo controla la separación mínima. Para $R=1$ la zona cae estrictamente entre $b$ y $b+1$, que las distancias ya descritas evitan. Si aparece por primera vez la distinguida se tiene $b=W$ y basta el argumento para $(W,2)$.

Esto cubre empates, $W=1$, $1<W<2$ y la transición en que llega el primer miembro efectivo de $D$. La prueba usa cortes de toda la palabra, por lo que también incluye los cortes exteriores a la derecha. La entrada inferior y el pegado conservan las hipótesis verificadas en [la revisión de Sitios unitarios](REVISION_SITIOS_UNITARIOS.md). No encontré objeciones.

## Ronda 3. Variante suficiente de los pesos

Comuniqué al autor la siguiente relajación. Se puede admitir que los pesos en $D$ sean distintos si, dentro de cada tramo desde que entra en las palabras un nuevo miembro de $D$ hasta justo antes de la entrada del siguiente, los pesos de las adherencias exigidas a miembros de $D$ son no crecientes, omitiendo las filas que no exigen ninguna.

En cada fila con exigencia se elige al miembro exigido. Cuando empieza un tramo sin exigencia en la primera fila se elige al recién llegado, de peso $W$. En cualquier otro paso sin exigencia se conserva la última elección. Así en una mixta final con $e=0$ se tiene peso anterior $b_0\ge b$ nuevo y $b_0\le W$. Se conservan las cuatro verificaciones anteriores sustituyendo las distancias antiguas por las de $b_0$. Con $e=W$ solo se necesitaba que la mixta vieja, si era final, midiera al menos dos. En una ordinaria inmediatamente antes de la distinguida la letra se conserva, salvo cuando se la cambia por la recién llegada. En ese último caso $e=W=b$, y con $R=1$ la zona es $(W,2)$ independientemente de las distancias de la distinguida anterior. No cambia ninguna otra verificación.
