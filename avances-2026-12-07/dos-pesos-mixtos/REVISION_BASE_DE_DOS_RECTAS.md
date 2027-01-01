# Revisión independiente de la base para el exterior de dos rectas

25 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Leí [Base de dos rectas](BASE_DE_DOS_RECTAS.md) y escribí mi control antes de consultar el programa del autor.
La demostración candidata es a mano.

Las $q-1$ rectas por el cruce que subsisten pierden un punto, y las otras $q^2$ pierden dos puntos distintos.
La lista de longitudes sigue contando todas las rectas para $q=3$.
En los cuadrados completos la altura $d$ aparece solo en las columnas sin cortar de la banda inferior.
En cada hueco aparece la lista descendente entera y se repite una sola altura.
El recuento en las demás bandas incluye el período adicional completo para $i=d-1$.
En consecuencia $N_j+N_{d-j}=d^2+2d$ y los triángulos agregan otros $q$ intervalos de altura $j$.
Si $j=d-j$, el factor dos corresponde a los dos lados del mismo corte.

En un contacto dentro de una banda, la columna izquierda tiene algún extremo entre el extremo derecho elegido y una unidad más arriba.
Se usa el borde de la banda cuando se reinicia la lista descendente.
La columna izquierda termina la celda vecina a lo sumo a esa altura.
Así el aumento horizontal de uno compensa el descenso permitido.
En el paso a los triángulos diagonales se alcanza la etiqueta máxima.

La proyección en $xz$ se verifica por el cuadrado completo que contiene al sitio.
Para $xy$ y $yz$ importa la distancia al siguiente múltiplo del tamaño de parte.
Estas distancias son respectivamente $(-u)\bmod q$ y $(-v)\bmod d$ en las coordenadas positivas de la nota.
El hueco inferior repite un corte sin adelantar ninguna caída.
Las primeras columnas superiores descienden exactamente una unidad.
Estas observaciones dan ambas cotas, incluidos los múltiplos donde la distancia requerida es cero.

## 2. Comprobación directa de la serie

Se puede verificar aquí la serie sin recurrir a la construcción general de los abanicos.
Conserve las coordenadas positivas $u,v$ del plano $xz$.
Por monotonía, en la celda $(u,v)$ la altura del ideal en $y$ es exactamente $m-\lambda(u,v)$, con $\lambda$ la etiqueta.
El extremo superior de su intervalo aporta esa altura si es positiva.
Ningún extremo que domine a la celda puede aportar más.
La altura es cero fuera del tablero.

Escriba $[r]=1+t+\cdots+t^{r-1}$ y $T_m=\sum_{a=0}^{m-2}(a+1)t^a$.
Un intervalo vertical de longitud $r$ con extremo superior $(u,v)$ tiene altura del ideal $m-u-v$ a lo largo de las $r$ celdas.
Al multiplicar la serie del ideal por $1-t$, se obtiene
$$
 (1-t)H=T_m-\sum_{\text{intervalos}}t^{m-1-r}[r].
$$
En efecto, los grados iniciales de las celdas del intervalo van de $u+v-r-1$ a $u+v-2$.
Los términos restados suman sus traslaciones por $m-u-v$.
Esto incluye sin cambio las columnas del tablero con altura cero en $y$.

Hasta el grado $m-3$ vale $(1-t)^2T_m\equiv1$.
Para una recta de tamaño $l$ la contribución sustraída después de las dos multiplicaciones restantes es
$$
 (1-t)^2\sum_{r=1}^{l-1}t^{m-1-r}[r]
       =t^{m-l}-l\,t^{m-1}+(l-1)t^m .
$$
Por tanto hasta el grado $m-3$ resulta precisamente $1-d\,t^{m-q}-q^2t^{m-d}$ para el numerador.
No se requiere que el plano sea desarguesiano.

## 3. Control independiente

Ejecute el [programa](revision_base_de_dos_rectas/revisar_base.py) con Python 3.10 o posterior y aserciones.
El [registro](revision_base_de_dos_rectas/revisar_base.log) contiene los valores para $3\le q\le19$.

~~~sh
python3 -B revision_base_de_dos_rectas/revisar_base.py
~~~

Para órdenes primos construí el complemento de la recta del infinito y de una vertical.
Verifiqué los tamaños de las rectas y las incidencias en cada punto.
Para todos los parámetros, sin presuponer que exista un plano, generé los sitios usando residuos de la posición de columna.
Calculé el cierre por divisores sobre $xz$ y verifiqué las tres proyecciones.
Calculé también la serie por complementos de independientes del dual.
Para $r\ge3$ el número de conjuntos generadores de tamaño $r$ es
$$
 \binom mr-d\binom qr-q^2\binom dr
$$
porque cada conjunto no generador de ese tamaño está en una recta única.
Multipliqué cada cuenta por $t^{m-r}(1-t)^{r-3}$ y comparé la suma con el conteo por alturas.
En $q=5$ el ideal tiene 72 máximos y 1000 celdas.
En $q=19$ tiene 6120 máximos y 6296562 celdas.

## 4. Segunda vuelta

Revisé el §6 y el código del autor.
Su control cierra por divisores sobre $xy$ y compara con el numerador truncado.
Reproduje los dos registros.
Coinciden las cifras comunes.
No quedan objeciones matemáticas pendientes.
