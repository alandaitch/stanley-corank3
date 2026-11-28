# Un sistema regular de ocho excepcionales sobre un fondo unitario

Sea B un conjunto de puntos unitarios de una geometría lineal de rango tres.
Sean A ocho clases exteriores con pesos enteros al menos dos.
Toda recta que toca A tiene a lo sumo tres clases.
Cada punto de A pertenece a tres triples contenidos en A.
El fondo B puede tener rectas de cualquier cardinalidad.

**Teorema.** El vector h del dual es una O-sucesión pura.

## Incidencias entre los ocho puntos

Las tres triples por punto cubren seis de sus siete parejas.
Las parejas descubiertas forman un emparejamiento perfecto.
Una recta con dos puntos de A y uno de B exige una pareja descubierta.
Por tanto, cada arista del emparejamiento puede recibir una unidad adicional.
Dos aristas distintas pueden recibir la misma unidad del fondo.

Ordenemos las ocho clases por peso creciente, resolviendo los empates arbitrariamente.
Sus índices son cero a siete.
Un sistema inicial tiene las triples {i,i+1,i+3} módulo ocho.
Sus puntos reetiquetados dan 840 listas de triples diferentes.
La [enumeración independiente](clasificar_ocho_regular.py) confirma la exhaustividad.
Genera los 105 emparejamientos sobre ocho puntos.
Para cada uno, particiona todas las parejas restantes en triángulos.
La recursión toma una pareja descubierta y prueba cada triángulo que la cubre.
Cada sistema regular aparece, pues cumple precisamente esas restricciones.
Los 840 sistemas resultantes coinciden exactamente con la órbita anterior. [Registro](clasificar_ocho_regular.log)

## El certificado de una fila

Elegimos un orden de inserción para A.
Al incorporar q, formamos su contracción respecto de las clases previas.
Reservamos primero los grupos que contienen alguna clase previa de A.
Al final van los grupos restantes del fondo, de tamaños uno o dos.
Cada grupo inicial lleva sus puntos previos de A.
Sólo uno puede sumar una unidad, procedente de la pareja descubierta de q.
Esta unidad aparece cuando q tiene compañero previo y su arista recibe una unidad.

Así cada corte del prefijo pesa w(S)+ε.
Aquí S es una máscara de puntos previos y ε vale cero o uno.
Incluimos también el extremo del prefijo, llamado costura.
Su masa es H+η, donde H suma todas las masas previas de A.
La cantidad η indica si el prefijo contiene una unidad de B.
A falta de clases previas de A, el prefijo está vacío.
En cada fila podemos ordenar arbitrariamente los grupos del sufijo.

Consideremos dos filas sucesivas.
Entre ambas se añadió p, de peso u.
Exigimos que cada corte anterior del prefijo encuentre otro nuevo en [c,c+u].
Incluimos las costuras entre los cortes candidatos.
La condición es suficiente para los cortes verdaderos, pues sus ventanas excluyen ambos extremos globales.

Sea ahora h≥1 un corte relativo en el sufijo anterior.
Necesitamos cubrir el corte H+η+h después de agregar p.
En el nuevo sufijo consideremos f=h+η−η', con η' su nueva contaminación.
Se cumple f≥0, pues ambas contaminaciones son cero o uno.
Además f≤|B|−η'−1 porque h era un corte propio.
Si f está entre los cortes del nuevo sufijo, obtenemos exactamente el traslado por u.
Si f falta, está dentro de una parte de tamaño dos.
Entonces f−1 es un corte.
Este traslado es u−1 y también resulta admisible.
La posición relativa cero es precisamente la nueva costura.
Cuando no había prefijo anterior, razonar igual con H=η=0.
La primera clase ya se incorporó en el momento de usar la transición.

Para comenzar, el fondo simple de rango tres admite un ideal puro.
Su grado común es |B|−3.
Cada proyección de una caja requiere un corte dentro de dos enteros consecutivos.
Los grupos iniciales tienen tamaño ≤2, luego siempre encontramos ese corte.
Si el fondo tiene rango menor, su ideal de soportes generadores de rango tres está vacío.
La primera inserción que eleva el rango da el producto con la escalera de contracción.
Hasta entonces tampoco existen soportes generadores de rango tres.
Así funciona la inducción también para |B|≤2 y para un fondo colineal.

Cada inclusión de proyecciones admite apilar la nueva contracción u veces.
Se traslada el ideal anterior u unidades sobre el mismo eje.
La recurrencia de [eliminación y contracción](../raiz/MARCAS.md) da el h-vector en cada paso.
Todos los máximos tienen el grado requerido.

## Verificación finita para todos los pesos

Para comparar dos prefijos usamos la descomposición

    w_0=2+t_0,    w_j=w_(j−1)+t_j,    t_j≥0.

Así w(S)+ε≤w(T)+η para todas esas masas equivale a las nueve condiciones

    2|S|+ε ≤ 2|T|+η,
    |S∩{j,…,7}| ≤ |T∩{j,…,7}|,    j=0,…,7.

La misma prueba sirve al sumar u al corte superior anterior.
Su nueva clase p no pertenecía a la máscara anterior.

El [buscador](ocho_regular_fondo.cpp) recorre los 840 sistemas y las 16 contaminaciones.
Para cada paso ensaya las clases aún ausentes.
Para cada clase ensaya todos los órdenes de sus grupos del prefijo.
Descarta una transición cuando algún corte anterior carece de testigo.
Conserva el primer camino completo encontrado para esa firma.
Encontró una pila para cada una de las 13.440 firmas. [Registro](ocho_regular_fondo.log)
Las desigualdades anteriores certifican así simultáneamente todas las ponderaciones enteras. □

El [certificado](ocho_regular_fondo.cert) contiene una línea por firma.
Primero aparecen las ocho máscaras binarias de triples.
Sigue la máscara de vértices pertenecientes a aristas contaminadas.
Cada barra introduce un centro y los prefijos sucesivos de su fila.
Cada número codifica 2·máscara+ε.
Los sitios completos del fondo se regeneran directamente desde las incidencias.

El [control geométrico](ocho_regular_incidencias.py) reconstruyó 180 espacios auténticos.
Incluyeron 357 aristas contaminadas y 2.918 triples con dos unidades.
Verificó cada proyección y cada coeficiente final, totalizando 6.432.394 monomios. [Registro](ocho_regular_incidencias.log)
