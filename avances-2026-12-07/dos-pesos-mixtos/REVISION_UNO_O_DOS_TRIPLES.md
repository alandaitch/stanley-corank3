# Revisión de Uno o dos triples con nueve o más unitarios

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Revisé dos veces la [nota](UNO_O_DOS_TRIPLES.md). No encontré una brecha en el argumento bajo las hipótesis dadas, incluidas las reducciones citadas. El resultado se refiere a $u\ge9$, $t\in\{1,2\}$ y masa total $n\ge48$ con $h_{r-2}\ge h_{r-3}$.

## Primera lectura y cálculo independiente

- Para una pareja de franjas de borde, todas las columnas de cuadrados alcanzadas están dentro de las que toca la franja más ancha. Esto vale incluso si se toca un cuadrado por las dos franjas. En las franjas interiores, los dos sucesores de cada celda de edad dos quedan dentro de la pieza. La fila superior común da dos marcas y una edad uno en sus tres últimas posiciones. Así se verifican las cuentas incluso con anchos distintos en las cuatro franjas.
- La alternativa con zonas usa $8(q-D)=F+3g-2L_*$. Si hace falta elevar $p$ por $g<0$, el exceso de celdas disponibles respecto a las marcas restantes es $g+8p$. La identidad del coste en el §4 se obtiene al sustituir $b'=q+3p-D$. La estimación del área da $D\ge18p$, suficiente para dejar hasta $15p$ cuadrados reservados antes de desarmar $b'$.
- En (5), la suma obligada fuera de $A$ equivale a $dt-bp+2(\binom t2-\binom p2)$. La primera identidad de (6) cuenta parejas mixtas y resta el exceso de contar una recta varias veces, incluyendo con signo las rectas de solo unitarios. El resto del presupuesto permite el refuerzo por $P$. En (7) las incidencias descontadas pueden superponerse, lo que es válido para una cota inferior de $g$.
- La retirada conserva el mismo $l$ y reduce el único corte máximo en dos. La restitución agrega exactamente $z$ edades dos y $2z+v$ edades uno en dos filas. La inducción solo requiere conservar el corte extremo. No hace falta que el tablero resultante conserve todo el orden de AS.
- Verifiqué los límites en (9), la afinidad por separado y las pendientes del §7. Cuando $u=9,v=4$, la diferencia $f-(2W-2)$ se reduce a $-22-2p-9e/2$, mayor o igual a $-31$. La corrección del §7.2 para $B<40$ gana al menos $15k/80$ con $k\ge256$.

Escribí un [control independiente en C++17](revision_uno_o_dos_triples/prueba.cpp) de los tres tramos de parámetros antes de leer el programa de la nota. El cómputo calcula primero la cota entera del defecto de cuadrados y después redondea el número de zonas. Cuenta los lugares por coordenadas. Para las franjas añadí controles locales de edades y de cuadrados inhabilitados. Estos últimos son muestras que complementan los argumentos generales del §3.

~~~sh
cd revision_uno_o_dos_triples
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba
~~~

El [registro](revision_uno_o_dos_triples/prueba.log) da las ocho cifras de la tabla sin casos abiertos. De las opciones de la segunda recta, 94 771 para un triple y 33 379 para dos se resuelven en el paso de las zonas.

## Segunda lectura

Contrasté los cálculos del texto con el programa de la nota. La segunda recta puede carecer de unitarios. En ese caso la cuarta cota de (6) usa $\lceil-k/3\rceil=-\lfloor k/3\rfloor$. Señalé el redondeo para numeradores negativos y verifiqué la corrección en el programa final. Volví a compilarlo y reproduje el registro sin diferencias. La selección de la segunda recta permite conservar la opción de igual terna que $A$. En las otras opciones las restricciones por intersección y presupuesto son necesarias. No se usa la realizabilidad de los perfiles.
