# Revisión independiente de Capas del hueco

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé la prueba candidata de [Capas del hueco](CAPAS_DEL_HUECO.md) antes de consultar el programa del autor.

1. Dos filas vecinas que deben subir generan una precedencia determinada por sus valores previos. En valores iguales debe adelantarse la segunda fila. En valores consecutivos debe adelantarse la primera. El grafo subyacente es una unión de caminos, de modo que cualquier cantidad de aumentos hasta el total se consigue sin abandonar los estados.
2. En una etapa superior a $j$, una fila que gasta una copia de $j$ queda completa o lo hace en la última columna de la etapa $j+1$. Esta segunda posibilidad no se repite antes de empezar la etapa $j$. Si durante la etapa $h$ aún faltan copias de $h$ y todos los huecos son menores, ninguna fila de hueco actual $j>0$ pudo gastar antes una copia de ese $j$. Efectivamente, la etapa $j+1$ aún no terminó. Las copias restantes de valores menores que $h$ ya cubrirían toda la masa de los huecos, lo que da la contradicción requerida.
3. En altura dos, cada paso completo reduce la capacidad de alojar doses exactamente en la cantidad colocada. Se llega al último paso con capacidad suficiente por la igualdad de masas y la paridad de cada fila. Una columna no nula contiene un uno por las diferencias entre filas vecinas. Además se reducen todos los huecos positivos al menos una vez por paso. Se obtienen las dos cotas del número de columnas.
4. Para el §2, la primera parte del hueco conserva los lados derechos de las desigualdades binarias hasta $L$ inclusive. Para $t>L$ todas sus alturas son a lo sumo $t$ y la suma de los mínimos vale el coste binario. Esto permite el lema binario con cualquier orden fijo de las cargas.
5. Para el §3, las dos pilas y la cota media se calculan con las columnas de los centros no binarios. Las columnas binarias fijadas solo usan parte de la masa disponible. La cota de cada carga por $n/2$ sigue dando (3). Los incrementos de base cero admiten cualquier reagrupación porque solo se usa su multiconjunto global en la fórmula de las escaleras. La cantidad de apariciones de $j$ es la cantidad de rectas exteriores de tamaño al menos $j+1$, como exige el corolario.

## Programa independiente

Escribí el [control](revision_capas_del_hueco/estados.py) y su [registro](revision_capas_del_hueco/estados.log) antes de consultar el código del autor.

- Hasta siete filas recorrí todos los pares comparables de estados. Para cada par busqué por programación dinámica, sin la regla de capas, la longitud mínima hasta $n-1$ de caminos con cada histograma de entradas de uno a tres. Probé la equivalencia de paridad en 8189 histogramas de altura a lo sumo dos. Las pruebas de existencia con las dos cotas de longitud fueron 2226 de altura uno, 3370 de altura dos y siete de altura tres. En altura cuatro o más, si $u_j$ cuenta los huecos de al menos $j$, la condición (1) con $c_H>0$ requiere $u_2+2u_3+4\le\sum_{j\ge4}u_j$. Alcanzar altura cuatro implica $u_2\ge3$ y $u_3\ge2$ porque el hueco empieza en cero y sube a lo sumo en uno. El lado derecho es a lo sumo seis para $n\le7$. Si no se alcanza altura cuatro la condición también es imposible.
- Hasta cinco filas y hasta tres columnas binarias fijadas de cargas positivas recorrí todas las listas ordenadas que cumplen las desigualdades de prefijos de cargas tras ordenar para la comparación. Para cada estado intermedio admitido por el recorte de §2 busqué un camino de columnas binarias en el orden dado. Se verificaron 1921 listas con sus pares de estados y un total de 2187 elecciones de estado intermedio.
- En doce filas hay un camino de seis columnas para el hueco $0,1,\ldots,11$ y las multiplicidades $(11,10,9,2)$.
- Tomé el plano afín de orden tres sin un punto, con ocho ternas y cuatro parejas. Marqué una terna con un centro y dos de las parejas disjuntas con otro. En las ocho filas, la columna de la terna puede ordenarse como seis ceros, uno y dos. Hay dos estados intermedios posibles tras la columna binaria de carga dos. Ambos admiten camino de cuatro columnas para las multiplicidades libres $(9,7)$.

## Segunda vuelta

El programa del autor ensambla las capas, prueba las columnas binarias por suavizado y verifica directamente la condición de prefijos. Coinciden las 5603 pruebas de histogramas hasta siete filas. Los ensayos adicionales con cargas fijas dan las 449 comprobaciones del §4. Reproduje ambos registros. Sin objeciones pendientes.
