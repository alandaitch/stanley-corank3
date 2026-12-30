# Revisión de Cruces repetidos

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Leí dos veces [Cruces repetidos](CRUCES_REPETIDOS.md), usando [Cruzar las parejas](CRUZAR_LAS_PAREJAS.md) y [Compensar](COMPENSAR_LAS_ESQUINAS.md) con las referencias allí indicadas. Sin objeciones tras la segunda lectura. El enunciado es específico de transversales de masa a lo sumo seis, rayos de solo triples o con un unitario y al menos dos triples, y al menos 86 de estos últimos. No hay prueba general.

* La suma de los histogramas no cambia al permutar las listas de masa $G-1$ entre los triples de los mixtos. Las contribuciones de parejas de triples en rayos distintos se cuentan aparte. La cota sobre los treses residuales persiste porque la cuenta es global. Los dos niveles de la distribución se pueden resolver por orden de mayor a menor $d$. Las listas más costosas caben en las plazas más restringidas y el resto de las no ligeras admite las plazas restantes.
* Si la pareja precisa una columna de cuatro, el posible intercambio entre posiciones se hace antes de insertar. Como $t\ge2$, el primer paso de $D$ sigue disponiendo de una lista ligera. Con $Y=1$ se mantiene el uno que necesita $V$ por la paridad precisada en la segunda lectura. Para la lista modificada del último paso hay al menos un uno y la holgura sobre los treses es al menos cinco posiciones. Caben los treses y los unos permiten completar los restos junto a los doses.
* La abscisa de corte no varía durante las inserciones de $D$. Las tiras $H$ quedan apiladas de abajo arriba en orden inverso y la primera tira $V$ de $R$ está encima, con su borde derecho inmediatamente a la izquierda de la columna adicional. Las posibles marcas en la base de varias tiras $V$ anteriores de puros unos tienen la misma clase módulo tres. Basta desplazar una vez los comienzos para evitarlas.
* En esa columna de $3t+1$ se utiliza una única suelta de la pareja. Revisé la clase de las marcas frente al inicio de los treses ordinarios y frente al fragmento inicial de altura dos de una compensación. El caso sin doses y $Y\equiv1\bmod3$ necesita las filas $210$ en todas las $H$ salvo la última. Su primera posición tiene edad dos, por lo que protege también a la tira de debajo. La última $H$ solo necesita protección lateral en fila cero. Para $Z=0,2$ la transferencia de un tres adicional a la $V$ siguiente nunca toca la primera $V$ de $D$.
* Las reservas en el tablero residual solo se piden en el primer contacto. La primera $V$ de $R$ que modifica sus comienzos en la pareja sin doses conserva sus garantías por la izquierda. Hacia la derecha la protege el cruce. Por tanto no introduce allí un pedido en fila uno de la pareja residual. Las compensaciones posteriores a la primera inserción de cada rayo pueden separar seis pagos dentro de su propia lista. Para las primeras se aplican las economías de los §§4–6 de Cruzar las parejas.

Escribí el [control independiente](revision_cruces_repetidos/prueba.py) antes de consultar el del autor. Comprobé la posibilidad del reparto tras el consumo con sumas de subconjuntos para $86\le G\le122$ en 51 173 combinaciones de lista y modalidad. Verifiqué por la recurrencia de edades los contactos locales en 2538 casos con $1\le Y\le47$ y $2\le t\le10$, incluyendo bordes de $R$ compensados. El total es de 1 600 020 celdas. Son ensayos locales, sin hipótesis de realización simultánea en una geometría.

Desde la carpeta de la nota se reproduce el [registro](revision_cruces_repetidos/prueba.log) con Python 3 y aserciones activas.

~~~sh
python3 -B revision_cruces_repetidos/prueba.py | diff - revision_cruces_repetidos/prueba.log
~~~

Reproduje además el registro del programa de la nota sin diferencias, incluidas las 360 532 celdas de su prueba auxiliar. El razonamiento general de esta nota es a mano.
