# Revisión independiente del apéndice al borde

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé el [Apéndice al borde](APENDICE_BORDE.md) antes de leer el código del autor.
No hallé errores de prueba.
Propuse la desigualdad estricta del §3 y el ejemplo cíclico del §4.
En el §5 pedí precisar la pertenencia de las imágenes a los grupos originales.

### Identidad y criterio de componentes

Cada fibra inicial con $h$ puntos pasa a tener $h+a$.
La igualdad $[h+a]=t^a[h]+[a]$ explica la identidad por grupo.
Cada punto de dos cilindros distintos tiene todas sus coordenadas acotadas por $D$.
Por ello, al alcanzar $f+a\ge D+1$ se conservaron todos los solapes.
La resta de las copias adicionales da exactamente (1), incluso cuando se fusionan maximales.

Verifiqué la inyección del §3.
Cada etiqueta conserva al menos un índice anterior en su imagen.
Para obtener desigualdad estricta, maximice la coordenada asociada a una etiqueta.
Si una preimagen existiera, quite una unidad en otra coordenada positiva.
La etiqueta se conservaría con una coordenada asociada mayor.
Si no existe otra coordenada positiva, la preimagen ya excedería la cota transversal.

En el borde, el exceso se obtiene por diferencias sucesivas de los solapes.
La suma de esas diferencias es $k_D$.
Dos cajas comparten un divisor de grado $D$ exactamente cuando sus mínimos suman al menos $D$.
Así deben tener idéntica dirección si se pretende anular el exceso.
La condición se propaga por cada componente conexa y es suficiente.

### Extensión y ejemplo

En $f+a\ge D+2$, un acierto conserva los primeros $D+2$ coeficientes en los cilindros.
Por tanto $k_D=k_{D+1}$.
La desigualdad estricta da $k_D=0$.
Sin solapes desde ese grado, $P=(1-t)H_C-R$ se anula por completo.
La identidad $P=t^aQ$ obliga $Q=0$.
Esto también demuestra la implicación del §4 sin recurrir al transporte exacto.
El ejemplo cíclico muestra el límite para ejes admisibles.
Tras el segundo aumento se conservan las tres parejas y aparecen los tres cuadrados.

### Refuerzo para tres ejes máximos

Verifiqué (4) restando $P$ de $Q$ y dividiendo por $1-t$.
La pérdida en grado $f$ exige una coordenada libre igual a $f$.
Todos los exponentes de ese grupo en su dirección son entonces $f-1$.
Sus dos exponentes transversales suman $D$ y están entre $\delta$ y $f-1$.

Las dos inyecciones cuentan exactamente las copias de solape, incluidas las triples.
En el cruce con el grupo de exponente fijo, ambas coordenadas libres quedan cubiertas.
La coordenada reducida mide hasta $f-2$.
Por tanto falta la imagen con coordenadas $(f-1,\delta,0)$.
Esa celda original pertenece también al grupo con transversal de tamaño al menos $f$.

En el otro cruce, fije primero el valor de la tercera coordenada.
Elija las cajas con mayor ancho transversal en ese corte.
Disminuya la coordenada del mayor ancho.
La otra coordenada libre queda cubierta porque el eje elegido tenía exponente máximo.
La elección depende solo de la coordenada conservada, y la aplicación es inyectiva.
El recuento estricto contradice (5).

## Controles independientes

Preparé tres programas antes de acceder al control del autor.
Use Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B revision_apendice_borde/comprobar.py
python3 -B revision_apendice_borde/cruces.py
python3 -B revision_apendice_borde/maximos.py
~~~

Los datos incluyen familias abstractas de maximales.
No supuse que correspondieran a matroides.

