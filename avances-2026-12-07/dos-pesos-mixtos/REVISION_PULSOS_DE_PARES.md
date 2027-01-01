# Revisión de Pulsos de pares en tiras de ancho fijo

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](PULSOS_DE_PARES.md).
PDP1 se sostiene como candidato a mano.

En los pulsos las marcas ocupan solo las columnas impares.
Al comparar dos parejas consecutivas se pagan dos pasos
hasta la columna impar siguiente. Verifiqué (5) y (6)
incluidos el índice $h=1$ y la coincidencia con el comienzo
del período. Las entradas superior e inferior respetan la
cota y los triángulos de cada marca. La telescopía da (4).
En el período del §4 la diferencia entre las dos fases es
$c-2$ módulo $2c-2$. La marca adicional de la pareja derecha
cuando $h=1$ no acorta la primera subida del perfil.
El comienzo y el cierre son válidos también para $c=3$.
Tras un período adicional las correcciones iniciales están
fuera de la distancia que pueden usar las celdas. Al evaluar
los funcionales se obtiene $(c-M)W_2\le0$.

En el §5 las piezas de seis y ocho columnas se comparan con
el relleno regular después de atender a las bandas de
protección. Las diferencias son opuestas y, junto con
$W_2=0$, anulan las primeras coordenadas tras elegir
$w_1=0$. Para (10) la marca de $(2,3)$ elimina la posible
edad $D+1$. La banda siguiente conserva la cima de las
últimas cuatro columnas. La desigualdad entre las edades
$D-1$ y $D$ fuerza la anulación de las dos coordenadas
siguientes en el paso inductivo.

### Control independiente

Preparé y ejecuté [un programa propio](revision_pulsos_de_pares/prueba.py)
antes de leer los controles del autor. Medí las edades en
las columnas físicas para $2\le c\le23$ y dos anchos por
valor. Se verifican las cuentas de los pulsos internos,
varios períodos consecutivos del §4 con sus cierres y
los cambios de los §§5 y 6, incluidas las desigualdades
de los índices altos.

El [registro](revision_pulsos_de_pares/prueba.log)
abarca 1 522 852 celdas de pulsos, 101 420 de cierres y
356 936 de piezas. Se reproduce en Python 3.10 o posterior
con aserciones activas.

~~~sh
python3 -B revision_pulsos_de_pares/prueba.py
~~~

## Segunda vuelta

Revisé de nuevo el paso del cono al retículo.
Repitiendo los bloques se alcanza altura múltiplo de $c$
y por separación y compacidad se reduce a un conjunto finito
para el cono. En el grupo, a dos alturas iguales se les puede
añadir un mismo complemento suficientemente largo. Los cambios
triangulares en las coordenadas altas y el vector
$(1,2,-3)$ en las bajas generan el retículo deseado, incluso
para $c=2$ donde basta este último. La eliminación de
denominadores permite realizar los opuestos con coeficientes
enteros no negativos. Las bandas ordinarias extremas se
pueden conservar en la pila.

Reproduje el registro del autor en 36 557 552 celdas.
Los controles son auxiliares. No encontré objeciones pendientes.
