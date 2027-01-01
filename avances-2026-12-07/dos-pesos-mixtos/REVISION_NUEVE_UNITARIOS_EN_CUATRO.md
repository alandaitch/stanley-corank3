# Revisión de nueve unitarios en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a NOVU1 de
[Nueve unitarios en cuatro caídas](NUEVE_UNITARIOS_EN_CUATRO.md).
La afirmación depende del cálculo finito indicado allí, de las notas previas y de la hipótesis sobre las caídas.

## Primera lectura

Verifiqué las reducciones al caso de nueve unitarios y las sustituciones
de PIQ y SFIM. En particular para $t=4$ la penalización del certificado
con $K=1$ mejora al sumar con $k=0$. Para $z=3$, $t'=6$ da
$B-h-c-10\ge-16/3$ si $k\le8$, y al ser par el miembro izquierdo
esto da la cota $c+6$. Para $k=0$ el término de $\Delta$ en
$2\beta$ absorbe el ajuste de $S-h$. Con $k\le2$ y $g>0$
se necesitan $D=4$, $\beta=0$ y no hay repeticiones de altura tres.

Revisé las sueltas de los desniveles, el inicio y final del sufijo
y las cuentas de cuadrados. Una repetición de altura tres cuesta
tres posiciones para cuadrados en vez de dos, de ahí la resta adicional
de $\eta$. En el caso de pieza final alta, la primera pareja libre
deja espacio para un rectángulo de altura cuatro y la siguiente
para su cuadrado de protección. Cuando no se dispone de tal rectángulo
alcanzan dos cuadrados por (3). Las demás reglas de contacto usan
la congruencia de las bases, o bien un rectángulo ya tomado por
el orden de derecha a izquierda. Las alternativas del §5 satisfacen
de nuevo $F=2q-Y$ y conservan la cuenta.

Rehice (7) descontando la primera altura de cada intervalo y omitiendo
la comparación final con la pareja vacía. Los costos adicionales
para las piezas ordinarias son a lo sumo cuatro por el cambio del pie
y tres por el descenso de una unidad de $r_i$. Al multiplicar (7)
por tres y comparar con dos veces (5) se obtiene la condición del §6.
En el extremo $t=8$, la segunda cota de área usa $v\ge11$ y
$h\le l/2$. Para $l=11$ la diferencia en el caso $3l<w-24$
es $w-199.5$, suficiente a partir de 201.

## Control y segunda lectura

Escribí y ejecuté [mi control](revision_nueve_unitarios_en_cuatro/prueba.cpp)
antes de leer el programa o el registro de la autora. Comprobé
1 456 márgenes hasta nueve dobles exteriores y las 770 celdas
de las 13 piezas por mínimo directo sobre las marcas. Para $D\le0$
probé permutaciones por orden lexicográfico y obtuve 103 369 índices
de área, con un número de intentos distinto por ese orden.
Revisé 309 516 cotas de área grande y 7 044 545 perfiles.
Enumeré $Y$ directamente, asigné los rectángulos superiores por pasada
y calculé una máscara por altura absoluta. Resultaron 79 931 721 ternas
y 18 107 027 controles de capacidad, incluidos los 72 usos de las opciones
alternativas. Coinciden las cantidades comunes con la nota.

Releí la prueba, cotejé las condiciones de ambos programas y reproduje
el registro de la autora. El [registro propio](revision_nueve_unitarios_en_cuatro/prueba.log)
se reproduce desde el directorio de la nota, con las dos tablas y sin
desactivar aserciones.

~~~sh
c++ -O3 -std=c++17 revision_nueve_unitarios_en_cuatro/prueba.cpp -o revision_nueve_unitarios_en_cuatro/prueba
revision_nueve_unitarios_en_cuatro/prueba | diff - revision_nueve_unitarios_en_cuatro/prueba.log
~~~
