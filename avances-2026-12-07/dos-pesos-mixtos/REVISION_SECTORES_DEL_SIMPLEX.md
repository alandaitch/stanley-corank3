# Revisión independiente de Sectores en un simplex finito

26 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Sectores en un simplex finito](SECTORES_DEL_SIMPLEX.md) en dos vueltas.
La primera versión de mi programa se escribió antes de consultar el programa y el registro del autor.
El recuento del §7 del original se agregó después y se controló también por frecuencias de la última capa.

## 1. Primera lectura

**Centro y regla de los activos.**
Una colisión de imágenes de colores diferentes impondría dos colores al mínimo de los puntos de partida.
Una entrada al cono de una posición de $Y$ desde fuera le daría una preimagen al reducir las dos coordenadas transversales.
Por ello las cantidades de (1) siguen siendo válidas al restringir al simplex.

Verifiqué las dos etiquetas de (2) y el argumento de las parejas opuestas.
Para encontrar centro basta incluso la cuenta de incidencias.
En $Y_L$ hay $L+1$ vértices y por lo menos tres incidencias con coordenadas nulas, una por eje.
Quedan a lo sumo $3L$ incidencias con predecesores existentes, de las cuales $2L$ tienen predecesor en $Y$.
No pueden tener todos los vértices un predecesor fuera de $Y$.

En (3), si en $b-e_i$ gana $k$ con $b_k>0$, el punto $b-e_i-e_k$ no puede ser de color $k$, pues $b-e_i\in Y$.
Tampoco puede ser de color $i$ porque $b-e_k\in Y$.
Queda el color $j$ y bajar por $k$ da la comparación requerida.
En la región de dos activos la etiqueta no depende de la coordenada inactiva.
Cada una de las dos cantidades en diagonales consecutivas no decrece y la suma aumenta en uno.
Se recuperan exactamente los dos tipos de paso.
Con ello se verifican ambas direcciones y los casos de coordenadas nulas.

**Árbol y centros simultáneos.**
Al recorrer un brazo, la regla de la diagonal anterior impide la preimagen por el eje cuyo exceso es positivo.
Para los ejes de exceso nulo se usa la reducción del conjunto de activos.
Así se recupera el árbol con sus mínimos.
Si el mínimo de la componente central recibe una preimagen, todas las entradas en su cono vienen de celdas con el eje ganador inactivo.
En consecuencia están en la caja inicial, donde sí se aplica la comparación de las tres cadenas.
Esto justifica el rectángulo de la corrección sin extender los sectores al ortante.

En el §5 la herencia de una lista se comprueba directamente.
Si un centro prohíbe $i$ en $u$ y $u$ se obtiene desde $v$ aumentando $i$ y bajando los otros ejes, prohíbe también $i$ en $v$.
Los conos de colores distintos que se cortan comparan sus dos centros en los dos ejes correspondientes.
Comparar la tercera coordenada determina cuál centro está en el cono opuesto.
La prueba del lema de listas se conserva, incluyendo la posibilidad de bajar primero y subir después para permanecer en el simplex.

**Inflado y alcance exacto.**
Los terminales del §6 son precisamente $J\setminus G$.
Al bajar desde un máximo desplazado se recupera una línea de su mismo color.
En cada una de esas líneas solo puede ser terminal el último punto de $J$.
Entre dos líneas de colores distintos, una coincidencia en (5) impondría dos etiquetas al mínimo de los terminales.
Por ello la condición de un sucesor del mismo color en cada terminal inferior decide exactamente si se cubren todos los puntos que permiten las cuentas.

Comprobé la distinción entre recibir una firma en $B_{L-1}$ para el primer paso y pedir una en $B_L$ para inflar.
En la familia de separación con umbrales $a,b,c$ y tres centros cíclicos
$$
                   (a+1,b,\mu),\quad(0,b+1,c),\quad(a,0,c+1),
                   \qquad \mu<c,
$$
el vector de segundos máximos del §5 es $(a,b,c)$.
En el caso sin unitarios de [Separación del ortante](SEPARACION_DEL_ORTANTE.md) su grado es $L$.
Los centros son simultáneos para el primer dominio, aunque no para el segundo.
Con uno o más unitarios el grado es $L+1$ y sirven ambos dominios.
La fórmula del §5 da exactamente esa distinción.

## 2. Recuento del original y unicidad desde el complemento

Para contar las elecciones con centro fijo se multiplican los $2^L$ caminos por la cuenta de firmas de la caja.
La palabra de retirada está determinada hasta vaciar la primera cadena y ella sola determina la firma.
Las dos longitudes pendientes son positivas, de donde resulta el factor $x^2/(1-x)^2$.
La elección del eje que se agota y del prefijo arbitrario aporta $3x/(1-3x)$.

En cada brazo las coordenadas transversales son no decrecientes.
Una vez que ambas sean positivas no quedan más centros admisibles por ese brazo.
El conjunto de centros es por ello conexo y el exceso de la primera cuenta es su cantidad de aristas.
Una arista entre centros conserva una coordenada nula.
En cada una de las $3L$ aristas posibles basta fijar el primer paso de un brazo.
Se restan $3L\,2^{L-1}$ pares.
Revisé la identidad racional final y da precisamente la fórmula (6).

**Observación adicional.**
El conjunto $Y$ determina toda la firma.
En cada grado $l\le n$ considere el grafo bipartito de predecesores y sucesores entre $\Delta_l$ y $\Delta_{l+1}\setminus Y$.
Las imágenes de la firma dan un emparejamiento perfecto.
Es el único, incluso frente a posibles emparejamientos sin exigencia de monotonía.

