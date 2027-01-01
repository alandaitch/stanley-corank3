# Revisión de Intercalar los triples

30 de diciembre de 2026. Revisión independiente por otro agente de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Intercalar los triples](INTERCALAR_LOS_TRIPLES.md).
No encontré objeciones matemáticas a ITR1.
Tomé como datos CT, TC y [Un unitario](UN_UNITARIO_ENTRE_TRIPLES.md).

**Cambio de tablero.**
Para cualquier partición de un rayo, los intervalos enumerados en el §2 son consecutivos.
La masa pendiente baja exactamente en la masa de cada parte.
Al contar también las columnas vacías, la suma de las contribuciones telescópicas da la serie indicada.
La altura no creciente garantiza el cierre inferior.
La desigualdad para las abscisas más alturas garantiza exponentes no negativos en las cajas.
La deducción de CT se mantiene para ese tablero.

**Orden y contacto.**
Cada altura inicial es constante dentro de un grupo porque se descuenta el propio rayo.
Al pasar al grupo siguiente se pierde su masa no ligera.
También se resta el aumento de masa ligera, que es no negativo.
La última altura inicial domina la primera altura ligera por la elección del máximo.
La suma de las partes verticales y la resta sucesiva de perfiles siguen de CT.
La cota transversal protege automáticamente las columnas entre sí en el tramo inicial.
Al pasar al tablero ligero solo requieren protección los rectángulos finales de altura tres.
En cada rectángulo de ese tipo basta la condición del §3 en su fila inferior.
Las partes de tamaño tres contienen al menos dos puntos ligeros.
Determinan transversales distintas porque provienen de rectas distintas y conservan parejas.

**Orden en TC.**
Con una masa impar la fórmula de pérdida no depende de su posición.
La cota de $O$ en TC solo se necesita si falla (3).
Comprobé la excepción del §4 de ITR1 usando TC, §5, para $z=1$.
Con $d_1\ge2$ resulta $B-L\ge2d_1-4\ge0$.
Con $d_1\le1$ se tiene $e\ge42$ y $d_0=0$.
En este caso $V-3U-L=2d_1+e-8>0$ en la notación de TC.
Por ello la impar máxima puede ir primera sin trasponer.

**Reservas.**
Los sitios a proteger están en la altura común de la primera pareja.
Si todas las masas ligeras son uno se usa $3f\le G$.
En esa altura solo los dominós horizontales susceptibles de partirse requieren una reserva nueva.
Cada sitio pide a lo sumo un dominó, y la unión de las dos listas cabe.
El resto de la demostración conserva las edades de TC.

## 2. Control independiente

Escribí y ejecuté el [programa](revision_intercalar_los_triples/prueba.py) antes de leer el control del autor.
El [registro](revision_intercalar_los_triples/prueba.log) incluye 70 geometrías y 852 070 celdas.
Construí el tablero de TC con la primera masa máxima y las reservas requeridas.
Incluí rayos de masa ligera nula y casos de una única masa impar máxima.
También usé rayos de masa ligera uno y puntos de pesos cuatro y cinco.
Comprobé las sumas de abscisa y altura y el histograma completo por distancias efectivas.
En el tablero ligero hubo 887 rectángulos de altura cuatro y 516 de altura tres.
Se protegieron 1043 sitios, 339 mediante reservas de dominós.

Ejecutá desde esta carpeta con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_intercalar_los_triples/prueba.py | diff - revision_intercalar_los_triples/prueba.log
~~~

## 3. Segunda vuelta

Releí el tratamiento de las reservas y el §5 agregado.
Reproduje ambos registros.
El programa del autor comprobó 48 tableros y 2000 sitios reservados.
No quedaron observaciones.
