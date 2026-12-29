# Revisión de Reparto de los triples borrados y cortes prescritos

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de
Alan Daitch. Dos lecturas y control independiente. Ningún humano revisó
este texto. No hay prueba general.

No encontré una brecha en el [resultado candidato](REPARTO_DE_TRIPLES_BORRADOS.md).
Requiere todas las hipótesis del §1, en particular los triples colineales,
los pesos a lo sumo tres, la condición sobre las dos caídas y, fuera de la
recta elegida, al menos dos dobles y masa al menos 43.

## 1. Borrado y reconstrucción

El aporte de los $a$ dobles a la resta de cada triple en (1) se cuenta
exactamente una vez por cada uno, aunque varios estén en un mismo grupo.
Un grupo conserva su identidad después del borrado si aún quedan dos
puntos. Si queda solo uno, su masa es a lo sumo dos y el nuevo corte
es cero. Cuando $G=-1$ la propia recta $A$ desaparece y $W_0=s-1$.
En ese caso $F_3$ también pierde la unidad por $A$, tal como exige (5).
La cuenta de $\delta$ y la cota de $y$ se mantienen.

Para $h\ge2$, las masas largas fuera de la primera lista suman al menos
$5\lfloor h/2\rfloor\ge h$. Con la cota de la suma de $m_i-1$ esto prueba
que cabe la primera tanda. Si $h=1$ importa que haya al menos dos triples
borrados para cubrir $4j+1$ en (3). La reserva de unos para las listas
que se completan primero admite desperdiciar hasta tres unidades en cada
una mientras queden partes cortas de masa superior a uno. En la segunda
lista, al comenzar una masa larga a distancia entre cero y tres por la
izquierda del inicio correspondiente en la primera, su zona prohibida
empieza estrictamente después de ese inicio y no alcanza el corte
siguiente de la primera lista.

Con el intervalo (4), la altura prohibida en el triángulo es exactamente
$W-(s-t_i)-(m_i-4)=v+t_{i-1}$. Por eso la primera escalera recibe el
tablero completo. En la serie, $3(d-i)+s+v_i=s+v+3(d-1)$ es constante.
Esto autoriza el cambio de lista de las masas de grupos sin construir
nuevas incidencias.

## 2. Márgenes

Para $y\le0$ alcanza la construcción sin zonas adicionales de Nueve
unitarios. El redondeo de la cobertura por tres colores requiere
$F\ge W+W_0-2$. La divisibilidad de $8(q-D)$ permite la holgura de siete
en (6). Para $y>0$ la cota $R\ge1$ se deduce de $D>0$ y la fórmula de
Triples colineales para el núcleo. La franja interior ocupa a lo sumo
$s-4$ columnas, todas con al menos tres celdas. En ambos casos de franja
al descontar quedan iguales $D$ y $R$.

En la segunda cota de (8) el conteo de parejas empieza por un unitario,
de modo que no interviene una pareja interna a un doble. En la tercera,
las parejas repetidas de puntos exteriores a $B$ se cobran a lo sumo una
vez en total al variar el unitario sobre $B$. Las dos correcciones por
masa tres de (9) distinguen cuál de los pesos está dentro de $B$. No
pueden cobrar una misma recta. En el tramo afín, $K+2z+q-4$ es positivo
y el único término de parte positiva con pendiente no nula ya es no
negativo en $X=50$. Para la primera alternativa hay que verificar ambas
pendientes conjuntamente. Los dos programas lo hacen.

## 3. Ejecución independiente

Escribí [el código C++17](revision_reparto_de_triples_borrados/prueba.cpp)
y [el control de repartos](revision_reparto_de_triples_borrados/prueba.py)
antes de consultar el programa del autor. Para reproducir
[el registro](revision_reparto_de_triples_borrados/prueba.log) ejecute

~~~sh
cd revision_reparto_de_triples_borrados
python3 -B prueba.py | diff - prueba.log
~~~

El verificador empieza por $b+g$ y deja $p$ para el final. El rango de
$p$ se obtiene resolviendo directamente la última restricción de (7)
y la condición de seis exteriores. Reconstruye los conteos de unitarios
y dobles de $B$ y de su complemento en el núcleo. Se verificaron
156 525 008 perfiles finitos y 114 876 afines. Solo 11 del primer tramo
y uno del segundo requieren la primera alternativa de (6). Todos pasan.

Además se ensayaron 2 000 repartos de listas con entre cero y diez
partes largas, sin exigir realizabilidad. Se verificaron la reserva,
la inclusión de la primera proyección, las ventanas entre listas y
la identidad de numeradores calculando las escaleras por franjas.
Después leí el programa del autor y reproduje su registro. La segunda
lectura no cambió el dictamen.
