# Dos caídas con cinco unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos, con cinco clases unitarias y $d\ge32$ clases dobles, sin otros pesos. Supongamos que los unitarios no son todos colineales y que cada recta deja al menos seis puntos de la simplificación fuera. Sean $r=2d+2$ y $h$ el vector del complejo de independencia de $N^*$. Si $h_{r-3}\le h_{r-2}\ge h_{r-1}$, entonces $h$ es una O-sucesión pura.

Usamos las definiciones y construcciones de [Ajustes de las dos sombras](AJUSTES_DE_SOMBRAS.md), en adelante AS. La pieza triangular del §4 fue encontrada por búsqueda en la instancia coordinadora. Su verificación es directa.

## 2. Alcance de los criterios

Tenemos $W=2d+1\ge65$. Las fórmulas de AS, §§1–3, no dependen de la cantidad de unitarios. La desigualdad (10) de AS da
$$
 F-g\ge t-l+3.                                                     \tag{1}
$$
En efecto, da primero $t-l+2$, pero la diferencia con $t-l$ es una suma de pares menos cinco.

Afirmamos que, para los cinco unitarios, el método del §5 de AS sigue dando la conclusión si
$$
                     F\ge l+8,\qquad F\ge F_0+4.                    \tag{2}
$$
Para $W\ge66$ no hay cambio. El caso $T\le7$ usa solamente el mínimo de exteriores y $d\ge32$. Para el caso restante, la prueba emplea las estimaciones de incidencias solo a través de (1) y (2).

Detallamos los ajustes para $W=65$.

- Si $D>q$ se requieren a lo sumo cinco zonas de $6\times6$. Para $T\le32$, la primera columna da al menos cinco lugares. Para $T\ge33$ las dos primeras dan al menos seis. Con $T\ge14$ basta $q\ge65(T-3)/8$ y para $8\le T\le13$ basta $q\ge2(65-14)$.
- Si $D\le q$ y se usan zonas de $6\times12$, la cota $p\le\lceil(T-1)/4\rceil$ se mantiene por (1). En la rama que requiere estas zonas sabemos $F\le W+T-3$, luego $g\le W+2T-6$. Por AS, (1),
$$
                  D\ge |E|/4-W/2-(7T-21)/8.
$$
Se tiene $D\ge6T+12$ para $T\ge34$ usando $|E|\ge WT/2$. Para $T=33$ la misma cota da $D\ge192\ge24p$. Para $8\le T\le32$ usamos $|E|\ge T(W-T)$, con $D\ge6T+12$ por concavidad y sustitución de ambos extremos. Queda así espacio para los $24p$ exigidos después del ajuste.
- En la verificación de lugares geométricos se añade el caso $T=40$ con $W-T=25$. El triángulo de lado 40 tiene seis lugares según AS, (12), contando solo el triángulo. Los dos pares de lugares adyacentes del rectángulo de $12\times24$ caben con sus protecciones, igual que para $T=41$. Los demás rangos no cambian.

Para $D>q$, aun sin la segunda desigualdad de (2), basta verificar
$$
                    F-F_0\ge 2b,\qquad b=q+3\lceil(D-q)/3\rceil-D     \tag{3}
$$
si $F\ge F_0$. En efecto, en AS, §5, la cantidad de zonas se acota entonces usando $2L-F_0$ en lugar de $2L-F_0-4$, todavía a lo sumo $3W/2$.

## 3. Reducción a una forma específica

Sea $a$ el máximo de unitarios en una recta. Si $a\le3$, para toda recta $R$ con $i$ unitarios y $j$ dobles se tiene
$$
              i(j-1)\le 3c_R/2-\frac12\mathbf1_{c_R\ {\rm impar}} .
$$
Para $i=1$ y $j\ge2$ basta $j-1\le 3(2j-3)/2-1/2$. Para $i=3$ y $j\ge1$ usamos $c_R=2j-1$. Los demás casos son inmediatos. La cuenta de parejas mixtas da
$$
               F\ge5d-5-3(W-l)/2+t/2
                    =2d-13/2+3l/2+t/2 .
