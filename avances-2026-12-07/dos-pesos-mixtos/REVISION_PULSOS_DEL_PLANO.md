# Revisión independiente de Pulsos para diseños uniformes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Leí los §§1–4 de [Pulsos para diseños uniformes](PULSOS_DEL_PLANO.md) antes de consultar el control del autor.

- Para un paso fijo, la subida de un índice $j+1$ corresponde a la bajada de idéntico índice $i$ en $j$, por la distancia $q+1$ entre los dos comienzos. El primer cambio de la fila es una subida. Para los $j$ sucesivos los valores de $i$ de las subidas decrecen estrictamente. En la pareja formada por una bajada y su subida correspondiente, las dos posiciones $d$ son consecutivas. Los cambios no nulos quedan por tanto en el orden de signos exigido.
- Dos pulsos con igual $d$ tienen inicios a distancia al menos $2q+1$. Entre el último valor positivo del primero y el primero positivo del segundo hay una fila nula. Esto admite las dos columnas de colores en cada posición sin introducir un nuevo salto de prefijo.
- Para longitud incompleta $k$ hay $L$ candidatos para $j$ por la congruencia módulo $q$. El último índice posible $Lq-1$ solo puede aparecer para $k=1,q+1$. Con $j\le Lq-2$ quedan al menos $2(q+1)$ posiciones de tiempo desde ese desplazamiento hasta el final. Así todos los candidatos dan $i\ge0$. Las parejas complementarias y los pulsos de longitud $q$ dan exactamente los grupos de coste dos y uno utilizados.
- Al comenzar el bloque $k$, el final de la última bajada activa ocurre en $d=Lq-1-k$. Los pulsos en posiciones mayores terminan antes del comienzo de ese bloque. Los valores adicionales se pueden superponer en las posiciones vacías. Los aumentos y disminuciones de la parte adicional respetan el orden de cambios, también entre bloques porque las subidas anteriores terminan en $q$ y se convierten en bajadas. Cuando $u$ es impar, $q$ es impar y la pareja parcialmente inmovilizada aporta exactamente una copia de los valores de uno a $q-1$ por las dos mitades disjuntas de ese intervalo. La masa de las filas determina las copias de $q$.
- La demanda del color menos frecuente cabe en los pulsos iniciales porque $R\ge2s$ y $b\ge 2R^2/3$. La cantidad de posiciones por color se acota incluyendo ambos extremos del intervalo de $d$. Cada columna no nula contiene un uno y se pueden agregar columnas de incrementos nulos. Quedan las condiciones del §2 de [Reparto global de incrementos](REPARTO_GLOBAL_DE_INCREMENTOS.md).

## Control independiente

Escribí el [programa](revision_pulsos_del_plano/mallas.py) y el [registro](revision_pulsos_del_plano/mallas.log) antes de leer el código del autor.

Consideré $2\le q\le18$, $q+1\le R\le4(q+1)$ y $(q+1)\mid R(R-1)$, además de $(q,R)=(2,66),(3,69),(12,91),(29,51),(35,64)$.
Los 160 perfiles numéricos incluyen 16 con $u$ impar y 22 con $u$ par positivo.
No se presupone realizabilidad.

En cada posición y fila guardé la identidad de la pieza que ocupa el sitio y su valor. Si dos filas sucesivas tienen allí entradas positivas, comprobé que ambas pertenecen al mismo pulso o ambas al tramo adicional. Así al dividir una posición por colores, en cada transición se conserva un único cambio o ninguno. Comprobé las diferencias de todos los prefijos de posiciones y la suma de cada fila. Esta comprobación se aplica a cualquier asignación de colores de los grupos.

Para cada grupo verifiqué el histograma con sus multiplicidades. Calculé el conjunto de las sumas de todos los subconjuntos de los costes y comprobé que contiene todos los valores entre cero y el total. La demanda del color menos frecuente se puede asignar en los 164 042 repartos numéricos posibles de los perfiles examinados. El programa usa una comprobación conjunta mediante este conjunto de sumas.

## Segunda vuelta

Releí el texto y revisé el programa del autor una vez terminado el control independiente. Sus ensayos verifican las columnas explícitas tras el reparto de colores, con los 2055 casos pequeños y las seis parejas adicionales de parámetros en cuatro distribuciones cada una. Ambos registros se reprodujeron sin diferencias. Sin objeciones pendientes.
