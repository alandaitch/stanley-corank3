# Revisión de Dos caídas con cinco unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

La versión inicial descontaba una unidad por corte impar en la estimación
de las parejas mixtas cuando ninguna recta contiene cuatro unitarios.
Señalé el caso de un unitario y dos dobles, donde el coste del corte es uno
y $i(j-1)=1$ supera a $3/2-1$. La versión revisada descuenta media unidad.
Este cambio es necesario incluso en geometrías efectivas. El control
independiente construye una de 37 puntos para la que $F=90$, $F_0=96$
y $D-q=9$. Propuse la corrección por varias copias de la pieza de lado
doce y el autor llegó también a esos parámetros.

## Segunda lectura

Con la corrección, la desigualdad por recta se cumple pues para un
unitario y al menos dos dobles la diferencia entre la cota y el término
es $2j-4$. Para tres unitarios y al menos un doble la diferencia vale uno.
No hay otro tipo de corte impar si $a\le3$. Se obtiene (4) y, si $f<4$,
hay a lo sumo dos libres. La cuenta de ternas por los complementos da
$m\le2$. En (10) de Ajustes el sumando de las rectas con varios unitarios
es $2(10-2m)$ antes de descontar los cinco. Restando $\sigma$ queda
$4(4-m)$, como se requiere en el §5.

La corrida inicial de unos se obtiene reservando las parejas finales con
las libres en posiciones pares. La cuenta da al menos 29 posiciones,
suficientes para una o dos piezas. Con tres piezas se necesita $s_*=9$,
lo que fuerza todos los cortes de longitud uno. Los triángulos se desplazan
en múltiplos pares y caben las trece posiciones de su diagonal excluida.
Por ello una sucesora externa no alcanza una celda de edad dos interna
y la primera sombra que sale de una pieza tampoco afecta la esquina
inferior izquierda de un cuadrado externo. La cuenta de $q$ y la de
parciales dejan espacio para los dos ajustes finales. Sus costes verifican
$-5j+2(4j-s_*)+3(h_*-j)=3h_*-2s_*$.

Con cuatro unitarios alineados, en la fórmula de holgura la parte impar
viene de los cortes de un unitario. La reducción por paridad de $F-F_0$
es correcta en el régimen $l<e$. En la igualdad de (5) con diferencia $-2$
se obtiene $l=0$, los exteriores al menos siete por el argumento de los
cuatro dobles ya ocupados, y $D-q=4$ por (6). Basta el triángulo único
con un parcial extra. Para $W=65$ las capacidades de los rectángulos
y los redondeos del §2 cubren también los extremos $T=33$ y $T=40$.
No encontré otra brecha.

## Controles

El [programa independiente](revision_cinco_unitarios_dos_caidas/prueba.py)
y su [registro](revision_cinco_unitarios_dos_caidas/prueba.log) verifican
los parámetros del triángulo, 488 ensayos de tableros y los casos de capacidad
para $W=65$. Se incluyen controles de las desigualdades auxiliares con Z3.
En la geometría explícita, cada pareja de unitarios se extiende con un
doble propio. Desde cada unitario se eligen además trece parejas de dobles
sin repetir aristas. Las demás rectas se completan con pares. Se calculan
los coeficientes por el numerador de rectas y se verifican por divisores de
los 555 maximales. Los cuatro últimos valores son $2080,2080,1575,555$.
Después consulté el programa del autor y reproduje su registro sin diferencias.
