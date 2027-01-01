# Revisión independiente de las dos caras en el plano de Fano

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

Dictamen favorable para [Las dos caras en el plano de Fano](CARAS_FANO.md). No consulté el código del autor. El [programa independiente](rev_caras_fano.cpp) reutiliza las funciones del [revisor para las demás bolsas](rev_dos_caras.cpp). Ambos archivos deben estar en el mismo directorio. [Registro](rev_caras_fano.log).

## Ronda 1. Las ventanas

Para el par con cara en $x$ se requiere $x<d_W$ y $E_W(x)\le D-y-1$. Un corte $q$ con $x<q\le D-y-1$ implica lo primero porque nunca supera $d_W$, y lo segundo por minimalidad de $E_W(x)$. La recíproca es inmediata. Así basta controlar puntos extremos, sin suponer que el par sea el bloque inicial o final de una fila.

Con los espesores en $x$, empezar por uno de los pares deja la cara correspondiente. La otra solo necesita controlar la escalera de la última fila. Para un corte $t$ de esta, las coordenadas extremas en $z,y$ son $t-1,D-u-t-1$. Al sustituir se exige $t\le q\le t+u$. Los dos valores extremos están permitidos.

Con espesores en $y$, en una fila de masa $P$ los mayores exponentes de cada proyección se alcanzan simultáneamente con $y=D-P-1$. Para la cara en $x$ basta considerar $x=t_*-1$, dado por el último corte propio. Para la de $z$ se toma $z=P-t_1-1$ a partir del primero. No importa que esos máximos correspondan a puntos distintos porque las dos proyecciones se comprueban por separado. En ambos casos se exige $q\le P$. Cuando una fila no tiene ningún corte propio la condición es vacía.

## Ronda 2. Recorrido independiente

Usé máscaras de subconjuntos. Para cada par $C$ y cada intervalo $[A,B]$ en el orden de dominancia, preparé una tabla que indica cuáles de los 120 órdenes del complemento de $C$ poseen un corte en él. Para las pilas retrocedí desde la última fila, eliminando un centro por paso. En el primer método exigí simultáneamente las ventanas para todos los cortes propios de la última fila usando la misma permutación. Si se cumple, busqué la continuación del borrado hasta un par inicial fijo. En el segundo método mantuve dos conjuntos de órdenes, recortando cada uno por la ventana de su cara en la fila examinada. Los dos conjuntos deben llegar no vacíos al final de los borrados, que se produce con dos puntos. En ambos casos comprobé las comparaciones internas entre filas adyacentes en todas las colas de los pesos ordenados.

Obtuve 30 sistemas de siete ternas y 3150 elecciones. En el primer orden del primer método entraron 3115, al intercambiar los pares otras 16, y con el segundo método las 19 restantes. Este recorrido prueba la existencia de las dos caras para esos datos, sin requerir que las dos palabras de los complementos estén ordenadas entre sí.
