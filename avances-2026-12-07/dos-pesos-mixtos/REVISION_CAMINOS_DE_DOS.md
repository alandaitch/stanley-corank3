# Revisión de caminos y ciclos con hasta dos ternas por punto

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. No hay prueba general.
Ningún humano revisó este texto.

Revisé [CDSX1, CDSX2 y CDSX3](CAMINOS_DE_DOS.md).
Tomé como antecedentes [Particiones planas](PARTICIONES_PLANAS.md)
y [Hojas de Pasch](HOJAS_DE_PASCH.md).
Antes había investigado la ordenación de un ciclo con su tercera lista ya fijada.
La prueba revisada usa tres caminos entre los mismos extremos.
Preparé mi propio programa sin consultar código ni registros del autor.

## Primera vuelta

### Caminos y cortes

- Un punto de dos ternas define una arista.
  Dos vértices no pueden compartir dos puntos, pues la pareja determina su recta.
  Cada punto de una sola terna aporta una incidencia terminal.
  La componente cerrada $K_4$ da exactamente las cuatro ternas de Pasch.
  HDPX2 permite usarla como hoja, con sus pesos individuales.
- La sustitución de hojas conserva los dos signos estrictos de cada comparación transversal.
  Pueden cambiar las igualdades dentro del bloque sustituido.
  La reflexión de los índices invierte las concatenaciones de los tres lados.
- Para un camino, las únicas posibles igualdades forzadas dentro de cada paridad
  provienen de intervalos pares con terceros puntos emparejados internamente.
  En un camino inducido esos puntos son distintos.
  Queda incluido el camino de un vértice con dos terminales.
  Cada componente restante conserva al menos un terminal en lugar de una arista retirada.
- Al retirar un puente se obtienen dos lados con un terminal nuevo en cada uno.
  El reemplazo de una hoja identifica el punto del puente una sola vez.
  En un corte de dos aristas sin puentes, cada lado es conexo.
  En el lado elegido sin terminal los dos extremos son distintos.
  Si fueran adyacentes, al retirarlos quedaría un conjunto menor de frontera dos.
  Es no vacío por simplicidad y por el grado tres de los extremos.
  Su complemento contiene ambos extremos, así que sigue siendo un corte admisible.
- El cierre de ese lado es simple.
  Si da $K_4$, insertar $z$ entre $x,y$ permite el orden $x>z>y$.
  Las dos ternas con $z$ se oponen en los órdenes de $a,a'$ y $b,b'$.
  Las otras dos usan los extremos opuestos en las tres listas.
  Así se mantienen las seis incomparabilidades.

### Tres caminos de igual paridad

- Si un ciclo impar no tiene cuerdas, un vértice suyo tiene grado tres.
  La componente exterior correspondiente regresa a otro vértice del ciclo.
  Una sola arista de salida sería un puente.
  Esto da tres caminos internamente disjuntos y dos tienen la misma paridad.
- Una cuerda de un ciclo par mínimo une posiciones de igual paridad.
  Dos no alternadas acortan dos arcos pares disjuntos.
  Para dos alternadas los cuatro arcos tienen longitudes de la misma paridad.
  Cerrando con las dos cuerdas se obtienen dos ciclos pares de longitud total $2r+4$.
  Si $r>2$ uno es menor que $2r$.
  Si $r=2$, las dos cuerdas darían el $K_4$ cerrado.
- Con al menos tres conexiones en una misma componente exterior
  dos coinciden en la paridad de índice más profundidad.
  El camino entre ellas por el árbol tiene la paridad de los dos arcos.
  Sirve también si las dos conexiones llegan al mismo vértice exterior.
  Sin esa componente, la propiedad de corte solo admite un vértice exterior con terminal.
  Contando las incidencias restantes se obtiene el cuadrado con una cuerda.
  Entre los otros dos vértices hay tres caminos de longitud dos.

### Realización de las listas

- Un intervalo par interior de un brazo con terceros puntos emparejados internamente
  tendría como única frontera las dos aristas del tramo.
  El intervalo tiene al menos dos vértices y su complemento contiene ambos extremos.
  No se aplica la excepción de la frontera del único terminal.
  Esto justifica la elección genérica de etiquetas incluso si hay aristas entre brazos.
- Los desplazamientos constantes de signos alternados conservan todas las sumas transversales.
  Para brazos pares cada extremo queda en un hijo distinto.
  Una única terna se separa partiendo antes de su segunda y su tercera entrada.
- Con brazos impares las diferencias relevantes son etiqueta final menos inicial.
  Si hay ambos signos, los bloques separados permiten dos comparaciones opuestas.
  En cada bloque basta exponer la misma lista en dos lados.
  En el orden cíclico de los dos índices, ambos lados leen igual los hijos binarios.