En efecto, después de la arista asignada a $t$ de color $i$, una arista diferente que vuelva al grado inferior lleva a
$$
                          u=t+e_i-e_j,\qquad j\ne i.
$$
La transferencia conserva el color $i$ al bajar primero por $j$ y después subir por $i$.
Por tanto un ciclo alternante conservaría el mismo color y aumentaría estrictamente la coordenada $i$ en cada paso de dos aristas.
Esto es imposible.
Dos emparejamientos perfectos distintos producirían un ciclo alternante.

Para reconstruir la firma basta tomar cualquier posición superior con un único predecesor libre, asignarla y quitar ambos vértices.
Mientras queden parejas hay una posición así.
Fije un color todavía en uso y considere una pareja cuyo punto inferior maximice la coordenada de ese color entre los restantes de su mismo color.
Todo otro predecesor libre tendría el mismo color y mayor coordenada.
Se deduce también que (6) cuenta los conjuntos $Y$ que pueden aparecer.

## 3. Observación adicional sobre una sola capa

La cantidad de restricciones distintas a $\Delta_n$ es
$$
                     T_n=2^n\left(2+\binom{n+2}{2}\right).             \tag{7}
$$
Se cuentan las firmas que conservan el color al transferir una unidad de otro eje al propio.
Todas se extienden a $B_n$.
En efecto, se puede bajar como en [Firmas por filas](FIRMAS_POR_FILAS.md), §4, con el conjunto central vacío.
Cada sucesor de un punto $u$ que tenga color diferente de su eje de subida impone su color en $u$.
No hay dos imposiciones distintas por monotonía de la capa superior.
Si no se impone nada, sirven los tres colores.
Subir luego por el color elegido y bajar por otro eje prueba la monotonía de la capa inferior.

Tome filas a $z$ fijo y $x$ creciente.
Sus colores son $y^a z^c x^b$.
Al aumentar $z$ en uno, $a,b$ no crecen, por las transferencias desde $z$ a los otros ejes.
Si $c>0$, cada longitud positiva $a,b$ disminuye estrictamente.
En efecto, desde el primer punto de color $z$ se puede transferir una unidad de $x$ a $z$ si $a>0$, y desde el último una de $y$ a $z$ si $b>0$.
Estas condiciones bastan porque garantizan todas las transferencias entre filas vecinas.

Ponga $L=n+1$.
Si la primera fila contiene el color $z$, todas las siguientes lo contienen y las dos sucesiones decrecientes desde $a,b$ se eligen independientemente.
Una sucesión iniciada con $u>0$ admite $f(u)=2^{u-1}$ opciones, por elección de los valores positivos intermedios, y $f(0)=1$.
La cantidad con $z$ en la primera fila vale
$$
      A_L=\sum_{a+b<L} f(a)f(b)=2^{L-1}(L+1)/2.
$$
Si la primera fila no contiene ese color, a cada triángulo con una fila menos se le puede anteponer la primera de $2+c$ maneras, donde $c$ cuenta las posiciones de color $z$ de la primera fila del triángulo menor.
Se distribuyen $1+c$ lugares adicionales entre los dos extremos.
La suma de los $c$ sobre los triángulos menores es $\sum_{l=1}^{L-1} A_l$.
En efecto, para $a+b\le L-2$ el peso $L-1-a-b$ cuenta los índices $l\le L-1$ con $a+b<l$.
Por tanto
$$
            T_n=2T_{n-1}+\sum_{l=1}^L A_l
               =2T_{n-1}+L\,2^{L-1}\quad(n\ge1).
$$
Con $T_0=3$ da (7).

## 4. Segunda lectura y comprobación

El [programa independiente](revision_sectores_del_simplex/control.py) produjo este [registro](revision_sectores_del_simplex/control.log).

- Hasta $n=4$ construí todas las firmas de abajo hacia arriba por las reglas de conservación.
  Generé por separado todas las intercalaciones de la caja y todos los caminos según el §1 de la nota.
  Las funciones distintas obtenidas por ambos métodos coinciden.
  Comprobé los árboles, la recuperación del emparejamiento y la conectividad de los centros admisibles.
- Hasta $n=3$ verifiqué la corrección de la componente central para cada conjunto no vacío de marcas y una representación por firma.
- Hasta $n=2$ ensayé todos los subconjuntos de posibles centros, incluido el vacío.
  Para $n=3,4$ ensayé todas las ternas.
  Coincidieron la realizabilidad directa y la prohibición de (4) del original.
- En $n=1,2$ recorrí todos los conjuntos no vacíos de máximos de grado $n$.
  Para cada firma tomé las preimágenes de los puntos del ideal en la imagen.
  Cuando estas formaban un ideal puro de grado $n-1$, comprobé el criterio de terminales para $k=1,3$ sin exigir procedencia geométrica.
  En 3168 consultas hubo 2271 aciertos de inflado.
- Por frecuencias de las últimas capas comprobé tanto (6) del original como el recuento (7) hasta $n=7$.

| $n$ | Firmas de la sola capa | Firmas del simplex |
|---:|---:|---:|
| 0 | 3 | 3 |
| 1 | 10 | 12 |
| 2 | 32 | 60 |
| 3 | 96 | 336 |
| 4 | 272 | 1968 |
| 5 | 736 | 11712 |
| 6 | 1920 | 70080 |
| 7 | 4864 | 420096 |

Revisé el §7 incorporado por el autor y la precisión del dominio en §6, así como el programa original.
Reproduje ambos registros sin diferencias.
No quedan objeciones pendientes.
