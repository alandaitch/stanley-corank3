# Revisión del salto de dos con centro impar

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente por IA de [Salto impar](SALTO_IMPAR.md).
Prueba candidata a mano desde trece.
Con siete, nueve y once se usan verificaciones finitas.
No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Partí de la nota y de las coordenadas de las marcas.
Escribí un control independiente antes de consultar el código de autor o su registro.
Luego contrasté los dos métodos.

DMAS1 aplicado con $A,L$ ordenados da (1) en una base de polinomios.
Al restar los montos sucesivos aparecen las sumas de dos precios consecutivos.
El último monto es $c$, con $U_c=0$.
Así se llega hasta el grado $2c+2$, inclusive.
La fórmula usa $Q(-1)-Q_0$ porque $P,L,c$ son impares.
Las cuatro filas del §2 salen separando el rectángulo de la marca interior.
En particular la segunda aporta $-M/c-Z$ tras restar la referencia.
La cuarta y el cuadrado terminal tienen errores opuestos.
Esto da (2) y (3).

Para el cilindro general comprobé la sucesión de destinos del §3.
En una abscisa fija se elige la mínima suma de coordenadas alcanzable.
Al movernos a la izquierda, una nueva marca elimina los destinos anteriores
que la alcanzan sin pagar más.
En la cuarta franja, $g\le2d+2$ equivale a $c\ge3a$.
La igualdad permite conservar el destino 1.
En la quinta, la separación vertical de 3 y 5 es $m-2>0$.
En la última los intervalos tienen largos $c,d,c,b$.
Los respectivos desplazamientos son $0,a,0,t$.
Así $a+d=t+b=c$ limita el grado por $c-1$.
Por tanto (1) absorbe todo el cambio de ancho a $A$.

Comprobé los numeradores módulo $z^{c+2}$ franja por franja.
La suma $8(1-z^c)$ implica $Q_c=Q_{c+1}=8c$.
Los valores en menos uno suman nueve, incluido el caso $c=3a$.
Así el coeficiente de $Z$ es uno.
El de $M$ es $8-3H/c=-1+12/c$, negativo desde trece.
Como $M\le0$ y $Z\ge-M/c$, el cilindro fuerza $M=Z=0$.

En el cierre se conserva la edad de la segunda fila en posición central.
El contacto de la derecha cumple $L+c\ge2c+1$.
La suma aumenta en uno, por lo cual se puede cerrar el cruce.
En su diagonal basta $2c-3\ge L$.
La diferencia del error con el de VADD1 se anula por (1).
Con $X+2Y=0$ se obtiene $Y=-3X-5Y\le0$.
La tercera fila terminal da el otro signo.
La ampliación conserva las dos desigualdades sobre la masa total requeridas por AETE.
SIEX2 usa los resultados previos hasta cinco exteriores, con dos grandes o con $c+1$.
En el caso restante hay otro grande al menos $P$.
No vi una restricción adicional sobre $A$.

## 2. Cortes y controles

El programa independiente calcula las edades desde arriba y desde la derecha.
En la parte periódica usa dos copias para medir la primera.
Para cada abscisa basta considerar una vuelta hacia arriba.
En el montaje incluye ambos extremos y varios períodos enteros.
Comprueba la separación comparando las puntas de todos los triángulos.
Para dos marcas basta tomar su mínimo coordenada a coordenada.
Si ambas distancias son menores que $c$, hay solapamiento.

Con siete, nueve y once se obtuvieron los tres perfiles indicados.
Los numeradores del coeficiente de $M$, con denominador $c$, son $-1,-1,-5$.
La prolongación del caso once es válida también en los cortes.
Toda celda adicional a la izquierda añade su distancia a la primera abscisa antigua.
El control verifica allí edad a lo sumo $2c$ en el caso inicial.

En el programa del autor se miran los comienzos de franjas.
Es suficiente porque el conjunto de marcas posibles no cambia dentro de una franja.
Las distancias decrecen al avanzar en ella.
En la transición superior solo las últimas $2c+3$ filas requieren control para esos tres casos.
Abajo se cubren los huecos con las últimas esquinas y las primeras marcas.

## 3. Segunda vuelta

Pedí precisar el origen de las alturas en el corte superior.
En mi primer montaje las medí desde la última marca retenida.
La convención del §4 las mide desde el inicio del último período.
Corregí el montaje y comprobé la equivalencia en la segunda versión.
Respecto de $s$, los desplazamientos son $c,1,c-s$.
También pedí delimitar las marcas suprimidas y explicar el alcance del control finito.
Verifiqué esas aclaraciones en los §§4 y 5.
No encontré objeciones pendientes a SIEX1 ni a SIEX2.

El [control independiente](revision_salto_impar/revision.py) cubre los impares de siete a 83.
Desde once usa tres valores de $A$ por módulo.
Son 113 montajes y 22 241 300 celdas en sus franjas de control.
Las pruebas numéricas desde trece son auxiliares.
Reproducí el [registro](revision_salto_impar/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_salto_impar
python3 -B revision.py | diff - revision.log
~~~
