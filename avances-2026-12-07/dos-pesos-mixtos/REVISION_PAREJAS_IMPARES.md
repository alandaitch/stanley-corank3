# Revisión de Parejas de altura impar

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.
Revisó otra instancia de la misma familia de modelos.

## 1. Primera vuelta

Revisé [PIQ1](PAREJAS_IMPARES.md) y la
[tabla de racionales](racionales_parejas_impares.txt).
Completé mi control antes de consultar el programa y el registro
del autor. Usé como antecedentes [CFCT1](COEFICIENTES_DE_CORTES.md)
y [CMSX1](CORTES_DE_MASA_SEIS.md).

### Reducción de las incidencias

La corrección de cuatro en (1) para $k>0$ y $\Delta=1$ sale
en dos partes iguales. Una viene de descontar la pareja $1,0$
de $N_o$ y otra de $\beta=N_5+\Delta$. Si $k=0$, el ajuste de
$S-h$ cancela el de $\beta$. Como $A\equiv L\bmod4$ por parejas
y $A\equiv J\bmod4$ por el área, resulta la paridad de $D$.

Al sumar (2) sobre líneas usamos $\sum\binom i2=\binom u2$,
$\sum ij=u(W+6-u)/2$ y $\sum c_F=W-\delta$. Se obtienen los
dos límites con término constante $-84$. Para $u=17$, $D>0$
obliga a $D=2$, con margen acumulado de a lo sumo 26. Esto
impide las masas tres y cinco. La congruencia obliga entonces
a $\Delta=1$, así que $k=0$ por (1). Toda masa es par. Un
doble es imposible porque las rectas por él reparten los 17
unitarios. Sin dobles no habría cortes positivos con $t\le7$.

En (3) los coeficientes de las incidencias de parejas, de signo
libre, multiplican cuentas exactas. Para las correcciones se
usa que $\sum_{F\ne A_1}c_F\le z+2y$, que $A_1$ aporta al menos
$\sigma$ cortes impares y que cada doble exterior requiere una
recta con cantidad impar de unitarios. Un doble sobre $A_1$
tiene la misma exigencia fuera de esa recta si $z$ es impar.
Los signos de los coeficientes de estas correcciones están
verificados. La contribución de $A_1$ alcanza al menos
$\lfloor t/2\rfloor$ más $t+2d-7$ si $t$ es impar, y al menos
$\lfloor t/2\rfloor$ en caso contrario. Esto da (4).

El [programa racional](revision_parejas_impares/prueba.py)
verifica las cuarenta filas sin admitir repeticiones, las
inecuaciones (2), 5 778 comparaciones de (3), 664 pendientes,
los signos, las cotas necesarias para sumar y los límites
estrictos de (4). Desde siete dobles exteriores los márgenes
son afines porque el corte ya es positivo y la paridad fija.
El mismo programa calcula las edades por distancia a todas las
marcas alcanzables para ambas piezas, incluidos sus bordes.

### Las piezas

Por los límites estrictos y (1), $D$ positivo solo queda para
$u=15$, $t\le10$, con $2\le D\le14$. Si $k\le7$ solo caben
$t=6$, $D=2$, $k=7$, usando también la restricción para $k\le5$.
Si $g\ge1$ entonces $D\ge2\beta+4$, y con $k\le10$ esto exige
$k=9,t=6,D=4,\beta=0$. Para $g=2$ hay que tener $D\ge12$, y
por las mismas cotas $t=8,k\ge23$. En los casos con insuficiencia
de $\alpha$ para la pieza I el argumento de §4 usa correctamente
$2\alpha\ge k-\Delta$. Obliga a $k=9$ y a que exista un único
corte par por $N_o\ge30$, $\lambda\le4$ y $p\le10$. Con ello
$\lambda=4$ y $s\ge17$, así que sobran los 18 cuadrados de la
pieza II.

En primera vuelta objeté una afirmación sobre las parejas
inmediatamente a la derecha de una pieza. Con $k=9$, solo cortes
impares y paquetes, la terminación tras ellos tiene siete unos.
Las alturas comunes finales son $5,3,1,0$. Puede faltar el siete.
El autor agregó la restricción explícita sobre las dos parejas de
la derecha. En la excepción se descarta al buscar el grupo también
la última pareja de altura nueve. Como $N_o\ge30$ y $g=1$ sigue
habiendo sitio. Los demás finales sí permiten la estimación directa.

## 2. Segunda vuelta

Releí la elección de ubicación, el cierre de las parejas y
el argumento de capacidad. Las piezas contiguas no se acortan
porque ninguna tiene marcas en su primera columna. A la derecha
del último bloque queda libre de marcas la celda crítica al
poner el rectángulo de altura cuatro o los dos cuadrados.
Las bases de los rectángulos de altura tres están en filas pares,
y los desniveles corresponden a alturas comunes impares. No
hace falta proteger más de un dominó por base. Las plazas de
altura cuatro con $e_i=e_{i+1}$ permiten situar un cuadrado
a su derecha en ausencia de otra plaza utilizada a la misma
altura. Estas bases están separadas por múltiplos de cuatro
y no generan ambigüedad de ubicación. Tras ese paso basta la
capacidad de cuadrados de §5. Su exceso sobre el pedido es
$(2\beta-D+8g)/4$, no negativo por definición de $g$.
El número de sueltas y dominós es entonces el de (4) de CMSX.

Para la estimación de (6), dentro de un intervalo de $e_i$
constante solo puede perderse una unidad cuando termina una
racha de índices elegidos para altura tres. Hay a lo sumo dos
pérdidas. Se omiten a lo sumo $m$ alturas iniciales y el redondeo
de los sumandos cuesta a lo sumo tres por término antes de dividir
por cuatro. Así se obtiene (6). Al comparar con la cota para
$12\alpha'$ basta (7), pues $2\beta\le W$. En los intervalos
grandes verifiqué las sustituciones usando $m\le3$, $g\le2$,
$h\le(s+1)/2$. Para $8\le s\le36$ la última desigualdad del §6
tiene el mínimo en los extremos para $W=100$ y mejora al crecer
$W$.

El [barrido independiente](revision_parejas_impares/prueba.cpp)
incluye mi control anterior de CFCT adaptado a $W=9,11$. Son 87
listas y 373 valores de $\alpha$. Para (5) formé las particiones
de los cortes restantes, varié $W$ y reconstruí las alturas a
partir de la lista de caminos. Verifiqué el área y los desniveles
y calculé $N_o$ de dos maneras. Para cada valor de $\beta$
reconstruí las parejas reservadas y exigí explícitamente las
alturas siete y cinco donde se necesitan. Confirmé las tres
filas de la tabla del §7 y las cinco pruebas donde fue necesario
pasar a otra ubicación.

Comprobé en el programa del autor que se verifican las dos alturas
a la derecha tanto para la primera ubicación como para las otras.
Reproduje los registros del autor y el propio. No tengo objeciones
pendientes. Para repetir [mi control](revision_parejas_impares/prueba.log)
desde la carpeta de esta nota, con Python 3 y C++17 y aserciones activas,
se usa

~~~sh
cd revision_parejas_impares
c++ -O3 -std=c++17 prueba.cpp -o prueba
{ python3 prueba.py ../../racionales_parejas_impares.txt && ./prueba; } | diff - prueba.log
~~~
