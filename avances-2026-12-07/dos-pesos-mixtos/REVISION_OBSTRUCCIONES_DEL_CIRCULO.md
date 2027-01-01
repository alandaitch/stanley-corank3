# Revisión independiente de Automorfismos del círculo y obstrucciones a la inserción por cortes

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [OBCCX1 a OBCCX4](OBSTRUCCIONES_DEL_CIRCULO.md) en dos vueltas.
No encontré errores en las pruebas candidatas a mano.
Usé [Mosaicos de rombos](MOSAICOS_DE_ROMBOS.md) y [Dos puntos completan el círculo](STEINER_DESDE_EL_CIRCULO.md).
No consulté el programa ni el registro del autor.
Las obstrucciones conciernen a las inserciones y las etiquetas de estos mosaicos.

## Primera vuelta

### Automorfismos

El grafo de diferencias excluye como máximo seis vecinos por vértice.
Con módulo par, solo uno de los dos últimos términos independientes es par.
Da dos soluciones y el otro ninguna.
Con módulo impar hay una solución por ecuación.
Para al menos trece puntos quedan vecinos comunes por intersección de complementos.
Los vínculos de la tabla conectan cada grafo de diez a doce.
Pedí precisar que esos vínculos son suficientes.
En ocho, al fijar cero, cuatro y uno, las ternas fuerzan las demás imágenes.
Los ejemplos no afines de la tabla preservan todas las ternas.

### Dos lados

La perturbación de cualquier suma de subconjunto es menor que un cuarto del peso base.
Así no se invierten las desigualdades de cardinalidad.
Para índice impar solo sirve el prefijo de cardinalidad $3r-1$.
Debe servir para los dos intervalos de ese grupo.
La desigualdad entre $b_r$ y $c_r$ es necesaria aun sin imponer incidencias.
Pedí explicitarlo para separar esa obstrucción de la existencia de emparejamientos.

En la primera construcción los dos lados comparan sendos pares de pesos opuestos.
Si ambas desigualdades valieran, sumar produciría igualdad y ambas serían igualdades.
Eso contradice los pesos distintos.
En la segunda construcción basta una diferencia positiva entre los valores de $X$.
El factor tres supera el error de los dos signos.
En el caso intermedio, el menor impar que alcanza el umbral produce
$2\le(m-rd)/2\le2h$.
El valor reducido del doble de ese índice es estrictamente mayor.
Los casos extremos también cumplen las desigualdades, incluido $h=2$.

### Un punto nuevo

En el lado de coordenada dos nula, las etiquetas de los dos segmentos contiguos
se obtienen restando las otras coordenadas de las marcas y dividiendo por tres.
Son precisamente $k-2r+1$ y $k-2r$.
El agrupamiento de $B_r,C_r$ conserva los extremos exteriores de los dos intervalos.
El descenso a la primera capa conserva la inclusión requerida.

La congruencia de dos orígenes módulo $k$ sobrevive a toda transformación afín válida.
Si el origen pesado no es ningún $C_j$, la reflexión lo lleva entre uno y $k-1$.
El grupo del compañero llega estrictamente después.
Hay un intervalo que usa una sola letra del peso mayor.
Los cortes separados por el salto de $2U$ no pueden tocarlo.
En el caso restante, al reflejar también se actualiza el índice de la primera pareja.
Se puede tomar $j\ne i$, incluso cuando $k-i=1$.
El margen del intervalo elegido solo emplea peso uno.
El salto de $2V$ excluye entonces toda suma de prefijo.

## Segunda vuelta

El texto corregido precisa el alcance de la tabla y la libertad de emparejar.
Verifiqué también OBCCX4 en esta vuelta.
La inyectividad obliga a que el incremento afín tenga orden exactamente $m$.
Por tanto el módulo mayor es $dm$ y el incremento es $d$ por una unidad.
La posible traslación de orden tres se absorbe rotando los ejes.

Antes de la marca grande de índice $dr$ aparecen los positivos hasta $2dr-1$.
Entre ellos sobreviven exactamente los múltiplos de $d$ hasta $d(2r-1)$.
Entre los negativos sobreviven los múltiplos hasta $-d(r-1)$ en ese recorrido.
En el trapecio correspondiente quedan las longitudes de las dos etiquetas $2r,-r$.
El otro lado se obtiene por reflexión.
En la cadena entre dos marcas escaladas, las etiquetas transversales cambian en $\pm j$.
Para $1\le j<d$ ninguna de esas dos etiquetas conserva peso positivo.
Por tanto los dos segmentos opuestos restantes se identifican.
Propagando desde cada lado, los hexágonos correspondientes recuperan las seis posiciones originales.
Cada vértice interior pequeño no marcado pertenece a uno de esos hexágonos.
Esto da inclusión de sitios, incluso al deshacer hexágonos ajenos.
El coeficiente del último grado da igualdad de cardinalidades.

## Control independiente

Consultá el [programa](revision_obstrucciones_del_circulo/revision.py)
y el [registro](revision_obstrucciones_del_circulo/revision.log).
Solo requieren la biblioteca estándar de Python.

* Enumeré los automorfismos preservando ternas y vecindades en tamaños de cuatro a doce.
  Comprobé los grafos de diferencias hasta tamaño 120.
* Probé las dos desigualdades para $1\le h\le30$ y $2\le h\le30$, respectivamente.
  Hubo 2 576 comprobaciones simultáneas y 5 128 de lado único.
* Para $k$ impar entre cinco y 51, probé 3 792 pares ordenados de parejas especiales.
  Permití cualquier subconjunto de las letras pequeñas.
  La obstrucción persistió.
* Reconstruí las coordenadas de vértices sin marcar por los puntos medios de sus aristas.
  Probé los cortes de la construcción positiva en 68 232 sitios.
  Para $10\le m\le35$ y $2\le d\le6$ comprobé 130 dilataciones.
  Anulé directamente los pesos de las etiquetas ajenas y comparé los conjuntos de sitios.

Las pruebas a mano no dependen del alcance finito.

~~~sh
python3 -B revision_obstrucciones_del_circulo/revision.py | diff - revision_obstrucciones_del_circulo/revision.log
~~~
