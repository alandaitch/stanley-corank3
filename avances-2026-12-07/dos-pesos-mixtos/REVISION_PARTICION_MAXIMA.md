# Revisión de Particiones con una caja por maximal y conjuntos generadores

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dictamen y alcance

Otra instancia del mismo modelo revisó [Partición por maximales](PARTICION_MAXIMA.md).
Los errores de ambas instancias podrían coincidir.
El revisor escribió antes [Árboles ternarios](SECCION_ARBOL.md).
La primera vuelta incluyó la lectura matemática y un programa propio.
Terminé ese programa antes de leer el control o registro del autor.

No hallé errores matemáticos en los §§1–7.
Las pruebas candidatas son a mano.
La equivalencia universal concierne a certificados con una caja por maximal.
Sigue abierta la existencia simultánea del reconocimiento y la colocación geométrica.
No se supone que todos los ideales puros admitan esas particiones.

## 2. Subconjuntos y composición del árbol

Cada evaluación sobre $A$ no vacío suma los coeficientes de los superconjuntos de $A$.
Puede invertirse empezando por los conjuntos mayores.
Para cada nodo, la fórmula del §2 es inclusión y exclusión sobre las tres partes omitidas.
No aparece el símbolo del vacío porque $A$ no es vacío.
La fórmula da uno exactamente cuando $A$ toca las tres partes dentro del nodo.
Para un punto el segundo miembro de (1) deja $d_p-(d_p-1)=1$.
Para rango dos deja una recta y para rango tres ninguna.
Esto comprueba ambas direcciones.

También verifiqué la recíproca sin árbol previo.
Cada unión $S_v$ tiene por lo menos tres puntos.
Ninguna parte individual ni recta puede ser $E$ porque la geometría tiene rango tres.
Por tanto se usa $[E]$ en una sola raíz.
El emparejamiento inyecta cada otro símbolo $[S_v]$ en un lugar de hijo.
Cada paso hacia arriba aumenta la cardinalidad.
No quedan ciclos ni componentes sin raíz.
Las partes deben ser no vacías, como se exige.

## 3. Cajas, rigidez y descenso

Para cualquier celda presente, el coeficiente correspondiente de $G$ es cero.
Esto incluye al origen del ideal.
Cada origen de caja distinto de cero exige una contribución positiva de otra caja.
El grado impide que provenga de un sitio.
Por tanto se recupera una relación de padre e hijo.
Puede haber más de una elección.
Dos nodos no pueden elegir el mismo lugar porque compartirían su primera celda.

La cara inmediatamente inferior de una caja con $b_i>0$ está en el ideal.
La caja que cubre su esquina mayor termina exactamente en la coordenada $b_i$.
En ausencia de empates, el último ancestro que avanzó en $i$ es su único sitio posible.
Esto justifica los prefijos ideales y los límites de [Árboles ternarios](SECCION_ARBOL.md), §§3–4.
La identificación de las duraciones por multigrado usa que dos coordenadas quedan fijas en cada término.
Dos expresiones con distintos ejes fijan todavía una coordenada común.
Sin empates deben proceder del mismo sitio y entonces del mismo eje.
Esto determina la partición.

En (3) toda masa de lado aparece también entre las hojas o los pesos.
Cada masa de hoja es suma de dos lados menores.
La inducción recupera la representabilidad aun sin unicidad.
La unicidad permite después identificar las partes, completando cada subconjunto por su complemento.
Así el reconocimiento sigue de la igualdad del numerador.

Revisé especialmente la rigidez para emparejamientos arbitrarios por etiquetas.
La norma impone que toda salida libre sea cero en el sistema homogéneo con entradas libres nulas.
Toda etiqueta de cardinalidad uno en un lado es libre porque las hojas tienen al menos dos puntos.
Un lado emparejado se identifica con una hoja que suma dos lados de menor cardinalidad.
La inducción fuerza que las incógnitas emparejadas también sean cero.
Solo se usa la isometría abstracta del árbol.

Al descender los pesos perturbados, los dos extremos de cada intervalo son masas de subconjuntos.
La celda testigo del §6 expresa simultáneamente la pertenencia a todas las cajas.
Esto conserva la disjunción.
El mapa que toma cada celda a su testigo preserva el orden coordenado.
La preimagen de un ideal sigue siendo ideal.
La positividad de las partes evita que desaparezcan cajas.