$$
Se obtiene $F\ge l+8$. Escribamos $e=(t+l-1)/2$. Si $l\ge e$, el §2 de AS da $F_0\le W/2+l+1$ y se cumple (2). Si $l<e$, la fórmula exacta y $U+2V\le W-1$ dan
$$
                  F_0=U/2+V+2e-3l\le d+t-2l-1 .
$$
En particular, con $f=F-F_0$,
$$
                  f\ge -6+4l+(W-l-t)/2 .                            \tag{4}
$$
El caso $f\ge4$ queda resuelto por (2). También $D\le q$ queda resuelto por (1), ya que $\sigma=t-l-1$. Trataremos en el §5 los casos restantes de $a\le3$. La primera revisión independiente detectó la necesidad de corregir el coeficiente de $t$ y de tratar estos casos.

Supongamos $a=4$. Denotemos por $A$ la recta de esos cuatro unitarios y por $z$ el número de dobles exteriores a $A$. Así $z\ge5$, y $A$ tiene $d-z$ dobles. El unitario restante se llama $v$. Por (9) de AS,
$$
           F\ge d+2z-2+l,\qquad c_A=2(d-z),\qquad t\le2z+1-l.          \tag{4a}
$$
Esto da la primera condición de (2). Sea $e=(t+l-1)/2$. Si $l\ge e$, el §2 de AS da $F_0\le W/2+l+1$ y se cumple (2). Si $l<e$, la fórmula exacta y $U+2V\le W-1$ dan
$$
                  F_0=U/2+V+2e-3l\le d+t-2l-1 .
$$
En particular
$$
                  F-F_0\ge 2z-1+3l-t\ge4l-2 .                      \tag{5}
$$
Además $D\le q$ queda resuelto por (1), ya que $\sigma=t-l-1$.

Para las diferencias pequeñas necesitamos la paridad. Denotemos por $\eta$ la suma de $j-2$ en las rectas con un solo unitario y $j\ge2$ dobles. Son precisamente las de cortes impares. En la cuenta de parejas que lleva a (4a), escribamos
$$
            F=d+2z-2+l+\epsilon.
$$
La holgura $\epsilon$ es la suma, fuera de $A$, de $c_R-i(j-1)$. Para $i=0$ o $i=2$ el sumando es par, para $i=1$ la suma es $\eta$. Por tanto $\epsilon\equiv\eta\pmod2$. Por otra parte
$$
            U=W-l-t-2\eta,\qquad V\equiv e\pmod2.
$$
Sustituyendo en $F_0=U/2+V+2e-3l$ y usando $2e=t+l-1$ se obtiene $F-F_0$ par.

Si $D>q$ y $F-F_0$ es cero o dos, entonces vale (3). En efecto de (5) de AS y la definición de $F_0$ se obtiene
$$
                4(F-F_0)=3(F-g-\sigma)+8(q-D),                      \tag{6}
$$
luego $F-F_0\equiv 2b\pmod3$. Como $b\in\{0,1,2\}$, la diferencia cero exige $b=0$ y la diferencia dos exige $b=1$.

Por (5) solo resta $F-F_0=-2$. Esto fuerza igualdad en (4a) para $F$ y $t$, con
$$
                   l=0,\qquad t=2z+1,\qquad \epsilon=0.             \tag{7}
$$
Así, fuera de $A$ los cortes positivos miden todos uno. Cada recta de $v$ con uno de los cuatro unitarios de $A$ contiene un doble. En efecto, $i=2,j=0$ daría holgura dos, y con $j\ge2$ habría un corte par positivo. Esos cuatro dobles son distintos y exteriores a $A$. Los cuatro unitarios de $A$ pueden participar cada uno en a lo sumo $\lfloor(z-1)/2\rfloor$ cortes de uno, pues ya usaron un doble exterior en su recta con $v$. Desde $v$ cada corte de uno usa al menos un doble exterior distinto de esos cuatro, pues su recta no puede tener dos puntos en $A$. Se sigue
$$
                2z+1\le4\lfloor(z-1)/2\rfloor+z-4,