- Si todas las diferencias no nulas tienen el mismo signo,
  invertir todos los brazos conserva las paridades de sus índices.
  Al centrar los extremos largos a ambos lados de cero queda libertad para perturbaciones.
  Sin brazo corto se separan las dos ternas por un corte entre los extremos.
  Con él, el punto común se incluye en el primer bloque junto con ambas entradas negativas.
  Se separan las dos positivas en sendos bloques posteriores.
  La primera terna es interna y la segunda es la única transversal.
  En ambos casos se respeta el orden impuesto en la lista expuesta.

### Restauración de una terna

- En el menor nodo que contiene $b,c$, estos pertenecen a hijos distintos.
  Si el nodo era binario, la nueva hoja no altera el orden anterior.
  Si era ternario, ninguna terna anterior puede contener la pareja $b,c$.
  Una pareja mayor o igual que $(b,c)$ y una menor o igual son comparables y distintas.
  Por la anticadena previa, sus terceras entradas deben estar en el orden estrictamente opuesto.
  Así existe un hueco para la nueva entrada, incluso con alguno de los grupos vacío.
  Insertar allí un punto libre no cambia las comparaciones anteriores.
  El argumento usa hojas individuales y no requiere insertar dentro de una hoja de Pasch.

## Segunda vuelta

La nueva formulación del §5 define las diferencias como etiqueta final menos inicial.
Al invertir el sentido de un brazo impar se preservan las paridades de índices.
Esto invierte todas las diferencias sin alterar las sumas de los vértices internos.
Revisé el alcance de los ensayos auxiliares del §7.
Con potencias de siete, un dígito no nulo domina los anteriores de magnitud hasta dos.
No consulté el programa del autor.
Después del control de los grafos verifiqué también el [ejemplo de Petersen](petersen.json).
No encontré objeciones pendientes a CDSX1, CDSX2 ni CDSX3.

## Control auxiliar independiente

El [programa](revision_caminos_de_dos/revision.py) genera grafos simples etiquetados de cuatro a ocho vértices.
Con tamaño par son cúbicos.
Con tamaño impar solo la raíz tiene grado dos.
Los vecinos de la raíz son los primeros vértices restantes.
Esto fija parte del etiquetado y se conservan repeticiones entre grafos isomorfos.
Se generan 616 grafos.
Se agrega el grafo de Petersen y dos ensayos específicos.

El programa comprueba las fronteras y las condiciones para cerrar los lados mínimos.
En los casos sin reducción, salvo Pasch, enumera cada ciclo par de longitud mínima.
Prueba todos los caminos exteriores simples con la paridad requerida.
En particular exige que exista uno para cada ciclo.
Hay 1450 ciclos ensayados contando los de Petersen.
Un ejemplo separado usa dos copias de $K_4$ con una arista subdividida en cada una.
El programa detecta el puente que une los nuevos vértices.
Otro ejemplo asegura tres brazos largos de longitud impar con diferencias del mismo signo.

Para comprobar las listas, se usan etiquetas de terceros puntos iguales a $12$ por potencias de tres.
En cada brazo se aplica la recurrencia de la nota con etiqueta inicial nula.
Se comprueban los desempates mediante traslaciones enteras.
El programa construye los árboles de los dos hijos que contienen los puntos de los brazos.
Reconstruye sus listas por las concatenaciones de PPLX y verifica cada comparación.
En el tercer hijo fija un orden de los terceros puntos.
El control es local, sin reconstruir los árboles de las componentes exteriores.

| Tipo ensayado | Configuraciones |
|---|---:|
| Longitudes pares | 2517 |
| Impares con diferencias de ambos signos | 2364 |
| Impares con un brazo corto y diferencias no nulas de igual signo | 3084 |
| Impares con tres brazos largos y diferencias de igual signo | 1 |

Para CDSX3 se enumeran los ideales de $3\times3\times3$ por sus alturas.
Se extraen las 980 anticadenas de máximos.
Para cada pareja ausente en las dos primeras posiciones se inserta una nueva tercera entrada.
Se verifican las 5512 anticadenas resultantes.

Para Petersen comprobé las incidencias con la descripción usual de los dos pentágonos.
Los pesos de uno a quince suman 120.
Hay 75 rectas ordinarias y diez ternas.
Se esperan $1-15+75+20=81$ maximales de grado $120-3=117$.
El programa enumera directamente los 211 210 divisores de los 81 maximales del ejemplo.
Calcula también la serie por [Alturas por intervalos](ALTURAS_POR_INTERVALOS.md), §2.
Coinciden los 118 coeficientes de ambas cuentas y los del archivo.
Los ensayos no intervienen en las pruebas a mano.

Reproduzca el [registro](revision_caminos_de_dos/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_caminos_de_dos
python3 -B revision.py ../petersen.json | diff - revision.log
~~~
