# Revisión adicional del cierre de la terna en Duplicaciones anidadas

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé el §6 de [Duplicaciones anidadas](DUPLICACIONES_ANIDADAS.md)
en dos vueltas y no encontré objeciones matemáticas pendientes.
Este informe se limita al cierre de la terna de DANX1.
Preparé mi programa y las comprobaciones sin consultar los programas
ni los registros del autor o del otro revisor.

## Primera vuelta

Al formar el orden alto de $A_1$ se puede empezar con su máximo $q$.
En el orden bajo intercalado queda entonces al final la pareja de masa $q$.
Intercalar otras capas tras la primera mitad no altera este extremo.

### Herencia cuando $q>b$

La última esquina alta tiene anchura $b+L-q<L$ y altura $a+q>a$.
Por tanto $(L,a)$ es una nueva esquina de la sección.
Para los $m-1$ cortes interiores de las listas de parejas,
$0\le F_j-G_j\le4R\le b$ da a la vez las dos desigualdades
que garantizan la inclusión de rectángulos.
El último corte propio de la fila anterior usa la propia esquina $(L,a)$.

Las esquinas nuevas de suma $M$ dan al agregar la losa de grosor $c$
monomios de grado $M+c-3$.
La de suma $M-b$ se prolonga en la losa anterior hasta altura adicional $b$.
De ahí que tampoco ella introduzca un maximal global de grado inferior.

En el numerador de la sección, los cambios de altura internos
entre las esquinas de suma $M$ dan términos negativos en los grados
$M-(G_j-G_{j-1})$ para $1\le j<m$.
En el paso a la última esquina se obtiene $b+L-q+a=M-q$.
La salida da $L=M-(a+b)$.
La entrada da $L+a=M-b$, cancelado por el término positivo de la esquina heredada.
Así se recupera la escalera ordinaria en todos los grados.

### Rotación cuando $q\le b$ y $p>4D_1$

Las desviaciones del prefijo propio de $A_1$ se acotan por $2D_1$ para $F$
y por $q-p$ para $G$.
Las otras capas aportan a la diferencia a lo sumo $4R_1$.
De $p\ge 2l_1\ge8R_1$ y $p>4D_1$ resulta $p\ge2D_1+4R_1$.
Se sigue que $0\le F_j-G_j\le q$.
El corte rotado $q+G_j$ da avance entre cero y $q\le b$.
Para $j=m$ se usa el corte total de las parejas antes del bloque final.

### Subconjunto cuando $q\le b$ y $p\le4D_1$

Al añadir una pareja a la lista de masas de subconjuntos, la separación
entre los dos intervalos de cobertura es a lo sumo $q-p\le2D_1$.
Dentro de cada intervalo sigue valiendo la cota previa de saltos.
El primer salto inicial es $p$, lo que justifica la cota de $4D_1$.
Es posible alcanzar $H+4R_1$ porque la segunda mitad de $A_1$
en $F$ pesa al menos $2s_1l_1$.
La elección mínima que lo alcanza da $4R_1\le e\le4R\le b$.

El inicio y el final del tramo central avanzan ambos $e$.
Entre ellos la desviación del nuevo prefijo respecto al anterior
está entre $-4R_1$ y cero, sumada al adelanto inicial.
Fuera de ese tramo sirven los primeros cortes que alcanzan al anterior
porque los incrementos son a lo sumo $q$, con una salvedad ya tratada en el texto.
Si el nuevo final central ya alcanza a un corte posterior del antiguo,
su adelanto sobre ese corte es como máximo $e$.
Nada requiere que el tramo central sea no vacío.

## Segunda vuelta

Las tres ramas se mantuvieron en la versión final revisada.
La aclaración del §5 permite ajustar la última fila y no afecta las decisiones anteriores.
El §7 separa las verificaciones de pilas completas de los controles adicionales de este informe.

## Control independiente

El [programa](revision_duplicaciones_anidadas_seis/revision.py)
requiere Python 3.10 o posterior y aserciones activas.
Véase el [registro](revision_duplicaciones_anidadas_seis/revision.log).

~~~sh
python3 -B revision_duplicaciones_anidadas_seis/revision.py
~~~

Usé de una a tres capas con $s_1=1,2,3$ y duplicación de tamaños sucesivos.
Para cada capa tomé tres emparejamientos circulares disjuntos con etiquetas permutadas.
La primera transición de las tres filas se verificó comparando directamente los cortes.
En la segunda construí las columnas de las dos secciones por unión de rectángulos.
Verifiqué la inclusión, la pureza de la unión de las dos losas y la serie completa
de la nueva sección comparada con la ordinaria, multiplicando ambas por $1-t$.
Para ello en cada columna $j$ se cancelan los términos de entrada en grado $j$
y solo hay que comparar las frecuencias de $j$ más la altura.

Hubo 1252 casos con 274 878 columnas y 35 576 maximales en las dos losas.
La herencia apareció 295 veces, la rotación 443 y la elección por subconjunto 514.
Se incluyeron 256 casos con $b=q$ y 234 con $p=4D_1$.
Los controles son auxiliares y solo se refieren a esas filas finales.
