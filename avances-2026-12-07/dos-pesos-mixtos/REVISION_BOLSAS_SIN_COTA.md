# Revisión de Dos caras en bolsas de tamaño arbitrario

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

Revisión independiente a mano para [Bolsas sin cota](BOLSAS_SIN_COTA.md), sin consultar código de autor. Dictamen favorable.

## Primera ronda. Las dos orientaciones

La regla de una cara requiere que para cada punto haya un corte entre $x+1$ y $D-y-1$. En una losa de espesor en $y$, el extremo derecho del intervalo disponible toma como mínimo $P_j$. En la escalera el valor de $x+1$ alcanza a lo sumo el último prefijo propio. El de $z+1$ alcanza a lo sumo el mayor sufijo propio. De ahí que baste buscar un corte de cada complemento en el intervalo (1) o en el intervalo ampliado con su bloque de extremo. En el tramo dilatado, $0\le u\le c-3$ da $3\le u+3\le c$. El maximal con abscisa $(u+1)\gamma-1$ y altura trasladada $D-c\gamma+(v+1)\gamma-1$ dispone de todos los valores indicados porque $c-v-1=u+s+2$. Se cubren así los divisores incluso si la primera parte no se dio en forma de pila.

Con los espesores en $x$, hasta la base se usan los cortes de la lista inversa de espesores. Dentro de la base los maximales dilatados tienen $z\ge\gamma-1$. Por su grado, $D-y-1\ge x+1$ y el corte $x+1$ sigue en la lista que omite las dos primeras letras, pues $x+1\le D-2\gamma$. Para la otra cara basta la última proyección, que es una escalera en las aplicaciones con más de un peso. Un intervalo de longitud $f$ que empieza antes del corte final o en él contiene un corte si todos los saltos pesan a lo sumo $f$. Esto explica el requisito sobre el bloque extremo.

## Segunda ronda. Retención y tres pesos

Si el centro final forma parte del par, el otro pesa el mínimo y puede retenerse al llegar, incluso con empates. Si no, ambas letras del par pesan a lo sumo $f$. Mientras se espera la segunda letra de peso a lo sumo $f$, la primera de esas letras no puede haberse emitido. Al emitir el centro final se pasa a dos retenidas. En la actualización se conserva cada letra del par que ya llegó. Mientras no estén ambas, o bien queda una mínima entre las retenidas o bien se emitió una mínima empatada con otra que sí quedó. La diferencia de masas entre el prefijo leído y el emitido es no negativa aun cuando las dos retenidas sean las dos menores de toda la lista anterior. Por arriba, o se dispone de una mínima del prefijo y otra letra de peso a lo sumo $f$, o se aplica directamente la hipótesis sobre la suma del par. El último prefijo deja el complemento exacto. El proceso se hace por separado en ambas proyecciones.

Comprobé la disposición por pesos de [Tres pesos](TRES_PESOS_TODAS_LAS_TERNAS.md). La base de peso mínimo y las filas de las dos clases siguientes están en el orden necesario. Los pares posibles bajo la cota son $CC,BC,AC,BB$. Con $CC$ sirven los espesores y la última escalera. Con $AC$ se quitan las letras extremas. En los otros dos casos se necesita $0\le\gamma+\beta-\alpha\le\gamma$ tras la primera sustitución. Para $BB$ también se necesita $0\le2\beta-\alpha\le\gamma$. Lo primero sigue de $\beta\le\alpha\le\beta+\gamma$ y lo segundo de $\alpha\le2\beta$ y de la cota del par. Los reemplazos ocurren en cada palabra de cara, sin alterar el certificado de la bolsa. El ejemplo con muchos pesos se realiza eligiendo $\alpha=2\gamma$ y aumentando $\gamma$ con el número de bolsas.

## Tercera ronda. Dos pesos y unión

Contrasté el uso de la última palabra con [Exteriores, §5](EXTERIORES_PESOS.md). En las opciones de §5 de la nota nueva, quitar las $k$ mixtas deja a las $C$ consecutivas. Cuando forman una cantidad impar y hay mixtas, se puede ubicar la suelta junto a una de ellas. Solo se separan las $B$ restantes en dos grupos cuando $k=0$ y se piden ambos extremos. La primera potencia de dos conserva entonces la suma de las capacidades máximas. Al abrir una pura $BB$ se sigue teniendo una $B$ en el extremo reservado y las mixtas $X$ de esa fila permanecen cerradas. El caso $b=1$ no pide ningún extremo $BB$.

Sin par $CC$, para $BC$ se usa el corte $P_j-\gamma$. Para $BB$ la palabra del complemento alcanza exactamente $P_{n-1}=P_n-\beta$, por lo que en todas las filas anteriores a la última puede utilizarse el corte $P_j$. En la última la pérdida de $\beta$ está permitida por el extremo que contiene una $B$. Si se precisan dos de esos extremos, los pares son disjuntos y $b\ge4$ como pide la construcción. Con un par $CC$ se usa la otra orientación y se elige el extremo adecuado mediante inversión. En rango menor que tres no se requiere una cara no vacía.

En la cadena, cada corte entre bolsas consecutivas deja un par de rango dos común y ningún bloque de tres o más puntos que toque las dos partes exclusivas. Los certificados finales del par son ambos vacíos, de modo que el pegado de [Dos caras](DOS_CARAS_ARBOL.md) se aplica con palabras de individuales. No hay comparación numérica entre masas ajenas a la bolsa en la que se construyó cada cara.
