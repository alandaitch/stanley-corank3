# Revisión del §4 de Frecuencias de parejas por tipo

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión por otra instancia del modelo, sin intervención humana.

## 1. Dictamen y alcance

Las dos lecturas del §4 de [Frecuencias de parejas por tipo](FRECUENCIAS_POR_TIPO.md) son favorables a FPTX4 y a su restricción sobre el sistema binario estándar.
Usé FPTX2 para los datos con varias clases y
[Parejas por tipos](PAREJAS_DE_PESO_COMUN.md), PPCX3, para los pasos de dos pesos nuevos.
Esta revisión específica toma esos resultados como antecedentes.

## 2. Primera lectura

Para $i<a$ ponga $k=u2^i$.
El producto de los factores anteriores a $2^k+1$ es $2^k-1$ por diferencias de cuadrados.
El máximo común divisor de estos dos impares consecutivos en la lista de impares es uno.
Así todos los factores son coprimos dos a dos.
Cada factor posterior deja residuo dos módulo $2^k+1$ porque su exponente es múltiplo par de $k$.
Esto da $r/(2^k+1)\equiv-2^{a-i}$.
El exponente $k-a+i$ es no negativo, y el desplazamiento de la nota da residuo $-2^k\equiv1$.
Todos los demás factores dividen a ese tamaño.
El último tamaño se obtiene restando de $r+1$.
Tiene el residuo uno precisamente en el factor inicial $2^u-1$.
En consecuencia las congruencias de FPTX2 se cumplen, usando que $r$ es impar.

Las primeras clases contienen al menos el factor $2^u-1\ge3$.
En la última quedan más de $1+r/2^a$ puntos.
El caso $a=u=2$ da los tres tamaños $51,120,85$.

En cada paso $t$ la duplicación de $2^t-1$ puntos alcanza $2^{t+1}-1$.
Toda pareja antigua ya se cubría una vez.
Las exteriores se particionan y cada centro toca una vez a cada punto exterior.
La lista de proyección conservada permite iterar con pesos nuevos independientes.
Contando desde los tres pesos iniciales, se llega a $2j-1$ con dos pesos por paso.
Para cada $a\ge2$ hay un incremento si $t$ es múltiplo de $2^a$ con cociente al menos $a$.
Estas condiciones están anidadas para $t$ fijo.
Al sumar primero en $a$ se obtiene el recuento de la nota.
La suma geométrica principal de los incrementos es $(j-1)/2$.
Hasta $\lfloor\log_2(j-1)\rfloor$ el error por término es a lo sumo $a$.
El resto geométrico es menor que dos.
Esto da el término de error anunciado.

## 3. Control independiente

Escribí y ejecuté el [control](revision_frecuencias_por_tipo_cuatro/revision.py) antes de consultar el programa y el registro del autor.
Generé $r/(2^k+1)$ por bloques binarios periódicos de $k$ ceros y $k$ unos.
La identidad se comprueba multiplicando por $2^k+1$.
Se verificaron los cocientes enteros de todas las frecuencias, los grados de cada clase y la cantidad de parejas por fila en 100 ejemplos.
Los tamaños grandes se verifican aritméticamente, sin construir los grafos.

Conté también por etapas los pesos independientes para $3\le j\le4096$.
Los 4 094 resultados coinciden con la suma.
Por último se comprobaron las 36 y 5 796 coloraciones sobreyectivas con tres etiquetas de los exteriores binarios de cuatro y ocho puntos.
En ninguna son constantes todas las frecuencias entre clases distintas.

El [registro](revision_frecuencias_por_tipo_cuatro/revision.log) se reproduce desde la carpeta de este informe con Python 3.10 o posterior y las aserciones activas.

~~~sh
cd revision_frecuencias_por_tipo_cuatro
python3 -B revision.py | diff - revision.log
~~~

## 4. Segunda lectura y argumento alternativo

Volví a revisar el §4, la generación de tamaños del programa original y su ejemplo de tres clases.
No encontré diferencias.
La condición de que los centros forman un subespacio tras añadir cero se cumple por cierre bajo suma y por el tamaño de la clase de centros.
El argumento de rango por caracteres de la versión revisada es correcto.

También basta considerar una sola forma lineal no nula en el hiperplano $H$.
Sea $e_A$ la cantidad de puntos de una clase exterior $A$, trasladada a $H$, en la mitad cero menos la de la mitad uno.
Para dos clases distintas $A,B$, los pares de puntos de esas clases se agrupan por diferencia $h\ne0$.
Cuando la frecuencia es constante, en cada grupo hay $|A||B|/r$ pares.
Se suman positivamente en $e_Ae_B$ para las diferencias en la mitad cero y negativamente para las demás.
Al excluir el cero hay una diferencia menos en la primera mitad.
Por tanto
$$
                         e_A e_B=-|A||B|/r<0 .
$$
Tres clases distintas producirían tres productos negativos cuyo producto es un cuadrado, imposible.
La prueba concierne a las frecuencias reales de la factorización.
No trata el uso de frecuencias virtuales para el mismo vector $h$.
