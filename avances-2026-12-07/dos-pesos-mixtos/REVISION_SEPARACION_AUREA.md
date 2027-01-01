# Revisión de Separación superior mediante dos particiones y un intercambio

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura independiente de la aplicación

Revisé [Separación superior mediante dos particiones](SEPARACION_AUREA.md).
Para la existencia del orden de saldos uso el lema del §1 de [Centros de caminos](CENTROS_DE_CAMINOS.md), revisado por separado.
Comprobé sus hipótesis en esta aplicación.

Para $t>3$ el polinomio $t^3-2t^2-4t-8$ crece estrictamente. Tiene signo negativo en $1+\sqrt5$, por la identidad $t^2=2t+4$ en este último punto, y positivo en cuatro.
Así $\lambda_0<\lambda_1<4$.
Para cualquiera de esas constantes se tiene $2+4/\lambda\le\lambda$.

El peso del centro de $A$ es $g$.
La condición de las ternas rige también en cualquier subconjunto de una recta.
Si hay al menos tres letras, el resto tras el máximo $x$ tiene masa a lo sumo $2x/\lambda$ por inducción, pues su mayor letra no supera $x/\lambda$.
De ahí resulta la cota $2x$ para la masa de cualquier rayo.
Una letra mayor que $g/\lambda$ está suelta en $A$, porque una pareja dentro de su rayo formaría con el centro de $A$ una terna que viola la condición.

Si en $B$ hay otros pesados y $A$ es pesada o $b\le 2g$, sus mayores letras cumplen $x\le 2g/\lambda$ por las dos estimaciones del §2. Un rayo de tres letras o más tiene entonces masa total a lo sumo $(2/\lambda+4/\lambda^2)g\le g$. Por tanto solo quedan parejas y cada letra supera $g-2g/\lambda>g/\lambda$. El despliegue utiliza sueltas de $A$, todas ligeras en esa fila. Puede leerse desde el extremo libre porque reflejar todos los cortes conserva las ventanas. En el lado opuesto hay masa suficiente en un solo rayo para recibir $g+D$ si es pesado. Si hay otros pesados en el paso siguiente, $b<2g$ y $D=0$. Esto permite mantener juntos los pesados de $B$ con un máximo exterior.

El máximo extremo se usa también cuando solo es pesado $g+D$. No bastaría dejarlo en la posición interior del rayo de masa $D$, pues las otras masas han cambiado de partición y el prefijo previo no tiene por qué ser una subsuma de las nuevas.

En el paso restante mido en unidades de $g/\lambda$. Después de las reservas, los despliegues y la separación de anclas, las letras restantes aparecen exactamente una vez en cada lado. Todas pesan a lo sumo uno. Una parte de tres o más letras sigue siendo colineal, luego su masa sin el máximo es a lo sumo $2/\lambda$. El argumento incluye los rayos ligeros para conservar la igualdad de las particiones. Se aplica entonces el lema citado con $u=1,v=2/\lambda$.

La hipótesis del §5 para $\lambda_0$ basta para prescindir del intercambio. Si el paso restante llega a una fila sin un máximo exterior, la llegada posterior a una fila ligera no depende de los cortes previos y devuelve libertad total. Si se trata de la última fila no hay paso posterior que probar.

## 2. Verificación del intercambio

Una vez elegido el orden de los negativos basta controlar, antes de cada rayo pesado, la suma $T$ de las masas positivas anteriores. Si $F(T)$ es la mayor masa de un prefijo negativo de masa a lo sumo $T$, el saldo es $e=T-F(T)$. Estos prefijos están anidados. Se obtiene $0\le e<2$, incluido el caso de llegar al total. Por tanto todo pesado con masa residual $y\le\lambda-2$ cumple $e+y\le\lambda$ en cualquier posición. Para los otros pesados sirve el control del orden original si se mantiene $T$ y no crece $y$.

Si hace falta permutar $E$ con el primer crítico $P$, la primera contribución positiva afectada aumenta en $\delta$ y la segunda disminuye en lo mismo. En el caso de conservar las anclas, la segunda pasa a ser $P-x_E>0$. Las anclas siguen siendo sueltas reales de $A$ y las letras de cada rayo real de $B$ siguen juntas. Para la ventana importa el intervalo cubierto en masa, sin exigir coincidencia de las letras a ambos lados.

