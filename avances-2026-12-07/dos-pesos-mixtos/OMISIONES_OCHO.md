# Omisiones en tres caras con ocho exteriores

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.

Sea $Q$ la restricción a ocho puntos de peso común $w$.
Suponemos que la recta $T$ consta de exactamente tres centros y es exterior a $Q$.
El primero tiene una terna y dos pares.
El segundo tiene dos ternas y ningún par.
El tercero tiene cuatro pares.
Es la anticadena de [RECTA_PERFILES, §5](RECTA_PERFILES.md).
Para el pegado que sigue los dos últimos centros tienen pesos individuales $0<B,C\le w$, respectivamente.
El peso del primero puede ser cualquier entero positivo.

## Omisiones suficientes

Borramos primero el centro de una terna y dos pares en el eje $x$.
En su contracción usamos la composición $(3w,2w,B+C,w,2w)$.
El resto tiene los dos brazos de RECTA_PERFILES con $B$ en $y$ y $C$ en $z$.
El centro de peso $B$ usa $(3,3,1,1)$ y el de peso $C$ usa $(2,2,2,2)$ sobre $Q$.
Estos brazos piden omitir $(0,0,5)$ y $(3,0,2)$ en el ideal unitario de $Q$.

El pegado en $x$ exige que la proyección del resto en $y,z$ quepa en la escalera de la contracción.
Con el corte medido en $y$, un rectángulo de anchos $Y,Z$ cabe si hay un corte en $[Y,8w+B+C-Z]$.
El brazo de $B$ queda en $[0,B)\times[0,C+5w)$.
Lo recibe el corte $3w$.
El de $C$ queda en $[0,B+6w)\times[0,C)$.
Lo recibe $6w+B+C$.
Estos rectángulos también cubren la caja central.

Para un punto unitario $(0,i,j)$ de $Q$, el corte menos $B$, en unidades de $w$, debe pertenecer a $[i+1,7-j]$.
Los disponibles son
$$
 3-B/w,\quad 5-B/w,\quad 5+C/w,\quad 6+C/w.
$$
Para $i+j=5$ cubren $i=1,3,4,5$. Si $B=w$, también cubren $i=0,2$.
Para $i+j=4$ los intervalos con $i=0,1$ contienen el primero.
Los de $i=2,3$ contienen el segundo y el de $i=4$ contiene el tercero.
Los grados menores quedan cubiertos por inclusión de intervalos.
Por tanto bastan las tres omisiones
$$
 (0,0,5),\quad (0,2,3),\quad (3,0,2).
$$
La primera sirve en dos caras.
La serie y la pureza del pegado exterior son las de [D′, §6.2](../../continuacion-2026-11-27/informe.md).

## Construcción del ideal unitario de $Q$

Sea $L_s$ la cantidad de rectas de $Q$ de tamaño $s$.
Las cuatro parejas del tercer centro impiden una recta de más de cuatro puntos.
En efecto, una recta distinta de esas parejas toma a lo sumo un punto de cada pareja.
Una recta de cuatro tendría que contener ambos puntos sueltos del segundo centro, porque toma a lo sumo uno de cada terna.
Así $L_4\le1$.
Hay tres ternas distintas y seis pares distintos de los rayos de los tres centros.
Por tanto $3\le L_3\le7-2L_4$ por conteo de pares.

Tomamos el símplice de grado a lo sumo cinco.
Si $L_4=1$ borramos $(0,0,4)$ y sus tres sucesores.
Después borramos $(3,0,2)$ y $L_3-1$ puntos de grado cinco con $x=0$ que sigan presentes.
Damos prioridad a $(0,0,5)$ y $(0,2,3)$ si siguen presentes.
Quedan disponibles $6-2L_4$ candidatos y $L_3-1\le6-2L_4$.
Si hace falta omitir también $(0,5,0)$, damos prioridad a ese punto adicional.
Para estas cuatro omisiones basta $L_4=1$ o $L_3\ge4$.
Con $L_4=0$ y $L_3=3$ es imposible omitir cuatro, por la serie en grado cinco.

La única baja de grado cuatro va con todos sus sucesores.
Esto conserva el cierre por divisores.
Un punto restante de grado cuatro con $x=0$ conserva su sucesor en $x$.
El único riesgo sería el punto $(0,0,4)$ cuando ya fue quitado.
Un punto de grado cuatro con $x>0$ conserva su sucesor en $y$, pues todas las bajas con $x>0$ tienen $y=0$.
En grado tres queda el sucesor en $x$.
Resulta un ideal puro.
Respecto del símplice, en grado cuatro se pierden $L_4$ puntos y en grado cinco se pierden $3L_4+L_3$.
Es la serie exacta por [BANDAS, §1](BANDAS.md).

## Límite

La cuenta de los cortes requiere $B,C\le w$.
Si ambos se reemplazan por masas agregadas iguales a $3w/2$, los cortes normalizados son $1{,}5$, $3{,}5$, $6{,}5$ y $7{,}5$.
El punto de grado cuatro $(0,3,1)$ pide un corte en $[4,6]$.
No hay ninguno. La cuenta para pesos individuales no se extiende de forma automática.
