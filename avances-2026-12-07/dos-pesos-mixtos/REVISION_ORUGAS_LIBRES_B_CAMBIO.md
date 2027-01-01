# Revisión de cambios de orientación con exceso de la clase pesada

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel sin consultar programas ni registros. No hay prueba general.

Dictamen favorable para [Cambios de orientación en orugas](ORUGAS_LIBRES_B_CAMBIO.md).

## Ronda 1. Hipótesis y palabras ordinarias

La condición sobre $u$ deja a lo sumo una pareja $L$ necesaria en la parte activa, y ninguna cuando $j=0$. Si la hoja cumple $j\ge c-2$ y $c\ge3$, la incidencia $B$ da $2u\le b-j-1\le b-c+1$. Por paridad equivale aquí a $2u\le b-c$ como cota suficiente. Para $c=1$ no hay hijo con dos incidencias de marca $C$. Se puede asignar a la cola cualquier número de parejas reales hasta agotar su capacidad, pues las sobrantes se abren.

Las dos primeras filas de §2 son las de Orugas impares para este exceso. La tercera conserva los signos de Marcas libres para $j<c$ tras añadir una $L$ en el final, con valores $1,2$ desde el anterior cero. Para $j=c$ la palabra $BX^j B$ tiene todos los cortes internos impares en uno y termina en dos. Las tres admiten los cierres de borde pedidos incluso al abrir puras. El adelanto de un hijo interior con solo salidas $B$ usa estas tres filas y no requiere la palabra especial.

## Ronda 2. Las cuatro palabras especiales

La masa local corresponde a cambios del exceso en $0,2$ a igual longitud y en $-1,1$ al avanzar una letra. El patrón de destino reflejado vale $2-f(4n+4-m)$, por lo que sus valores internos son $2,1,2,3$ en los residuos del enunciado. Las cuatro palabras contienen $j$ mixtas y dejan $h$ parejas $S$ posibles además de una $C$ individual si $j$ es par. En las dos casillas con una $L$ obligatoria ésta permanece cerrada. Para $j$ par en esa fila se usa $j\ge2$. Para $j$ impar la existencia de la pareja y la reserva requiere $j<c$, de donde $h\ge1$.

En el tramo inicial $BX^{2a}$ las impares de valor uno reciben a igual longitud desde $f$ y cubren las pares precedentes de valor cero. Al salir hacia el patrón reflejado sirven esas longitudes o la siguiente par de valor dos. En cada $BSB$ los valores $2,1,0,1$ permiten conservar la longitud desde $f$ o avanzar del residuo tres al cero si la $S$ está cerrada. Al salir, cada valor admite el correspondiente del patrón reflejado, y si falta, el siguiente. En particular el valor cero de residuo cero alcanza al uno siguiente. Se verifican igual el final $BCB$ y el final $XB$, donde la longitud de residuo dos omitida recibe servicio en la siguiente.

En la tercera palabra, con prefijo $XLC$, los cortes de longitudes dos, cuatro y cinco valen $0,2,1$. Las antiguas longitudes uno y tres pueden avanzar una. En la salida el corte de longitud dos debe encontrar esa longitud porque desde cero no alcanza el tres siguiente. Está disponible por la $L$ final de la primera fila antes de reflejarla. En la cuarta palabra el terminal $XSLB$ tiene, con $S$ abierta y $L$ cerrada, los valores $1,0,-1,1,2$ señalados. En la llegada, las longitudes ausentes por $X,S,L$ usan la siguiente en cada caso. La salida desde $-1$ a distancia tres del final exige el corte correspondiente. En el destino antes de invertir empieza $CL$, tanto con $j$ par hasta $2n-2$ como con $j$ impar hasta $2n-1$ inclusive. La doble incidencia de marca $C$ garantiza este rango. El corte de longitud tres no se pierde al abrir la pareja.

## Ronda 3. Cambios físicos

El paso a la hoja especial conserva la reserva $B$ derecha. La llegada al interior desde esa hoja es el cambio $B$ a $C$ a derecha, servido por el signo positivo. Se abre ese último pago antes de emitir desde el interior en la lectura inversa, de modo que no se cambia de posición a un progenitor que siga pagando. La reflexión complementa ambas longitudes de masa en una misma comparación. Los centros exteriores conservan su colocación y la cola física permanece fija, con avance completo o menos $\beta$ para la desaparición de cortes internos. Tras cada cambio se dispone otra vez del patrón $f$, incluso para repetir la operación en la misma componente. Las entradas inferiores e iniciales de aislados no intervienen en las inversiones. No quedan objeciones.
