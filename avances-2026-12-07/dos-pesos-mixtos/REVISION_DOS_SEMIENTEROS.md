# Revisión del ejemplo con dos semienteros consecutivos

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Resultado de la lectura

Revisé [Dos semienteros](DOS_SEMIENTEROS.md) en dos vueltas. No encontré brechas en la construcción real, las dos operaciones explícitas de redondeo ni el certificado entero alternativo. La exhaustividad del control de 512 posibilidades se limita al redondeo indicado en el §6. No agota los certificados enteros.

Las rectas $L,U$ tienen un único punto común y quedan $7\cdot4=28$ rectas ordinarias. Los destinos pedidos por punto tienen multiplicidades cuatro en los primeros siete puntos de $L$, uno en el común y siete en cada exterior. El número de sitios es $1-12+7+4+28=28$. La cota para relaciones es menor que $10^{30}$. En la comprobación por cifras basta reducir repetidamente módulo $C$ hasta el último coeficiente, incluso si los coeficientes tienen signos distintos. En las expresiones de $2I,2J$, solo $x$ es impar.

## 2. Filas y caminos

Comprobé los aumentos de la tabla. En la referencia el menor margen de cualquier hueco sobre sus edades vecinas vale uno. La recurrencia se escribe $X_l=X_{l-1}+G_l-\delta_l$. Con doce huecos, usando el seis de la nota para cada término, cada prefijo cambia en a lo sumo $144/C$ tras normalizar. En una ordenada se añaden a lo sumo $20/C$ por $M$ y el hueco restante. Esto justifica el margen común de $400/C$ para diferencias. Los ceros se conservan como identidades lineales. La comparación con doce perturbaciones linealmente independientes en el control verifica también esas identidades.

Los pasos de las rectas ordinarias aseguran el rango inferior cuatro para $D$. Ninguna ecuación conserva una entrada sobre $L$ y por eso hay igualdad. Las duraciones con destino exterior consumen los huecos sin punto de $L$. En concreto $H=2J+u+v$, así que tras el paso $u$ quedan $2J+v$, luego $J+v$ y $v$. Para $H+u$ quedan $2J+2u$, $2J+u$, $J+u$ y $u$. Las dos duraciones $p+I$ consumen un hueco $p$ cada una. Contando las otras duraciones sin pasos y la de $u+v$ se completan las multiplicidades indicadas. Los haces conservan juntas las partes de $x$.

## 3. Redondeos

En el primer redondeo, tras el paso $u$ del camino de $H$ los pasos de tamaños $J-t,2t,J-t$ dejan $J+v+t,J+v-t,v$. Para $H+u$ los pasos posteriores a $v,u$ dejan $J+u+t,u+2t,u$. En el otro redondeo las listas de remanentes correspondientes son $J+v+t,v+2t,v$ y $J+u+t,J+u-t,u$. Las nuevas duraciones de las dos esquinas valen $p+I\pm t$ y las siete de la fila anterior conservan longitud $x$. Las dos alturas de las esquinas nacidas en la tercera fila quedan separadas por una unidad. La separación con las otras alturas es estricta por los tamaños de $I,J$.

En el certificado de cuatro filas se conservan las abscisas y aumentan las ordenadas, de modo que ninguna esquina necesita edad positiva. La última parte incorpora la suma de espesores previos. Repetí también la verificación de numeradores de esta alternativa.

## 4. Control independiente

Escribí el [programa](revision_dos_semienteros/prueba.py) antes de ver el del autor. El [registro](revision_dos_semienteros/prueba.log) recoge la referencia, doce perturbaciones y el ejemplo con $C=10^{30}$. El programa usa franjas entre alturas sucesivas y, dentro de cada franja, intervalos entre abscisas sucesivas con su máxima ordenada. Suma el numerador de las cajas disjuntas así obtenidas y lo compara con el matroidal. Reconstruye las duraciones y los huecos desde las proyecciones maximales. Se duplican las coordenadas para trabajar siempre con enteros.

Hay nueve sitios con dos coordenadas impares cada uno. Solo las dos elecciones uniformes de signo entre las $512$ elecciones independientes conservan el numerador. En la segunda vuelta ejecuté este programa y el del autor con Python 3.12.16 y aserciones activas. Se reprodujeron ambos registros.
