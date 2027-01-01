# Revisión independiente de Tres cadenas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Tres cadenas](TRES_CADENAS.md) y sus referencias a [Sectores múltiples](SECTORES_MULTIPLES.md).
El algoritmo recibe los centros ya fijados.
No incluye la búsqueda de esos centros.

Una posición extrema de una caja obliga toda la cara de su color.
Por inducción se obtiene la representación por cadenas.
La extensión por truncamiento permite trabajar en la caja indicada.
Al prohibir la etiqueta de entrada en cada centro, basta examinar sus predecesores.
Una caja sin cara admisible da un testigo distinto por cada eje.
Cada testigo gana estrictamente en su eje.
Recíprocamente esos centros bloquean la esquina formada restando uno a los máximos respectivos.
El argumento conserva las igualdades y sirve también con coordenadas nulas.

La retirada actual por $i$ decide las comparaciones entre $v$ y $v+e_j$.
La retirada siguiente por $i$ decide las que requieren $v-e_i$.
Para $u$ de la cara anterior, la única entrada posible es por $i$.
La etiqueta de $u-e_i$ sigue siendo $i$ precisamente si aún pertenece a la caja.
Si esa caja ya está vacía, ningún predecesor sigue dentro.
Si la letra anterior fue $(i,0)$ no hay predecesor por $i$.
Por eso la última cara se comprueba en su propia transición.
La condición B con etiqueta conserva únicamente los sucesores retirados en la misma cara.
El sucesor por $i$ está excluido por definición de $J$.

## 2. Costo

Propuse dos mejoras durante la primera revisión.
Primero, ordene los ejes usados por recencia de su última retirada.
En $p^i$ solo quedan libres las coordenadas de los ejes más recientes que $i$.
Las demás se leen de $b$, añadiendo uno para la coordenada propia.
Así quedan a lo sumo $0+1+2$ entradas adicionales.
Los ejes ausentes y el orden de los utilizados aportan una constante.
Con la esquina $b$ hay $O(D^6)$ estados.

Segundo, las pruebas en caras admiten sumas prefijas bidimensionales.
Para cada dirección y nivel ponga tablas de las condiciones fijas en cada posición.
Estas incluyen los grados, los centros y la pertenencia a los conjuntos originales.
También incluyen las consultas en posiciones vecinas usadas por A y B.
El número de indicadores es constante.
Para cada patrón booleano de esos indicadores prepare su tabla de sumas prefijas.
Las comparaciones variables solo separan por coordenadas de las dos esquinas.
La igualdad puede requerir una franja individual.
Resultan constantemente muchos rectángulos, cada uno comprobable en tiempo constante.
Esto permite $O(D^6)$ operaciones contando con acceso directo a tablas.
El conteo asume palabras de máquina suficientes para índices y cuentas polinómicas en $D$.

## 3. Control independiente

Preparé el [programa](revision_tres_cadenas/control.py) y el [registro](revision_tres_cadenas/control.log) antes de leer el programa original.
Usé Python 3.12 con aserciones.

**Centros.**
Para cada caja enumeré todas las palabras completas.
Calculé directamente los centros que quedarían fuera de la imagen.
Probé todos los subconjuntos hasta el tamaño indicado.
Comparé la existencia de palabra con la ausencia de máximos estrictos simultáneos.

| Ejes | Límite | Tamaño máximo | Conjuntos | Factibles |
|---:|---:|---:|---:|---:|
| 2 | 2 | 9 | 512 | 104 |
| 3 | 1 | 8 | 256 | 224 |
| 3 | 2 | 4 | 20854 | 18392 |
| 4 | 1 | 16 | 65536 | 61440 |

**Construcción completa.**
Enumeré todos los conjuntos de centros admisibles en grados uno a $d+1$.
Se incluyó el conjunto vacío.
Cada centro aporta masa $D-|\alpha|$.
Se completa la masa con rayos unitarios.
Exigí la disjunción de conos hasta $d+1$.
Ensayé todos los conjuntos no vacíos de caras anteriores exteriores.
No exigí que procedieran de una geometría.

Por cada palabra formé la prescripción $J$ directamente.
Comprobé la pertenencia de los centros al complemento.
Comprobé $J$ por divisores de sus caras en grado $d+1$.
Para el inflado verifiqué la inclusión de las imágenes en los divisores del siguiente conjunto.
En paralelo implementé las transiciones de la nota sobre estados con memoria de caras.
Usé máscaras binarias para probar varios datos simultáneamente.
Comparé los histogramas de máscaras de aceptación de las palabras completas.
Cada máscara distingue los dos requisitos de inserción.
Las dos últimas columnas cuentan datos con alguna palabra válida en cada modalidad.

| $d$ | Datos | Palabras | Estados visitados | Primer paso | Con inflado |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 90 | 187 | 4 | 4 |
| 1 | 163 | 1680 | 1198 | 136 | 124 |
| 2 | 5037 | 34650 | 5053 | 4035 | 3420 |

Los estados incluyen todos los terminales distintos y los prefijos rechazados.
Las transiciones del control propio recorren las posiciones de las caras.
No se usó la aceleración por sumas prefijas.
Ambos métodos dieron los mismos histogramas.

## 4. Segunda lectura

El texto final incorpora las dos mejoras de costo.
Confirmé la suficiencia de los patrones fijos y las comparaciones con los bordes.
Revisé el programa del autor y su muestra de 139 y 156 casos.
En el cubo binario sus cuentas también coinciden con el criterio.
Reproduje ambos registros sin diferencias.

Sin objeciones pendientes.
