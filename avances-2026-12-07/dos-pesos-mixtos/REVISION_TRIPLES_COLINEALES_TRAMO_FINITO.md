# Revisión independiente del tramo finito de los triples colineales

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de
Alan Daitch. Dos lecturas y comprobación independiente. Ningún humano
revisó este texto. No hay prueba general.

No encontré una brecha en [el texto candidato](TRIPLES_COLINEALES_TRAMO_FINITO.md).
El resultado concierne a los pesos uno, dos y tres con al menos tres
triples colineales y la desigualdad $h_{r-2}\ge h_{r-3}$.

## 1. Reducciones y márgenes

Verifiqué la identificación del tramo que resta tras los tres antecedentes
del §1. El gasto de los grupos que dan $T$ es $\tau-a$ porque entre ellos
aparecen todos los dobles exteriores. En $B$ la restricción por el mayor
grupo de triple vale incluso si lo alcanzan varios triples, y el aporte
mínimo de cada grupo a (1) usa una cota superior para sus dobles.
Los grupos de $L$ no pierden masa. Así se justifican las restricciones
del barrido por listas. En el caso directo de seis exteriores, $T_1=1$
limita los grupos de todos los triples. Dos enteros consecutivos de
$[1,s-1]$ contienen un corte de la primera escalera. Su contención basta
para insertar desde el ideal de los seis puntos, cualquiera que sea su
proyección.

En (3), cada recta sin triple de masa al menos cuatro aporta $1+c$ a
$D$ y una unidad a $R$. Las de masa tres aportan solo la unidad a $R$.
En la cota de $F+y$ las rectas de masa tres con $q=0$ tienen al menos
un unitario, y las que tienen $q=2$ se pagan con parejas de un doble de
$A$ y un unitario exterior. El conteo de $\sum l(l-1)$ requiere a lo
sumo $2(n-1+b+g)$ adicionales por doble exterior en $N_0$, pues contando
también el triple hay $n+1+b+g$ puntos.

Cada recta elegida de $B$ tenía un punto más en la geometría original
que en el núcleo, a diferencia de las elegidas de $T,L$. Esto explica
el descuento de uno en el requisito de seis exteriores. Tomar por
separado los extremos admisibles en (5) y omitir la compatibilidad
entre dos elecciones solo puede ampliar el conjunto a comprobar.

Para $b+g\ge41$, $X\ge7$, la desigualdad del §5 se cumple ya en $X=7$
y aumenta con $X$. Para $3\le X\le6$, al avanzar en $g$ aumenta $f$
en $X+1$ y $U$ en uno sin aumento de $Y$. Si $b\ge41$ el término de
parte positiva ya es activo al aumentar $b$. Con $G\ge3$ basta comparar
esas pendientes en cada rama.

## 2. Ubicación de las marcas

Los primeros cortes de $B$ van a la derecha según Reparto y las demás
listas se pueden intercalar por orden de tamaño. Cuando $B$ está vacía
no hay grupo borrado de masa mayor que cuatro. Por eso desplazar todos
los cortes es compatible con la primera inserción incluso si se pierden
filas de ancho $s-4$.

Para las franjas comprobé la capacidad por cada par de columnas, incluida
la pareja que contiene un extremo de la franja. Para los cuadrados sin
franja, la cuenta de $\sigma$ coincide con el doble del número de
cuadrados de tamaño impar, también si la última columna se empareja con
una columna nula. El criterio con $F+y$ no requiere el orden especial
de cortes usado en las estimaciones numéricas de Ajustes. Para el
prefijo vacío de la interpolación, $V_0$ es vacío. Se usan todos los
grupos aceptados y las ausencias restantes se cubren por separado.
Así también se puede llegar hasta el tablero entero sin que quede
ninguna ausencia.

## 3. Programa y resultado

Antes de leer el programa del autor escribí [el control C++17](revision_triples_colineales_tramo_finito/prueba.cpp)
y [el lanzador](revision_triples_colineales_tramo_finito/prueba.py).
El [registro](revision_triples_colineales_tramo_finito/prueba.log) se
reproduce con las aserciones activas mediante

~~~sh
cd revision_triples_colineales_tramo_finito
python3 -B prueba.py | diff - prueba.log
~~~

Mi versión genera $T$ sin prefijar su suma y forma el tablero por
coordenadas de sus cortes. Después de la selección de rectas recorre
explícitamente todos los pares enteros que cumplen las cotas del paso
4, sin el atajo de decidir regiones completas por capacidades. Para
cada par que llega a la interpolación calcula edades usando las dos
sucesoras. Elige los grupos del §4 y **construye las marcas** que dan
el objetivo. Tras agregar los centros de grupos que no tocan el prefijo
retenido, marca las demás ausencias fuera del prefijo que no recibieron
ese pago. Completa en el exterior de $V_D$. Recalcula las edades y
verifica tanto el número de marcas como las cantidades de ausencias en
las dos sombras.

| Comprobación | Cantidad |
|---|---:|
| Perfiles | 3 741 772 |
| Criterio directo | 1 539 083 |
| Sin elección de recta | 69 |
| Perfiles en el paso 4 | 2 202 620 |
| Pares enteros del paso 4 contados por perfil | 6 417 873 670 |
| Perfiles con interpolación | 8 195 |
| Pares con marcas reconstruidas por interpolación | 16 854 |
| Pares de esos ensayos con desplazamiento de cortes | 10 |
| Pendientes | 0 |

El programa del autor y el propio concuerdan en los totales comunes.
Leí y ejecuté el del autor después del control independiente y reproduje
su registro. La segunda lectura del texto y los controles no cambió el
dictamen.
