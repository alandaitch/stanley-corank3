# Revisión de Períodos generales para cada rectángulo

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](PERIODOS_GENERALES.md). La afirmación de
interioridad para $2\le a\le b$ se sostiene como candidata a mano.
Solo se trata aquí el cono de histogramas periódicos reales.

### Región de cada marca

Resté a cada destino mejor el correspondiente destino elegido.
Tomando la parte negativa de cada coordenada en valor absoluto
obtuve los doce pares prohibidos. Las sumas de coordenadas de
las diferencias, en el orden de la tabla, son

* $-u,-a,u-a$ para $A$.
* $-u,-2u$ para $B$.
* $-a-u,-a,u-a$ para $C$.
* $-u,-a,-a-2u,-u$ para $J$.

Son estrictamente negativas también para $2u=a$.
El desplazamiento no negativo de cada clase a un destino elegido
identifica la clase inicial. El total de las áreas permitidas es
$4a^2-u^2$, por lo que la inyección en esas parejas ya es biyectiva.
La diferencia entre las cuentas de $C$ y $A$ es $z^a[u][a-u]$.
En $J$ la parte adicional a la derecha de ancho $a-2u$ queda
vacía cuando $2u=a$, como requiere la fórmula.

### Funcionales

En (4), $L-l$ y $L-m$ son al menos los tres exponentes
$L-x,L-y,L-z$. El caso de igualdad permite la cancelación porque
los dos exponentes negativos que quedan suman el positivo restante.
El cambio lineal $ci$ aporta $cL$ en ambos lados de la comparación.
Verifiqué las sustituciones del §4, incluido $b=a$, cuando las dos
zonas de índices coinciden. En particular las dos cotas inferiores
en (6) suman la cota superior. La identidad de duplicación completa
el intervalo de residuos porque la simetría es impar y $d_0=d_a$.

Si $b>2a$, en cada progresión de paso $a$ la monotonía lleva de
cero a $B$, así que $B\ge0$. Las segundas diferencias de $F$
restringen los índices que pueden contribuir a $[2a-1,b-1]$
fuera de las coordenadas iniciales. La suma de los $w_j$ en ese
intervalo es cero y su primer momento vale $B$. El aporte inicial
se anula en $R$ y entonces se anula también en $T$.
El tramo creciente de $T$ obliga a $aB\le0$, como en la nota.

### Control independiente

Preparé y ejecuté [un programa propio](revision_periodos_generales/prueba.py)
antes de consultar los controles de Períodos generales.
El [registro](revision_periodos_generales/prueba.log) usa Python 3.12.16
y Z3 5.4.1, con aserciones activas y el módulo de Python de Z3 disponible.

~~~sh
python3 -B revision_periodos_generales/prueba.py
~~~

Verifiqué 342 toros por distancias a las cuatro marcas.
Comprobé la separación sobre histogramas de 144 pares $a,b$ con
$2\le a\le10$ y $a\le b\le3a+3$. Usé los dos rectángulos de la
prueba, los toros y los diagramas correspondientes a las sustituciones
de (4), recalculados por el numerador. Para los 81 triángulos necesarios
reconstruí las frecuencias por crecimiento de las sombras, con cada
fila como un conjunto de bits. Se descartaron funcionales de soporte
no nulos en $E$ mediante aritmética lineal racional exacta.

## Segunda vuelta

Consulté el programa del autor, reproduje su registro y verifiqué el
alcance del §6. Ambos controles emplean recorridos en el toro y
aritmética lineal racional. El del autor usa la lista completa de
diagramas y reconstruye las regiones de los destinos. El mío usa
solo las sustituciones y explora otros parámetros. Releí en especial
la duplicación y la suma en el intervalo central, incluido $b=2a+1$.
No encontré objeciones pendientes. Los controles son auxiliares.