$$
que descarta $z=5,6$. En particular $t\ge15$.

El término de incidencias de AS, (10), vale $4+4\cdot2-5=7$, contando $A$ y las otras cuatro rectas por dos unitarios. Así $F-g-\sigma=8$. Por (6),
$$
                                 D=q+4.                              \tag{8}
$$

## 4. Una pieza triangular

Coloquemos el corte par de $A$ primero si es positivo. Los $t$ cortes de uno van seguidos. El conjunto en coordenadas locales
$$
                        x,y\ge0,\qquad x+y<12
$$
trasladado por $(2(d-z),t-13)$ es un triángulo de 78 celdas del tablero. En efecto corresponde a los primeros trece cortes de uno. Las dos coordenadas del traslado son pares. El triángulo es la unión de quince cuadrados completos y seis parciales de tres celdas de la retícula, sin partir ningún cuadrado ocupado. Las otras celdas de esos parciales estarían en la diagonal eliminada. Ninguna celda exterior al triángulo puede cubrir una interior desde arriba o la derecha, pues ya no hay celdas del tablero en grado $W-1$.

En el triángulo local tomemos las siguientes 24 marcas, listando las ordenadas para cada abscisa de cero a once.

| $x$ | $y$ |
|---|---|
| 0 | 11 |
| 1 | 1, 3, 6, 8, 10 |
| 2 | 4, 9 |
| 3 | 1, 6, 8 |
| 4 | 2, 4, 7 |
| 5 | 6 |
| 6 | 1, 3, 5 |
| 7 | 4 |
| 8 | 1, 3 |
| 9 | 2 |
| 10 | 1 |
| 11 | 0 |

La primera sombra dentro del triángulo cubre, por columnas, las siguientes cantidades. La segunda lo cubre todo.

$$
                         6,11,6,8,6,4,6,3,4,2,2,1 .
$$
Estas cuentas se verifican tomando en cada columna las ordenadas marcadas, las mismas menos uno cuando son positivas, y las de la columna siguiente. Al repetir la operación quedan los intervalos completos de cero a $11-x$.

Quedan $78-59=19$ celdas de edad dos, cuatro más que las quince ordinarias. El coste de la pieza en $F$ es $3\cdot24-59=13$, cinco menos que el de los seis parciales de tres celdas de AS, §3. Fuera del triángulo marcamos normalmente los cuadrados completos e incompletos de ese apartado. Un traslado de una marca del triángulo hacia afuera cae en una celda ya cubierta en la primera sombra, porque no puede alcanzar la esquina inferior izquierda de otro cuadrado completo.

Hay $z$ parciales de tamaño tres en todo el tablero, por los $2z+1$ cortes de uno. Como $z\ge7$, queda al menos uno fuera del triángulo. Le agregamos la marca en su celda inferior izquierda. No cambia la primera sombra, pues su celda ya estaba cubierta y las celdas exteriores que puede alcanzar en un paso tampoco son de edad dos. El coste total pasa a $F_0-5+3=F_0-2=F$. La cantidad de celdas de edad dos es la exigida por (8). Esto da (2) de AS para $a=4$.

## 5. Cuando ninguna recta tiene cuatro unitarios

Volvamos a $a\le3$, $l<e$, $f<4$ y $D>q$. Sea $m$ la cantidad de rectas con tres unitarios. Se tiene $0\le m\le2$. En efecto, las ternas de cinco puntos que representan rectas distintas se intersecan en exactamente un punto y por tanto sus complementos de dos puntos son disjuntos. Las diez parejas de unitarios dan $10-3m$ rectas con dos unitarios. La identidad (10) de AS y $\sigma=t-l-1$ dan
$$
            h_*=(F-g-\sigma)/4=4-m,\qquad 2\le h_*\le4 .
