# Revisión independiente del relleno del trípode

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Elección del relleno](RELLENO_DEL_TRIPODE.md), §§1 a 5.
El algoritmo recibe los sectores ya fijados.
Se apoya en el [árbol de sectores](TRIPODE_DE_SECTORES.md).

Todo punto de $G$ queda bajo su imagen y pertenece al nuevo ideal.
Un punto de $Y$ bajo una imagen debe dividir a su preimagen.
En efecto, exceder a la preimagen fuerza la coordenada del sector.
Bajar las otras coordenadas conservaría la etiqueta y daría preimagen al punto de $Y$.
Esto demuestra la necesidad de la fórmula del §2.
La prohibición de marcas controla todos sus divisores que tengan preimagen.
Para las imágenes de $G$, el cierre se comprueba bajando una coordenada.
No falta ningún divisor.

El requisito de sucesores para los ausentes anteriores presentes en $J$ equivale a pureza.
Los puntos restantes de grado inferior tienen su propia imagen en $J$.
El requisito reforzado usa que $\psi(v)$ está ausente para cada $v\in J\cap F$.
Si una imagen maximal domina $\psi(v)$, su preimagen domina $v$.
La coordenada del sector de $v$ obliga entonces a conservar la etiqueta.
La recíproca se obtiene siguiendo sucesores del mismo color.
Por la identidad de inflado basta verificar peso dos.

Para los ausentes en la imagen, los dos posibles sucesores tienen máximo común en $Y$.
Si queda grado disponible, sus subárboles se cortan por ese máximo.
En el último grado pueden quedar separados.
Una transferencia entre brazos distintos toca únicamente sus primeros vértices.
Sus marcas quedan decididas antes de recorrer los intervalos.

Para los ausentes en $Y$ con un único sucesor permitido, verifiqué la implicación del §3.
El subárbol del sucesor tiene un vértice menos.
Si queda sin marcas, el vértice omitido es vecino suyo.
Así basta pedir su pertenencia a la misma componente sin marcas.
La condición no requiere comparar componentes ya cerradas entre sí.

Cada costo cuenta posiciones anteriores ausentes respecto de $G$.
Los puntos heredados de $G$ nunca aportan.
La conectividad evita el doble conteo entre componentes.
Al fijar el centro y los primeros vértices, las elecciones restantes proceden por intervalos.
Entre dos marcas consecutivas solo importa su componente y los contadores acumulados.
Los $K-1$ contadores y la elección inicial dan la cota del §5.
Cuando $K=1$, todas las posiciones superiores deben estar marcadas.

## 2. Control propio

Preparé el [programa](revision_relleno_del_tripode/control.py) y el [registro](revision_relleno_del_tripode/control.log) antes de leer el programa original.
Usé Python 3.12 con aserciones.

Para $d\le2$ enumeré las palabras hasta vaciar la caja.
Completé las letras restantes en un orden compatible fijo.
Conservé las etiquetas distintas hasta grado $d+1$, registrando también el centro elegido.
Enumeré todos los conjuntos no vacíos de caras previas y de marcas superiores.
Para $3\le d\le5$ usé 40 palabras por grado con semilla 82.
Elegí seis conjuntos previos no vacíos por palabra y probé todas las marcas no vacías.
Solo se presupone pureza previa.
No se exige procedencia de una geometría.

Para cada elección generé directamente el ideal de los maximales desplazados y las marcas.
Comprobé sus posiciones fuera de $Y$.
Busqué la serie del relleno entre las escaleras de todas las particiones de $D$.
Admití únicamente particiones con dos o más partes.
Con el mismo procedimiento comprobé directamente los perfiles de pesos dos y tres.

Por separado construí el árbol desde las parejas de sucesores.
Calculé los subárboles por dominación y probé su conectividad.
Verifiqué las prohibiciones, los pedidos y los costos de cada componente.
El control recorre todas las opciones, sin fusionar estados de la programación dinámica.
Para cada conjunto de marcas comparé ambas decisiones con la prueba directa.

| $d$ | Palabras conservadas | Pruebas | Ninguno | Solo peso uno | Con inflado | Impuros válidos |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 12 | 36 | 0 | 0 | 36 | 0 |
| 1 | 54 | 2646 | 126 | 795 | 1725 | 408 |
| 2 | 276 | 260820 | 83364 | 73767 | 103689 | 36264 |
| 3 | 40 | 7440 | 3091 | 1378 | 2971 | 1531 |
| 4 | 40 | 15120 | 8294 | 2467 | 4359 | 2646 |
| 5 | 40 | 30480 | 16546 | 4733 | 9201 | 7044 |

La última columna está incluida en las dos categorías de éxito.
En cada caso impuro, algún punto heredado no divide a ninguna marca superior.
No hubo discrepancias.

## 3. Segunda lectura

Verifiqué el §6 y la implementación del autor.
Las elecciones iniciales resuelven los pedidos entre brazos distintos.
El recorrido posterior conserva el perfil y una selección de marcas compatible por estado.
La versión con objetivo limita los contadores según el lado derecho de (5).
La enumeración sin objetivo no necesita esa cota.
Reproduje ambos registros sin diferencias.

Sin objeciones pendientes.