Como el crítico tiene al menos dos letras fuera del ancla, $x_P\ge\lambda y_P/2$. La segunda cota de $\delta$ del §4 cubre también la primera por $\lambda>2$. Para $\lambda=\lambda_1$ se cumple exactamente
$$
   2+4/\lambda + \lambda(4-\lambda)/2=\lambda.
$$
En el tramo afectado las sumas anteriores crecen en $\delta$ salvo en la primera posición, y las sumas hasta la posición actual crecen en $\delta$ salvo en la última. El prefijo negativo anterior al cambio sigue siendo admisible, de modo que la nueva cota superior es $C+\delta\le\lambda$. La nueva primera masa satisface la misma cota. Al llevarla al principio se entra con saldo cero. Las posiciones que atraviesa tenían solo demandas no críticas y las posteriores ven la misma suma de positivos previos que tras la permutación. Así se justifica el adelanto simultáneo del rayo y su ancla asignada.

## 3. Control propio

Escribí [prueba.py](revision_separacion_aurea/prueba.py) antes de leer el control del autor. El [registro](revision_separacion_aurea/prueba.log) se obtiene ejecutando el programa con Python 3.10 o posterior y aserciones habilitadas.

El programa busca directamente un orden de saldos por subconjuntos de los bloques con signo. Descarta un paso si el nuevo saldo es negativo o supera la capacidad. Todas las comparaciones usan enteros. Para $\lambda_0$ la capacidad es $g$. Para $\lambda_1$ se utiliza $g(\lambda_1/2-1)$ por la ecuación cúbica. Para comparar la cota sobre los restos en bloques de tres o más letras se usa también que $\lambda_1^2$ es la raíz positiva de $r^3-12r^2-16r-64$.

Se ordenan las filas, se comprueban las ventanas entre todos los cortes interiores tras las reordenaciones y se reconstruye el numerador de la serie con denominador $(1-t)^3$ por franjas de cada fila. El contraste independiente parte de los soportes que no generan, separando el vacío, los puntos y, en cada recta, los soportes con al menos dos puntos. Las rectas ordinarias se reconstruyen a partir de las demás.

Se generaron 2400 muestras por criterio, entre cinco y trece puntos.

| Constante | Muestras dentro de las hipótesis | Con alguna recta de al menos cuatro puntos | Pasos con saldos |
|---|---:|---:|---:|
|$\lambda_0$|2399|371|199|
|$\lambda_1$|2400|226|148|

En la primera tanda una muestra quedó fuera por la condición del §5. Todas las restantes admitieron la construcción. Se agregaron tres configuraciones de $\lambda_0$ para comprobar los despliegues consecutivos, el paso con fila anterior pesada y los rayos de varias letras.

## 4. Dos intercambios concretos

Para $\lambda_1$ agregué dos muestras con diez puntos, numerados de cero a nueve. En ambas se usan las rectas largas
$$
 (1,2,7),\quad (3,4,7),\quad(1,4,5,8),\quad(2,3,6,8,9).
$$
Los pesos respectivos son
$$
\begin{aligned}
 &(1000,2060,2200,2400,2650,9760,10000,10000,37000,140000),\\
 &(1000,2140,2270,2500,2500,9300,9600,10000,37000,140000).
\end{aligned}
$$
En el paso de siete a ocho el orden encontrado por búsqueda produce como primer crítico $P$ el rayo de letras $1,4,5$, anterior al máximo $E$ de letras $2,3,6$. Las cuentas se dan aquí en las unidades enteras iniciales.

| Caso | $P$ | $E$ | $y_P$ | $y_E$ | $\delta$ | Movimiento de las anclas |
|---|---:|---:|---:|---:|---:|---|
| Primero |14470|14600|4710|4600|130|Se conservan|
| Segundo |13940|14370|4640|4770|130|Se intercambian|

En ambos casos se prolonga precisamente la recta de $E$ en la última fila, así que el extremo preparado recibe el rayo de masa $37000+E$. El ejemplo verifica los dos procedimientos del §4. No se afirma que todos los órdenes posibles exijan un intercambio.

## 5. Segunda vuelta

Volví a revisar la nota completa y consulté el programa del autor. En el orden positivo se permutan los rayos y, solo cuando deben mantenerse las sueltas en las posiciones de partida, se intercambian las asociaciones entre los rayos y las anclas. Esto reproduce la distinción del §4. Las comparaciones de pesos son exactas también en ese programa.

Reproduje los dos registros. En el del autor se comprueban 2444 pilas del primer modo y 2600 del segundo, más las 900 de la familia con ciclos y caminos. No quedan objeciones.