$$
Por (6) y (4),
$$
                s_*=D-q=(3h_*-f)/2\le(3h_*+6)/2\le9 .
$$
Tomemos $j=\lceil s_*/4\rceil$ triángulos del §4. Tenemos $1\le j\le3$ y $j\le h_*$, ya que $s_*\le4h_*$. Desarmaremos $4j-s_*$ cuadrados completos y añadiremos $h_*-j$ marcas en parciales de tres celdas.

**Lugar para las piezas.** Por (4), $l\le2$ y $W-l-t\le18-8l$, pues $W-l-t$ es par. El número $m'$ de cortes impares mayores que uno es a lo sumo $(W-l-t)/2$. Podemos poner al comienzo de la lista de longitudes impares una corrida de por lo menos
$$
                  t-l-2m'\ge W-36+14l\ge29
$$
cortes de uno. Para ello reservamos al final de la lista impar $l$ parejas en el orden libre, corte de uno, seguidas de $m'$ parejas en el orden corte de uno, corte impar mayor. La corrida inicial tiene longitud impar. Así las posiciones pares de la lista reciben exactamente las libres y los unos de menor tamaño exigidos en AS, §2. Si el máximo es impar, se puede dejar al final. Si es par, va después de todas las longitudes impares según AS.

Para $j\le2$ alcanza la corrida porque se necesitan $12j+1$ cortes de uno. Si $j=3$, se tiene $s_*=9$, $h_*=4$, $f=-6$. La cota (4) obliga entonces a $l=0,t=W$ y todos los cortes miden uno. Alcanza para 37 posiciones.

Si la corrida se inicia en la posición $x_0$ desde cero, sus coordenadas iniciales tienen abscisa par. Trasladamos el triángulo local por
$$
          (x_0+12i,\ W-x_0-12i-13),\qquad 0\le i<j.
$$
Los traslados son pares en ambas coordenadas. Cada triángulo usa doce columnas y su diagonal superior excluida se apoya en trece cortes consecutivos de uno. Las zonas no comparten celdas. No hay sucesoras externas en el tablero de las celdas de cada triángulo, pues cualquier sucesora que sale está en esa diagonal excluida. La presencia de libres fuera de las corridas no cambia esta propiedad.

Cada tramo de doce columnas usa quince cuadrados completos y seis parciales de tres celdas. Como $W-l-t\le18$, el corte máximo es a lo sumo 19. Entonces $T\ge W-19$ y por (11) de AS,
$$
                q\ge W(T-3)/8\ge 15j+3.
$$
En cuanto a los parciales, hay $e-l=(t-l-1)/2\ge23$ de tres celdas por el §2 de AS y la cota para $W-l-t$. Quedan suficientes para las $h_*-j$ marcas adicionales.

**Recuento.** Fuera de los triángulos usamos la disposición ordinaria de AS, §3. Desarmamos los $4j-s_*$ cuadrados indicados y agregamos la marca inferior izquierda en $h_*-j$ de los parciales disponibles. Como en el §4, las sombras que salen de las piezas no afectan las edades dos externas. El total de celdas de edad dos pasa a $q+4j-(4j-s_*)=D$. El cambio de coste sobre $F_0$ es
$$
                     -5j+2(4j-s_*)+3(h_*-j)=3h_*-2s_*=f.
$$
Se cumple también el valor de $F$. Por (2) de AS queda demostrado el teorema. $\square$

## 6. Controles

El [programa](control_cinco_unitarios_dos_caidas.py) usa funciones de [Dos caídas con unitarios](control_dos_caidas_unitarios.py). El [registro](cinco_unitarios_dos_caidas.log) verifica la pieza triangular y nueve geometrías con 32 dobles. Incluye realizaciones con uno, dos y tres triángulos, y los tres valores posibles del máximo de unitarios en una recta. Para cada ejemplo se comparan todos los coeficientes por dos vías, complementos generadores y divisores de las marcas. Los controles son auxiliares y no intervienen en la demostración.
