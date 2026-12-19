# Revisión de dos cambios consecutivos en orugas con exceso de clase pesada

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel sin consultar programas ni registros. No hay prueba general.

Dictamen favorable para [Dos cambios consecutivos](ORUGAS_LIBRES_B_DOS.md) bajo la condición (1) de esa nota. La comprobación no depende del control numérico mencionado al final.

## Ronda 1. Última hoja

La capacidad tras la reserva $B$ es $n+1-\lceil j/2\rceil$. Restando las parejas obligatorias en la parte activa se obtiene $d\ge0$. El parámetro $a$ no es menor que $\lfloor j/2\rfloor$. Con $t\le1$ vale $a\ge n-1$ tanto en paridad impar como en la par con $d>0$. En la par con $d=0$ y $t\le1$ se tiene $j=2n$. Como $k\le2n-1$ por las dos incidencias de marca $C$, la nueva hipótesis incluye la anterior.

En la primera palabra $D$ se necesita $t\ge1$, que se sigue de $j\le2n$ y $d=0$. El prefijo $CL$ deja exceso uno en longitud tres. Las mixtas pares lo conservan en los impares, hasta residuo tres. Las parejas $SL$ recorren $0,-1,0,1$ con el valor cero de residuo dos ausente por la $L$ cerrada. En las demás palabras $BX^{2e}$ deja uno en residuo uno y cada $BSB$ recorre $2,1,0,1$. El tramo $BSCL$ deja $2,1,0,-1,0,1$, con la longitud de residuo dos de valor cero omitida. En la impar se llega por $X$ a uno en residuo tres. En todas se mantienen $j$ mixtas, $t$ parejas $L$ y la reserva final, con una $C$ suelta para índice par y ninguna para impar.

La llegada positiva desde $f$ conserva las longitudes o permite avanzar una desde los cortes ausentes. En particular $CL$ recibe del cero en longitud dos al uno de longitud tres. Desde el residuo tres cuando se cierra la $S$ de $BSB$ o de $BSCL$ se pasa de uno a cero en residuo cero. Aun abriendo todas las $S$, en residuo dos los cortes de $D$ presentes son de valor dos. Los cortes en $4i+1$ para $1\le i\le a$ son de valor uno por las mixtas iniciales y por el número de tramos $BSB$ previo al cambio de patrón. El corte inicial de valor negativo de $CL$ queda fuera de ese rango.

## Ronda 2. Dos especiales

Si $y$ es especial, tiene además una incidencia $B$. Para $k$ impar exige dos letras libres de ese color por paridad. Para $k$ par la doble incidencia $C$ exige tres libres y $h\ge1$. La primera palabra $Y$ deja una $B$ y tres $C$ individuales, la segunda dos de cada color. En ambas el final de $BLC X^k$ o de $BB X^k$ tiene exceso dos en una longitud divisible por cuatro. Desde la siguiente $C$ se sigue el patrón reflejado $r$ hasta el final. Las únicas longitudes de residuo uno omitidas son $4i+1$ con $1\le i\le\lfloor k/2\rfloor$.

En la llegada desde $D$, los residuos dos, tres y cero admiten la misma longitud o la siguiente por los valores indicados. Un residuo uno con exceso $-1$ debe conservar la longitud. La condición (1) impide que coincida con las omisiones del destino. Con exceso uno se admite llegar al dos siguiente. Al invertir la lectura tras abrir el pago de entrada queda el patrón $f$ para emitir de nuevo. La misma regla está disponible en una sucesión de más de dos especiales.

## Ronda 3. Hijo no especial

En la palabra par de §4 se dispone de una $B$ individual y se necesita abrir una de las $h\ge1$ parejas $S$. La doble incidencia de marca $C$ da esa disponibilidad. En las dos impares, después de las mixtas se reservan dos $C$ individuales y se pueden usar todas las parejas $L$. Las tres siguen $r$ con las modificaciones de los residuos tres y, para $XLC$, de la longitud dos. En $XLC$ el destino puede carecer del primer corte y tiene cero en el segundo. El origen es entonces $CL$, carece del segundo corte y su primer valor $-1$ llega a cero. Para $LC$ inicial, el origen comienza por $B$ y su uno llega al dos de longitud dos si el primero no está. En la fórmula par las longitudes de residuo uno están todas presentes. Las sustituciones del tres por uno en residuo tres reciben desde uno en la misma longitud y desde dos en la precedente.

El centro $y$ emite alguna arista $C$. Si tiene una hoja $C$ se empieza por ella. Si no la tiene, el hijo interior recibe $C$ y puede ser el único hijo. Si además hay hojas $B$, el hecho de no ser especial obliga a que el interior no emita $C$, de modo que se lo adelanta por Marcas libres, §5. Así la primera salida efectivamente es a un hijo $C$. La palabra de llegada reflejada comienza con $L$ y tiene el corte de longitud dos que necesita la excepción de $XLC$. El valor uno en residuo tres puede pasar al tres de su longitud o al dos siguiente. La última $C$ de $Y$ garantiza el cierre y las inversiones mantienen los centros exteriores en su sitio físico. No quedan objeciones.
