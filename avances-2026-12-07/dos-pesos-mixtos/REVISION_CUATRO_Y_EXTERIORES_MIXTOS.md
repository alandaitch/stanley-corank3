# Revisión de Una recta larga con cuádruples y pocas incidencias unitarias

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Dos lecturas de [la nota](CUATRO_Y_EXTERIORES_MIXTOS.md), la
segunda con el §5 y el control del autor. No encontré brechas.
El máximo cuatro asegura que existe al menos un cuádruple. Para
exteriores todos dobles vale el corolario de Promover un centro,
que incorpora resultados asistidos por cómputo. Para exteriores
mixtos revisé el argumento a mano.

## Incidencias

La cota superior de $H$ sale incluso restando solo el término del
corte máximo. De $F\le H/100$ y $4F\ge N_1K$ sigue $N_1\le2W/25$.
La masa de $A_0$ y las parejas de exteriores dejan al menos $W/5$
simples. Si todos los exteriores pesaran uno, cada uno vería esos
simples en rectas distintas, contradiciendo la cota superior de $F$.
Un exterior de peso al menos tres generaría demasiadas rectas de
masa al menos cinco al verlo desde los simples de peso dos o más.
Así todos los cuádruples están en $A_0$.

En el caso restante hay un exterior unitario y otro doble. Al fijar
el doble, sus rectas con los puntos de $A_0$ son distintas. Cada
triple o cuádruple consume una de las $k+\delta$ rectas de masa
al menos cinco disponibles, y cada cuádruple consume además una
unidad del presupuesto de cortes. Así se obtiene (2) y después
(3), incluida la cota $F_4\le R+K$, que solo cobra rectas
diferentes de la máxima. Para (4) comprobé por el numerador las dos
correcciones $F_3,F_4$ y el descuento de $A_0$ al contar rectas
con algún peso de tres o cuatro. Las rectas de $s,R,L_0$ presentan
un unitario. El exceso de incidencias de los unitarios da $X\ge-1$.

## Bandas y control

Con el convenio de Mezclas, las bandas de catorce filas dan
$C=15,\eta=7K-13,F=7K-36$. Al asignar $Q=M-15q$ cuadrados el
gasto en dominós es $n_2=\eta-M-(7K-28)q$. De ahí sale la ganancia
de $8q$ en $2n_1$. La cota inferior de $n_2$ permite la protección
superior de las bandas de cuadrados, también para ancho impar.
El criterio desde (7) de Mezclas solo requiere estas capacidades,
la igualdad de parámetros y $K\ge6$. En particular no se necesita
la ausencia de cuádruples de las reducciones previas de Mezclas.

Preparé el [control independiente](revision_cuatro_y_exteriores_mixtos/prueba.py)
antes de leer el del autor. El
[registro](revision_cuatro_y_exteriores_mixtos/prueba.log) incluye
mil geometrías pequeñas con $K$ acotado y exteriores mixtos para
las identidades y las cotas de incidencia, 112 anchos de bandas,
112 000 repartos y ocho márgenes por diferencias finitas. Las
geometrías pequeñas no necesitan satisfacer el umbral en $W$.
Después reproduje ambos registros, incluidos los 432 ensayos
por multiplicidades del autor dentro de (1).
