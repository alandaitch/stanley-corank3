# Tres pesos dobles y segunda masa lineal seis

Este control independiente empieza con las macrotuplas de [rondas previas](../raiz/rondas_con_grados.log).
Se estudia la segunda masa seis, es decir $J=4$.
El informe principal cubre $K\le7$, $e\le1$ y las principales con cero o tres dobles.
Aquí se autorizan los demás casos de esa tabla.

Escribamos $N=k+K-6$ para el número de puntos unitarios.
La principal tiene $a=1,2$ dobles y $G=K-2a$ unidades.
Las puras son las $e$ rectas sin dobles.
Se enumeran sus cantidades de tamaños dos hasta $H$, con máximo exactamente $H\le6$.

Si los dobles son colineales, su recta única pesa seis y carece de unitarios.
En ese caso la principal sólo admite $a=1$.
Si no son colineales, existen tres rectas diferentes con dos dobles.
Apartamos la principal si contiene dos.
Cada una de las restantes puede llevar cero, una o dos unidades.
Finalmente hay secundarias con un doble y entre una y cuatro unidades.
Enumeramos conjuntamente sus cantidades $A_1,A_2,A_3,A_4$.
Sean $B_1,B_2$ las cantidades de secundarias con dos dobles y una o dos unidades, respectivamente.
La cuenta exacta de parejas mixtas exige
$$
 \sum_{j=1}^4 j A_j=3N-aG-2(B_1+2B_2).
$$
La cuenta exacta de parejas unitarias en rectas puras exige
$$
 \sum_{L\ {\rm pura}}\binom{|L|}2
 =\binom N2-\binom G2-B_2-A_2-3A_3-6A_4.
$$
Las parejas de dobles fueron asignadas al elegir la colinealidad y sus rectas.
Esto demuestra que la enumeración contiene toda geometría genuina.

## Cuatro filtros enteros

Sea $I=\sum_{L\ {\rm pura}}|L|$. Sea $A$ la principal.
Cada unitario fuera de $A$ se une con sus $G$ unitarios.
Hasta $3-a$ conexiones pueden pasar por un mismo número de dobles exteriores.
Para ver esto, un mismo doble exterior sirve para hasta una de esas conexiones.
En consecuencia $I-e\ge(N-G)(G-3+a)$.
En efecto, cada pura que toca $A$ aporta hasta $|L|-1$ conexiones.

Cada unitario de $A$ alcanza hasta tres unitarios exteriores por cada doble exterior.
Esto usa el máximo secundario seis en una recta ya conteniendo un doble.
Por tanto requiere al menos $\lceil(N-G-3(3-a))/(H-1)\rceil$ puras.
Sumando sobre $A$ no se supera $e$.

Fijemos una pura $F$ de tamaño $H$.
La cantidad $u$ de unitarios en $A\cap F$ vale cero o uno.
Entre lados exclusivos quedan $(G-u)(H-u)$ parejas.
Cada doble exterior puede invalidar hasta $\min(G-u,H-u)$ de esas puras.
Los dobles incidentes a $A$ no invalidan ninguna.
Cada pura sobreviviente es distinta de $F$.
Se obtiene
$$
 (G-u)(H-u)-(3-a)\min(G-u,H-u)+1\le e.
$$
También debe cumplirse $G+H-u\le N$.

Para cada unitario $x$ acotemos su grado puro $d_x$.
Si $x\in A$, apartamos sus $G-1$ conexiones interiores.
Sus restantes líneas con dobles cubren hasta $3(3-a)$ unitarios adicionales.
Si $x\notin A$, las tres líneas con dobles cubren hasta nueve.
Cuando $x\in F$, descontamos además sus $H-1$ conexiones interiores y contamos $F$.
Las conexiones restantes necesitan una pura por cada $H-1$ unidades, redondeando arriba.
Se exige también $d_x\ge G+a-3$ fuera de $A$ y $d_x\ge H-3$ fuera de $F$.
En efecto, un punto fuera de una recta se une separadamente con todos sus puntos.
Hasta tres de esas líneas contienen dobles.

Los grados reales suman $I$ y satisfacen $\sum_x\binom{d_x}2\le\binom e2$.
Cada par de puras se corta en hasta un punto.
Si las cotas inferiores ya superan $I$, descartamos el caso.
En otro caso distribuimos el saldo incrementando siempre un grado mínimo.
Este reparto minimiza la suma de binomios bajo las cotas inferiores.
Efectivamente, incrementar un grado $d$ cuesta exactamente $d$.
Así evaluamos la mejor posibilidad para ambas posiciones relativas de $A,F$.

## Resultado reproducible

El [programa entero](tres_dobles_peso_seis.cpp) recorrió primero 7.952.363 configuraciones por tipos.
Los cuatro filtros dejaron 780.246; sus histogramas distintos sumaron 11.740.
El algoritmo de cadenas cubrió 11.730. [Registro filtrado](tres_dobles_peso_seis_filtrado.log)
Cada uno de los [diez restantes](tres_dobles_peso_seis_filtrado.dat) también admite cadenas.
Los [testigos enteros](cadenas_tres_peso_seis.jsonl.gz) contienen todas sus frecuencias por piso.
El [segundo programa](cadenas_tres_peso_seis.py) resuelve sobre incrementos y verifica las desigualdades con enteros. [Registro](cadenas_tres_peso_seis.log)

Por tanto todos los histogramas geométricos del rango declarado tienen un certificado puro.
El control de las macrotuplas previas corresponde a la reducción global.