**Borde.** El [primer programa](revision_apendice_borde/comprobar.py) reúne divisores mediante máscaras.
Examina subconjuntos no vacíos de monomios de grado $2D$ con ejes admisibles.
En tres variables recorre $D=0,1,2$ completos.
Para $D=3$ limita el tamaño a tres maximales.
En cuatro variables recorre $D=1$ completo.
El [registro](revision_apendice_borde/comprobar.log) incluye 37157 familias y 126910 orientaciones.
Contrasté aumentos de uno y tres con la repetición del nivel $D$.
También comparé las cantidades exactas de orientaciones válidas con las calculadas por componentes.

**Solapes.** El [segundo programa](revision_apendice_borde/cruces.py) cuenta cada grupo y cada cilindro separadamente.
Se usan tres variables y hasta tres maximales.
Los parámetros $(D,f)$ son $(1,1),(2,1),(2,2),(2,3),(3,3)$.
Fijé $R$ como la truncación de $(1-t)H_C$ hasta grado $D$.
Es una elección formal de control.
Contrasté las identidades y la desigualdad estricta en 6792 orientaciones.
Véase el [registro](revision_apendice_borde/cruces.log).

**Ejes máximos.** El [tercer programa](revision_apendice_borde/maximos.py) usa la misma truncación.
En tres variables recorre $1\le D\le4$, $1\le f\le D$ y hasta tres maximales.
El [registro](revision_apendice_borde/maximos.log) contiene 22660 orientaciones.
Verifiqué la equivalencia entre acertar al llegar a $D+1$ y cumplir las dos condiciones (3).

Ningún cálculo interviene en las pruebas.

## Corolario adicional del §6

Revisé la cota para cualquier corrango.
La fórmula (5) de [Transporte exacto](TRANSPORTE_EXACTO.md) da la distancia indicada.
La marca dominante tiene grado al menos igual a esa distancia.
Las coordenadas transversales no cambian al trasladar.
Esto da la cota $n-w_*-1$.

Otra comprobación usa las primeras colas retiradas.
Por (3), ningún punto compartido pierde una copia.
Entonces $R-(1-t)H_f$ suma sin cancelaciones los comienzos de todas las colas.
Por la fórmula de hiperplanos, el primer grado es $n-w_*$.
La celda transversal de esa cola tiene grado no negativo.
Su fibra tiene longitud hasta $n-w_*$.
Toda caja del grupo que la cubre tiene longitud hasta ese mismo valor.
Algún exponente elegido es, por tanto, a lo sumo $n-w_*-1$.
Un máximo mediría al menos $(n-c)/c$.
La desigualdad estricta del corolario excluye esa posibilidad.

También verifiqué la elección del centro.
Si los hiperplanos indicados no comparten puntos, reduzca sucesivamente la intersección.
Cada reducción disminuye el rango porque ambos conjuntos son cerrados.
Tras $c$ pasos como máximo quedaría el vacío.
Los complementos elegidos cubrirían el suelo con menos de $n$ elementos.
Si no hay hiperplanos indicados, cualquier centro sirve para evitar esta obstrucción.

El [cuarto programa](revision_apendice_borde/cota.py) parte de un hiperplano uniforme de rango $c-1$ sobre $m$ elementos.
Agrega dos puntos genéricos de pesos uno y $f$.
Cuenta los generadores según cuántos elementos se eligen en cada parte.
Verifica el primer grado de $R-(1-t)H_f$ y la comparación con el promedio.
Se usaron $2\le c\le6$, $c\le m\le25$ y $1\le f\le6$.
En 660 casos, la cota excluyó 363 elecciones exclusivamente máximas.
Para $c=3$ y $f=1$ se comprobó la condición $m>4$.
Véase el [registro](revision_apendice_borde/cota.log).

~~~sh
python3 -B revision_apendice_borde/cota.py
~~~

## Segunda vuelta

Verifiqué la desigualdad estricta, la prueba directa del §4 y el ejemplo cíclico.
La precisión del §5 sobre las proyecciones resuelve la observación anterior.
El §6 y su alcance son correctos.
Revisé el programa del autor y reproduje su registro.
También reproduje los cuatro registros independientes.
No quedan observaciones pendientes.
