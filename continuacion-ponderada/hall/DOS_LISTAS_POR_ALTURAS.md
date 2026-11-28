# Rectas intervalares en dos órdenes con pesos independientes

Dividamos las clases de una matroide de rango tres entre dos listas no vacías.
Escribamos A=(a₁,…,aₘ), B=(b₁,…,bₙ), con pesos positivos arbitrarios.
Sean Pᵢ,Qⱼ sus sumas parciales, y W=Pₘ+Qₙ.
Toda recta con más de dos puntos corta cada lista en un intervalo, posiblemente vacío.
Una recta ordinaria que cruza ambas listas también satisface esa condición.

Para el par aᵢ,bⱼ escribamos Lᵢⱼ por su recta.
Definamos
$$ R_{ij}=w((A_{>i}\cup B_{>j})\setminus L_{ij}). $$

**Teorema.** Si R decrece débilmente por filas y columnas, el h-vector dual es puro.
No hay cota fija para las masas ni para los tamaños de las rectas.

**Condición suficiente.** Consideremos una recta L que toca ambas listas.
Supongamos que tras su intervalo de A existe una clase siguiente.
Su peso debe cubrir la masa de L∩B, exceptuando la primera clase de esa intersección.
Pedimos la condición simétrica para la salida de B.
Entonces vale la monotonía del teorema.

**Prueba del criterio suficiente.** Recorramos dos celdas vecinas avanzando de i a i+1.
Si aᵢ₊₁ sigue en Lᵢⱼ, ambas rectas coinciden y R conserva su valor.
En otro caso, ninguna clase posterior de A pertenece a la antigua recta.
Por ello, su corrección sobre la masa total restante sólo cuenta posteriores de B.
Al avanzar, se pierde de la masa total el peso w(aᵢ₊₁).
Éste cubre toda la corrección antigua por hipótesis.
La nueva corrección es no negativa. Así R no aumenta.
Las columnas son simétricas. □

## Certificados de las listas individuales

Eliminemos cada lista en su orden. La fila del centro aᵢ contiene sus clases posteriores.
Las agrupamos por recta con ese centro, manteniendo el orden puntual de los grupos.
Si hay un grupo con varios elementos, necesariamente consiste en un prefijo consecutivo.
En efecto, su recta es un intervalo que contiene el centro y todos esos sucesores.
Sólo un grupo puede tener varios elementos.

Sea c un corte de la fila siguiente, de aᵢ₊₁.
El corte c+w(aᵢ₊₁) sigue en la fila de aᵢ.
Si un grupo lo impidiera, contendría puntos de ambos lados de ese corte.
Como es un prefijo, contendría también aᵢ₊₁.
Por unicidad de rectas, impediría el corte c en la fila siguiente.
Esto contradice la elección de c.

Anidemos las escaleras mediante las [filas de eliminación](../raiz/MARCAS.md).
La fila i tiene altura w(aᵢ), y el total de su composición es Pₘ−Pᵢ.
Un corte c aporta una caja nativa de anchos (Pᵢ,c,Pₘ−Pᵢ−c).
En B remitimos su eje de alturas a la segunda coordenada.
Dejamos siempre el ancho complementario en la tercera coordenada.
El histograma de cada pila es la suma de soportes generadores en su lista.
Esto vale también si una lista tiene rango menor que tres.
Entonces todas sus filas carecen de cortes y su región es vacía.

## Columnas mixtas y cierre

En x≥Pₘ no quedan clases presentes de A.
Incluimos la pila nativa de B trasladada por Pₘ en x.
Simétricamente, en y≥Qₙ incluimos la pila de A trasladada por Qₙ en y.
No hay monomios con ambas coordenadas por encima de esos umbrales.
En x<Pₘ, y<Qₙ tomamos i,j con Pᵢ₋₁≤x<Pᵢ y Qⱼ₋₁≤y<Qⱼ.
La columna sobre x,y admite 0≤z<Rᵢⱼ.

La monotonía da cierre dentro de la zona mixta.
Comprobemos el cruce desde la zona de A, bajando y hasta Qₙ−1.
Supongamos x en la franja i. La pared de su piso tiene masa Pₘ−Pᵢ.
Si la recta aᵢbₙ contiene posteriores de A, forman el primer grupo de la fila.
Su masa g recorta la altura máxima en z hasta Pₘ−Pᵢ−g.
Esto es exactamente Rᵢₙ. Con g=0, la cota resulta inmediata.
El cruce desde B es simétrico. Queda el cierre por divisores.

Los generadores tocando sólo una lista producen el histograma de su pila trasladada.
Para generadores que tocan ambas, fijemos sus primeras clases aᵢ,bⱼ.
Debe aparecer alguna clase posterior fuera de Lᵢⱼ.
Las posteriores de Lᵢⱼ pueden elegirse libremente.
La [identidad por soportes](NUCLEO_COMUN_DE_TRES_BRAZOS.md) produce
$$t^{P_{i-1}+Q_{j-1}}[w(a_i)]_t[w(b_j)]_t[R_{ij}]_t.$$
Son exactamente las columnas de esa celda. La suma recupera el h-vector completo.

Los maximales de las dos pilas trasladadas tienen grado W−3.
Para una celda mixta con altura positiva consideremos su recta L.
Avancemos hasta los extremos derechos I,J de los dos intervalos de L.
Todo ese rectángulo de etiquetas tiene idéntica altura: sólo desaparecen clases de L.
Ya no quedan clases posteriores sobre L al llegar a I,J.
Por tanto Rᵢⱼ=W−Pᵢ−Qⱼ en esa esquina final, usando i=I,j=J.
Su caja tiene anchos Pᵢ,Qⱼ,Rᵢⱼ y grado maximal W−3.
Toda la celda inicial queda dominada allí. Esto demuestra el teorema. □

## Un alcance combinatorio independiente de todos los pesos

Supongamos que las rectas cruzadas con varias clases de B tienen su intervalo de A al final.
Precisamente, cada tal recta contiene la última clase de A.
Supongamos lo simétrico para rectas cruzadas con varias clases de A.
El criterio suficiente vale automáticamente, para cualquier ponderación.
Pueden coexistir ambos haces y rectas largas internas de las dos listas.

## Qué puede fallar

Consideremos los puntos racionales de A, (0,0),(1,0), con pesos 6,5.
Tomemos para B los puntos (2,0),(0,1),(2,2), con pesos 4,2,7.
Su única triple pertenece a la horizontal.
Las alturas R₁₁,R₁₂ son 9 y 12.
Este orden no da un ideal, pues al decrecer y puede perderse pertenencia.
El ejemplo incumple la comparación entre la clase de peso dos y aquella de peso cinco.

Tampoco todo espacio admite estas dos listas.
Por ejemplo, una lista de cuatro puntos en Fano tiene extremos sobre una triple.
Si la triple incluye a ambos extremos, su intervalo debería contener cuatro puntos.
Esto es imposible. Alguna lista contiene cuatro entre los siete puntos.

El [programa](dos_listas_por_alturas.py) reconstruyó 840 espacios que cumplen el criterio.
Seis requirieron usar R directamente. Las rectas alcanzaron masa 53.
Verificó 1.977 rectas mixtas y 40.399.787 monomios. [Registro](dos_listas_por_alturas.log).
