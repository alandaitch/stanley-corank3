# Revisión de Parejas y letras sueltas por medias de las dos clases

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [PSMX1–3](PAREJAS_Y_SUELTAS_POR_MEDIAS.md) en dos vueltas.
No encontré errores en las pruebas candidatas a mano de la versión revisada.
Usé [Centros alternados](CENTROS_ALTERNADOS.md), §3,
[Reducción de pesos](REDUCCION_PESOS.md), §5,
y [Dos bandas](CENTROS_DOS_BANDAS.md), §§2–3.

## Primera vuelta

### Entrada y comparación por posiciones

En el uniforme, la proyección de cada sitio entre dos cortes individuales distintos
cabe en el rectángulo de cualquier corte superviviente del intervalo cerrado.
Al cerrar parejas disjuntas no desaparecen dos cortes consecutivos.
En las transiciones se puede agregar el centro a la izquierda o a la derecha.
En el primer caso se suma su peso al retroceso de todos los cortes exteriores.
En el segundo caso el avance se conserva.
Los cortes de los tramos laterales se mantienen o aumentan exactamente en el espesor.
Así se obtiene la inclusión en ambos sentidos de comparación.

Para las parciales, el patrón se decide con el entero $pu-sc$.
Si alcanza $\lambda c$, se restan $\lambda c$ en pasos de $c$.
Si no, se suma $u$.
Se conserva el intervalo entre cero y $u+\lambda c$.
Cuando se agotaron las parejas y faltan sueltas aún se puede colocar una tanda,
porque $u$ y la cantidad ya usada son múltiplos de $\lambda$.
También se puede terminar si primero se agotaron las sueltas.

Con cardinal fijo, la diferencia entre masas emparejadas se acota por $2c\Delta$.
Al considerar las sueltas, la misma diferencia se acota por $u\Delta$.
De ahí
$$
              (1/c+\lambda/u)\min(2c,u)\le2+\lambda.
$$
Las altas se asignan al grupo de mayor masa emparejada.
La diferencia entre referencias tiene el mismo signo que los dos errores de equilibrio.
Estos aportan en conjunto a lo sumo $6\Delta$.
Resultan $9\Delta$ para posiciones individuales y $10\Delta$ para tandas de dos.
Al pasar a las filas vacías se pueden conservar todos los cortes y sumar los intermedios.

### Perfectas y media común

En una perfecta, cada corte de $j$ parejas se aparta de $2j\mu$ a lo sumo $2\Delta$.
La primera parcial admite el extremo de masa emparejada del signo elegido.
Su referencia dista de la media acumulada a lo sumo $4\Delta$.
El equilibrio suma a lo sumo $3\Delta$ en el mismo sentido.
Las tandas de dos permiten encontrar cada número par de puntos.
Así la comparación de las perfectas con la primera parcial requiere a lo sumo $9\Delta$.

En PSMX2, las dos listas tienen la media de grupo correspondiente cuando existen.
Poner las parejas primero hace que la desviación se anule al cambiar de tipo.
En consecuencia alcanza la mayor de las dos amplitudes.
El conjunto de posiciones de corte contiene al anterior al disminuir la cantidad de parejas.
Funciona también si alguna de las listas queda vacía.

### Centros del mismo peso

Una componente alternante con excedente del color de mayor cardinal
siempre es un camino y su intercambio disminuye la suma de cuadrados.
La redistribución conserva cada pareja utilizada y el peso de su centro.
Esto conserva la corrección de la serie por ternas mixtas.

La contracción virtual de los tramos laterales elimina cortes aislados.
Medir el lado derecho desde su extremo exterior transforma el avance de una unidad
en avance cero y viceversa en la palabra completa.
En el interior se contabiliza el número total de pares laterales.
Las contribuciones son iguales por el peso común y no requieren identificar las ternas reales.
Con cinco centros la capacidad es tres, inferior a $5\cdot4/6$ pero suficiente para su piso.
Con seis es cinco.
Desde seis el incremento supera o iguala el de la cota real por parejas.

## Segunda vuelta

El §5 revisado distingue el inicio de la cota real en seis centros.
También precisa que solo se reproduce la cantidad global de ternas internas.
Verifiqué las cuentas de los casos pequeños y leí los controles del §6.

## Control independiente

Escribí y ejecuté el [programa](revision_parejas_y_sueltas_por_medias/revision.py)
antes de consultar el registro o el código del autor.
Usa el equilibrio, las factorizaciones y el numerador de mi
[control de DANX1](revision_duplicaciones_anidadas/revision.py).
El [registro](revision_parejas_y_sueltas_por_medias/revision.log)
se reproduce con Python 3.12 y aserciones activas.

Probé 150 sistemas con vacías y parciales, y 80 que incluían perfectas.
También generé 80 de media común usando subconjuntos simétricos de pesos consecutivos.
En 140 sistemas de centros de peso común utilicé ternas internas de suma nula
módulo el número de centros.
Hubo 311 intercambios de colores.
En los 450 sistemas controlé las ventanas y el numerador completo de las cajas
frente a las incidencias anteriores a los intercambios.
Se obtuvieron 83 900 sitios.
Los controles no intervienen en las pruebas.

~~~sh
python3 -B revision_parejas_y_sueltas_por_medias/revision.py | diff - revision_parejas_y_sueltas_por_medias/revision.log
~~~
