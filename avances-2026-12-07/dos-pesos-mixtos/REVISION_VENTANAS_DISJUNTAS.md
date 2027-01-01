# Revisión de ventanas disjuntas

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Lecturas

Revisé dos veces [Ventanas disjuntas](VENTANAS_DISJUNTAS.md).
No encontré brechas. La restricción por un filtro principal conserva
los intervalos supervivientes y sus maximales. Cada prefijo que era ideal
se restringe a un ideal después del mismo traslado.

Comprobé las seis cotas de origen de la tabla del §3. En los ejes
distintos del que se está acotando se necesita alcanzar las dos
coordenadas del sitio. Los máximos restantes son los de la tabla. Cada
sitio testigo domina estrictamente las dos cotas de su fila y es un sitio
no central, así que la exclusión subsiste tras retirar la central. El
argumento para no admitir ningún orden es independiente de la búsqueda
en [Tres cajas necesarias](TRES_CAJAS_NECESARIAS.md).

El teorema de [Unir certificados](../../continuacion-ponderada/raiz/UNIR_IDEALES.md)
se aplica usando aquí $y,x$ para el par de ejes de los bloques crecientes
y decrecientes, respectivamente. Comprobé ambas proyecciones con los
cortes enunciados. La altura mixta se escribe también $26(j-i+1)-c-d$.
Solo puede anularse para $j=i+1$ y $c=d=26$, dando el recuento de sitios
del §4. Los vecinos inferiores horizontales de las cajas mixtas pasan,
si existen y salen de la caja, a una de suma de origen menor. En el
borde de los bloques locales basta la cota de las proyecciones.

La desigualdad $X_i+Y_j\ge26m$ para $i<j$ hace disjuntas las ventanas
de sitios. Esto permite sumar las diferencias simétricas detectadas por
restricción. No se exige que cada ventana pierda un sitio, porque podría
ganarlo. La división por dos en la cota global usa la igualdad de los
dos tamaños totales. Para las cajas, en cambio, el ciclo de dependencias
implica al menos una pérdida por ventana mala. Estas dos conclusiones
admiten cualquier permutación de ejes en el resultado ordenado, que
sigue siendo ordenado. Son cotas para la distancia total.

## 2. Control

Escribí [mi programa](revision_ventanas_disjuntas/prueba.py) antes
de consultar el del autor. En cada matroide conté los subconjuntos
generadores de la expansión restando del total los de soporte vacío,
unitario, de dos puntos o una de las ternas largas. Convertí el resultado
en la serie del dual. Reconstruí cada ideal por columnas, verificando
continuidad desde cero y monotonía de alturas. Las sumas por grados de
los intervalos verticales dieron la misma serie. Se verificaron las
dependencias de caras de las cajas, las restricciones por ventanas y
el criterio recursivo para la última caja en los dos ideales locales.

Ensayé los 62 ideales de uno a cinco bloques y las 651 parejas de
igual número de bloques. Las distancias fueron las previstas.
También reproduje el registro del autor sin diferencias.
El [registro propio](revision_ventanas_disjuntas/prueba.log) se obtiene
con Python 3.10 o posterior y las aserciones activas.

~~~sh
cd revision_ventanas_disjuntas
python3 -B prueba.py | diff - prueba.log
~~~