## 4. Comprobación alternativa sin empates

El programa comprueba también la siguiente regla para sitios sin empates.
Para una familia vacía se acepta.
En caso contrario busque un sitio $p$ que supere a cada otro en dos coordenadas.
Si falta, rechace.
En cada eje $i$ reúna los sitios $q$ con $q_i>p_i$.
Aplique la regla a cada grupo por separado.

Esta regla equivale a admitir una partición en el caso sin empates.
En efecto, de existir una partición, la raíz del árbol cumple el requisito por los límites recursivos.
Las demás cajas se distribuyen en las tres regiones con una coordenada desde $p_i$.
Las otras dos están estrictamente por debajo de las cotas correspondientes de $p$ en cada celda.
Al restar $p_i$ en el eje $i$ se obtiene una partición del ideal del grupo trasladado.
La traslación conserva las comparaciones entre sitios de ese grupo.
En sentido inverso, las particiones de los tres grupos trasladados se colocan en esas tres regiones disjuntas.
La caja de origen cero y sitio $p$ completa exactamente el ideal.
En efecto, todo divisor que sale de su región cae en esa caja.
Esto prueba la regla por inducción.

## 5. Programa independiente

El [programa](revision_particion_maxima/revisar_particion.py) produjo el [registro](revision_particion_maxima/revisar_particion.log).
Use Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_particion_maxima/revisar_particion.py
~~~

Para cada ideal se generaron las cajas permitidas por la cara inferior.
Se buscaron recubrimientos exactos usando máscaras binarias de celdas.
Se contó cada partición y el número de árboles que puede producir por elección de padres.

| Masa | Máximo de sitios | Ideales | Admiten partición | Particiones | Árboles recuperables |
|---|---:|---:|---:|---:|---:|
| 3 | 6 | 1 | 1 | 1 | 1 |
| 4 | 6 | 7 | 7 | 12 | 12 |
| 5 | 6 | 63 | 63 | 375 | 423 |
| 6 | 6 | 847 | 845 | 16216 | 19330 |
| 7 | 6 | 9948 | 9784 | 231861 | 265845 |
| 6 | 10 | 1023 | 1021 | 51469 | 77338 |

Para los sitios sin empates se comprobaron la unicidad, las duraciones y la regla del §4.
Por ejemplo, con masa siete se encontraron 83 familias sin empates de hasta seis sitios.
De ellas, 69 admitían partición.

Para la parte simbólica se generaron las geometrías por separado.
Se añadieron familias de rectas largas evitando repetir parejas.
Se enumeraron todos los árboles ternarios simbólicos con raíz interna sobre tres a cinco puntos.
Se fijó el orden de las partes por sus puntos mínimos.
Se comprobó el balance contra el reconocimiento de subconjuntos.
También se comprobó la disponibilidad de emplazamientos para los nodos de cada etiqueta.

Para los árboles aceptados se probaron pesos uno y pesos decrecientes desde $s$ hasta uno.
Se usaron sus perturbaciones del §6 de la nota.
Si las cajas perturbadas daban un ideal disjunto, se verificó el descenso.
Se probaron las caras inferiores completas mediante una malla de extremos de intervalos.

| Puntos | Geometrías | Árboles | Con balance | Descensos verificados |
|---|---:|---:|---:|---:|
| 3 | 1 | 1 | 1 | 2 |
| 4 | 5 | 24 | 18 | 34 |
| 5 | 31 | 7750 | 2505 | 2940 |

Los descensos cuentan las dos listas de pesos por separado.
La elección del orden por mínimos solo representa una de las orientaciones posibles de las cajas.
Las cuentas no intervienen en las demostraciones.

## 6. Segunda vuelta

Revisé la incorporación de la recíproca sin árbol previo, la rigidez y las tablas.
Leí después el [programa del autor](control_particion_maxima.py) y repetí su ejecución.
Coincidieron los recuentos para todos los tamaños comunes y el [registro](particion_maxima.log).
La comprobación independiente usó el mismo argumento geométrico sobre las caras inferiores.
Se usaron representaciones distintas de celdas y distintas enumeraciones de geometrías.
No quedaron objeciones pendientes.
