# Puntos ponderados sobre cualquier cantidad de rectas designadas

Distingamos un fondo $Q$ de puntos con multiplicidad común $b$.
Particionemos los demás puntos en bloques. Cada bloque está contenido en su propia recta designada.
Las rectas designadas son distintas. Cada una contiene solamente puntos del fondo y de su bloque.
Los bloques individuales pueden usar una recta sin otros puntos especiales.
Incluso puede tratarse de una recta ordinaria.
Para puntos enteramente genéricos admitimos bloques individuales con grupo inicial vacío.

**Teorema.** Supongamos que toda recta no designada que toca un bloque cumple una condición.
Debe ser ordinaria o contener exactamente un punto de los bloques y dos del fondo.
Si los pesos de los bloques alcanzan $b$, el dual admite un certificado puro.
Se permiten pesos menores positivos cuando las rectas no designadas que tocan bloques son ordinarias.
Así, con fondo unitario, todos los pesos de los bloques son independientes.
La incidencia interna del fondo es arbitraria. También lo son sus intersecciones con las rectas designadas.
No se limita la cantidad de rectas designadas, puntos por bloque ni valores de peso.

**Orden.** Para cada recta designada, sea $g_i$ la cantidad de puntos del fondo situados en ella.
Ordenemos las rectas por $g_i$ decreciente y recorramos entero cada bloque antes del siguiente.
Dentro de un bloque se permite cualquier orden.
Consideremos el punto actual $q$, de peso $w$.
Sean $S$ la masa de puntos en los bloques terminados y $h$ la masa ya insertada del bloque actual.
La contracción por $q$ admite esta lista de grupos, en dicho orden.

1. Todos los puntos de bloques terminados van como grupos individuales, según su orden de inserción.
2. Colocamos todo lo anterior de la recta actual en un solo grupo, de masa $h+bg_i$.
3. Ponemos los puntos restantes del fondo en sus grupos verdaderos de uno o dos puntos.

Omitimos cualquier grupo vacío. Las incidencias supuestas justifican la lista.
Las masas del segundo tramo pueden crecer sin límite durante un bloque.
Escribamos $N$ para el peso total anterior al punto $q$.

**Comparación dentro del mismo bloque.** Los cortes interiores del prefijo quedan iguales en la fila siguiente.
En su frontera, el corte $S$ también persiste si antes era propio.
Si el grupo central era vacío, esa frontera puede ser el comienzo mismo del tramo final.
Cualquier otro corte vale $c=S+h+bg_i+bt$, con $t\ge0$.
En la fila siguiente, $c+w$ está en la malla del tramo final, después del grupo central.
Como $c<N$, este valor es menor que el extremo total $N+w$.
Cuando hay sólo grupos individuales, $c+w$ es un corte.
Con parejas, puede faltar únicamente si cae en su centro.
Entonces existe el corte anterior $c+w-b$.
Si hiciere falta ese anterior, el grupo central ya contiene al menos $q$.
Por eso dicho corte es propio.
Cuando $w\ge b$, cualquiera de los dos cortes pertenece a $[c,c+w]$.

**Comparación entre bloques.** Al terminar el bloque, la fila siguiente extiende el prefijo anterior.
Las masas de las nuevas clases individuales del prefijo suman $h+w$.
El grupo central nuevo tiene masa $bg_{i+1}$.
Dado un corte previo $c=S+h+bg_i+bt$ después del prefijo, calculamos
$$c+w=S+h+w+b(g_i+t).$$
Está en el tramo siguiente porque $g_{i+1}\le g_i$.
Su valor es menor que el total. Nuevamente sirve $c+w$ o el corte $c+w-b$.
Este último queda después de un prefijo positivo si cae junto a una pareja inicial.
Los cortes del prefijo anterior permanecen.
Esto también cubre bloques con cero puntos del fondo.

**Semilla de rango tres.** Si $Q$ ya tiene rango tres, escribamos $n=|Q|$.
Sea $K$ su mayor recta.
El [teorema del dual simple](../../continuacion-2026-11-27/informe.md) proporciona un certificado de altura hasta $n-K$,
usando anchuras de cajas.
Dilatemos todos los ejes por $b$. Las cajas tienen $Z\le b(n-K)$ y $Y\ge b$.
En la primera fila, el primer grupo designado tiene masa $bg_1\le bK$.
Otros grupos tienen masa $b$ o $2b$.
Toda caja previa exige un corte en $[X,bn-Z]$.
Ambos extremos son múltiplos de $b$. La diferencia es $Y\ge b$.
Si la ventana empieza antes del grupo designado, su extremo superior llega hasta $bg_1$.
Este corte es propio cuando $g_1>0$, pues $Q$ tiene rango tres.
Si $g_1=0$, se trata directamente la malla restante.
Dos sitios consecutivos de esa malla incluyen un corte porque los saltos no superan $2b$.
El extremo total queda fuera de la ventana por $Z\ge b$.
Así la primera escalera contiene la proyección requerida del certificado simple.

**Semilla de rango menor.** Si $Q$ tiene rango inferior a tres, usemos el orden ya establecido.
Tomemos la primera inserción que eleva el rango total a tres.
La restricción previa es colineal y tiene rango dos.
Sus clases son individuales en la contracción del nuevo punto, pues éste sale de esa recta.
Su escalera por cortes puede usar exactamente el orden prescrito.
El prisma de anchura $w$ realiza el producto con esa nueva clase.
Todos los pasos posteriores cuentan con la comparación ya demostrada.

**Conclusión.** Cada fila nueva aporta $w$ pisos de su escalera de contracción.
Encima trasladamos el certificado anterior. Las comparaciones $c'\in[c,c+w]$ garantizan inclusión.
Las cajas máximas alcanzan el mismo grado.
La identidad ponderada de eliminación y contracción da el polinomio pedido. [Pegado](../raiz/MARCAS.md) $\square$

El [control](rectas_privadas.py) construye espacios completos con núcleos de todos los rangos.
Compara cada contracción, cada esquina proyectada y todos los coeficientes. [Registro](rectas_privadas.log)

La [revisión independiente](../hall/rev_bloques_rectas_privadas.py) comprobó 160 espacios y 1.995 inserciones.
Incluyó fondos colineales y clases de pesos inferiores al fondo. [Registro](../hall/rev_bloques_rectas_privadas.log)
