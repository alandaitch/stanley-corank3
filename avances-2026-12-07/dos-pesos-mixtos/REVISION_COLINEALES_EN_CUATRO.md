# Revisión de unitarios colineales en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a CL35 de
[Unitarios colineales en cuatro caídas](COLINEALES_EN_CUATRO.md)
ni al corolario por refinamiento del §5. La afirmación requiere
las hipótesis indicadas y depende del cálculo finito.

## Primera lectura

Para $k=0$ verifiqué la primera condición de Clases excepcionales,
pues cada rayo fuera de la recta de unitarios contiene a lo sumo
dos dobles y la restricción de dobles tiene rango tres tras las
reducciones. Para $k>0$ rehecha la cuenta de $uy$, las posibles
contribuciones de la recta de unitarios a $M+2N_5+3k$ son
uno, dos y tres, siempre $3-I$. De ahí salen la identidad de (1)
y su desigualdad usando $u\ge3$. Si $Y>0$, de $y\ge6$ y la
paridad sale $k\ge7$, y con $k\le8$ resulta $y\le8$.
En (2) el menor tamaño $p$ de una familia acota el segundo por
$\lfloor(R-p)/(u-1)\rfloor$. Si al incrementar $p$ hasta $r$ baja
este piso en uno, su valor anterior es al menos $p+1$, por lo que
el producto no decrece. Para (3) cada grupo corta la recta de
corte par en a lo sumo un doble y se descuentan los de $A_0$.

En las piezas del §3 revisé el consumo de dominós y copias de
$\beta$. Se tiene $2q-Y=2m_0+4b_0$, lo que restituye exactamente
la capacidad de cuadrados al descontar el área $F$ y retirar
$b_0$ rectángulos de altura tres. En el caso con solo piezas de
altura nueve se conservan dos posiciones para las cantidades de
$\alpha$ que no completan un múltiplo de tres, y el margen de 24
cubre la protección. Para $Y=0$ el mínimo $j$ permitido controla el
mayor $D$ y la mayor exigencia en (4).

## Segunda lectura y controles

Revisé la suma de las pérdidas de posiciones. En la segunda
terminación se cuentan hasta cuatro en la salida y dos, tres,
cuatro y cinco en los pasos de diferencia dos. En la primera,
la separación de intervalos en el paso de tres a cero evita
usar una transición de residuo tres. El costo de perder dos
primeras alturas se cubre con $4l$. Se cumplen los márgenes
de (5) y la desigualdad cuadrática desde $w=153$.

Comprobé la referencia añadida a Tres colas para $u=1$ y
el argumento adicional del §5. La condición sobre los grupos
de tamaño a lo sumo tres permite contar incidencias en unos y
doses por su resto módulo tres. Para $3\mid y$ la única
partición que puede tener partes pequeñas sustituye una terna
por un par y un punto o por tres puntos. Si $y$ deja resto uno
las particiones tienen los mismos tamaños. Esto da el orden por
refinamientos requerido en Clases excepcionales.

Adapté [mi programa de NC35](revision_colineales_en_cuatro/prueba.cpp).
Antes de consultar el control y el registro de la autora comprobé
por distancia mínima las 714 celdas de 13 piezas, recorrí
2 896 636 sufijos y obtuve las 45 segundas opciones usadas.
Reproduje el registro de la autora. En la primera ejecución
había ensayado dos alternativas adicionales descartadas. Al limitar
las alternativas a las filas exactas del §3, coinciden los
10 145 617 controles de posiciones. En el
[registro propio](revision_colineales_en_cuatro/prueba.log)
las ternas se cuentan después de la cota de área individual y
antes del filtro de incidencias. Para reproducirlo desde el
directorio de la nota se emplean aserciones activas.

~~~sh
c++ -O3 -std=c++17 revision_colineales_en_cuatro/prueba.cpp -o revision_colineales_en_cuatro/prueba
revision_colineales_en_cuatro/prueba | diff - revision_colineales_en_cuatro/prueba.log
~~~
