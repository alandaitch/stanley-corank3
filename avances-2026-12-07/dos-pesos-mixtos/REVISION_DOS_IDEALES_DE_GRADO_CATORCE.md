# Revisión de dos ideales de grado catorce

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Lecturas de la prueba

Revisé dos veces [Dos ideales de grado catorce](DOS_IDEALES_DE_GRADO_CATORCE.md).
La matroide se entiende sin lazos. Los cuatro puntos de la recta larga y
los dos exteriores en posición general dan las diez rectas indicadas. Los
pares con uno de los exteriores tienen masas $9,7,7,6$ y $7,5,5,4$.
El otro par tiene masa ocho. La incidencia en los seis puntos da los
coeficientes de grados 12 a 14 tras descontar las tres rectas de masas
cinco y cuatro.

En el primer ideal las dos cajas de cada índice quedan separadas por
$l_i$, y entre índices consecutivos separa el plano de coordenada
$c_{i+1}$. Las caras inferiores no triviales quedan cubiertas, incluidas
las de las cajas $P_i$ con coordenada $a$ igual a $c_a$. Para bajar
en $i$ en estas últimas se usa $Q_a$. Las desigualdades para ello se
verifican con $l=(1,1,2)$ y $c=(7,5,5)$.

Coincido con la exclusión de las seis últimas cajas no centrales incluso
al variar los orígenes. Para $P_i$ basta advertir también que $Q_i$ no
puede dar el testigo en la coordenada $i$ de (1), pues su coordenada
$a$ es $c_a-2$. Para $Q_i$ la cota $b_a=0$ usa que el único posible
testigo en ese eje, $P_i$, no alcanza $c_j$ en $j$. En ambos casos
$P_j$ cubre el origen y ninguna de estas exclusiones requiere a la
central. En la segunda realización basta la monotonía de las alturas
en cada fila, junto con la disminución de tres al avanzar de la primera
a la segunda. Al multiplicar por $m$ se conservan las comparaciones
de sitios, los orígenes posibles de una última caja también escalan
por (1) y la serie se dilata como se afirma usando el numerador completo.
El ejemplo separa las propiedades en una realización concreta y no
excluye una M-descomposición ordenada para el vector de la matroide.

## 2. Control independiente

Escribí [mi programa](revision_dos_ideales_de_grado_catorce/prueba.py)
antes de consultar el del autor. Para $m=1$ enumeré los $2^{17}$
subconjuntos, comprobé independencia dual por el rango del complemento
y apliqué la transformación de $f$ a $h$. Para $m=1,2,3$ calculé además
el mismo vector por actividad externa en todas las bases de rango tres.
El exponente en cada base es la cantidad de elementos exteriores a la
base para los que algún elemento menor de la base es intercambiable.
Las celdas de ambas tablas por grados dan los mismos vectores.

Probé los $7!$ órdenes de sitios de cada realización. Al insertar un
sitio $p$, la parte nueva de su caja completa es un conjunto creciente
dentro de ella. El mínimo de cada coordenada $i$ se obtiene sobre la
arista que termina en $p-\mathbf1$ y varía solo en $i$. Ese mínimo
es el máximo de cero y las coordenadas $q_i$ de sitios anteriores con
$q_j\ge p_j$ para ambos $j\ne i$. La parte nueva es una caja si y solo
si el vector formado por los tres mínimos está en la parte nueva.
Así el criterio decide cada paso sin fijar la partición de antemano.
Resultaron cero órdenes válidos en la primera realización y 2 678 en la
segunda. El [registro independiente](revision_dos_ideales_de_grado_catorce/prueba.log)
se reproduce con Python 3.10 o posterior y las aserciones activas.

~~~sh
cd revision_dos_ideales_de_grado_catorce
python3 -B prueba.py | diff - prueba.log
~~~

También revisé el programa del autor y reproduje su registro sin diferencias.
No encontré brechas en la prueba.
