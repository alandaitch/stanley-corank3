# Revisión de Subconjuntos y tramos en secciones impuras

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Leí [Subconjuntos y tramos](SECCIONES_SUBCONJUNTOS.md).
La necesidad parte de la unicidad y de espesores representables en un mismo eje.
La suficiencia local usa las etiquetas de conjuntos, sin requerir unicidad de los pesos.

### Extremos y tramos

En cada tramo los huecos consecutivos se suman sin corrección.
Las esquinas intermedias tienen edad cero.
La unicidad obliga a particionar el conjunto del extremo derecho.
Una parte es el conjunto del extremo izquierdo.
Las demás partes son los huecos.
En consecuencia, cada corte representa exactamente una unión disjunta.
Esto explica la fórmula (1) incluso entre dos esquinas heredadas consecutivas.

El último centro pertenece a la diferencia de conjuntos en cada tramo.
Por tanto cada tramo debe incluir exactamente un hueco especial.
Al retirarlos, los demás huecos particionan el complemento del grupo especial real.
El telescopaje vectorial demuestra que esta condición global sigue de las locales.
El primer hueco tiene que superar la edad anterior.
El último tiene que superar la edad final.
Esas comparaciones garantizan el orden estricto incluso con un único hueco.

Las ventanas de esquinas descartadas solo pueden cubrirse mediante cortes puntuales del propio tramo.
Todo intervalo heredado tiene sus dos extremos estrictamente anteriores o posteriores.
Fuera del tramo, cualquier punto queda incluso fuera de la ventana.

### Componentes

Si la sección previa es pura, las edades seleccionadas son copias del último centro.
Al retirar este centro, cada tramo reúne grupos completos de la segunda partición.
Todo prefijo seleccionado reúne simultáneamente grupos de la primera.
Eso da exactamente la restricción por componentes conexas.
El extremo final de los prefijos anteriores debe excluir al centro previo.
Se lo señalé al autor, que introdujo los $Y_i$ para aclararlo.

### Descenso

Toda comparación entre masas de subconjuntos se conserva débilmente al dividir y redondear hacia abajo.
La descomposición disjunta conserva las igualdades de prefijos, edades y huecos.
En particular, todos los huecos siguen siendo positivos.

Un empate en una coordenada deja dos esquinas comparables.
Cada borrado quita precisamente la edad que coincide con el hueco eliminado.
Las coincidencias dobles dejan una copia.
Ninguna esquina de edad cero puede desaparecer porque un hueco positivo no puede cancelarla.
El borrado mantiene cada ideal plano y, por tanto, las inclusiones.
Toda esquina heredada restante tiene testigo idéntico en la sección anterior.
Una dominación estricta allí también la eliminaría en la nueva.
Esto recupera tanto las ventanas como la condición de herencia.

## Segunda vuelta

Releí el texto corregido y no encontré objeciones pendientes.
Escribí mi [programa independiente](revision_secciones_subconjuntos/control.py) antes de leer el programa del autor.
El [registro propio](revision_secciones_subconjuntos/control.log) usa Python 3.12 con aserciones activas.

~~~sh
python3 -B revision_secciones_subconjuntos/control.py
~~~

Formé los espacios agregando rectas largas sin repetir pares.
Elegí las herencias y construí filas de izquierda a derecha con poda por extremos.
Verifiqué las identidades de conjuntos de cada tramo y la condición de componentes.
Reduje los extremos, conservando únicamente las esquinas no dominadas.
Verifiqué otra vez las condiciones de las filas reducidas.
Además enumeré los monomios de todas las cajas descendidas.
Comparé sus grados contra el vector $h$ calculado directamente desde los independientes del dual.
Para esto conté los subconjuntos cuyo complemento conserva rango tres.

Todos los recuentos sobre tres a cinco puntos coinciden.
Hubo 29 932 certificados levantados y 11 812 con alguna herencia.
Al descender, 8644 certificados perdieron esquinas y se eliminaron 9132 herencias.

Después leí y ejecuté el programa del autor y reproduje su registro.
Revisé a mano también el ejemplo de seis puntos.
Los huecos especiales son tres copias de la etiqueta $4$.
El primer tramo exige el orden $4,0$ y el tercero exige $3,4$.
En el segundo tramo la etiqueta $4$ debe ocupar el lugar central.
Tanto $1,4,2$ como $2,4,1$ cubren la ventana pendiente.
El primero sirve por el prefijo $1$.
El segundo sirve por el prefijo $2,4$ porque $a'_2<a'_1<a'_2+a'_4$.
Así se recuperan las dos opciones anunciadas.
