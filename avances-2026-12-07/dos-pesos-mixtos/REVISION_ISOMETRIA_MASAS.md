# Revisión de Isometría de las masas y eliminación de cancelaciones

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dictamen y alcance

Otra instancia del mismo modelo revisó [Isometría de las masas](ISOMETRIA_MASAS.md).
Los errores de ambas instancias podrían coincidir.
La primera vuelta incluyó lectura matemática y control propio.
Terminé el control independiente antes de leer el programa y registro del autor.

No hallé errores matemáticos en los §§1–6.
La prueba candidata de la nota es a mano.
Se usó [Descenso cíclico](DESCENSO_CICLICO.md), §3, para la clasificación inicial de signos.
La eliminación lineal preserva la suma y la norma.
Queda comprobar integridad y órdenes para aplicar el criterio a una geometría dada.

## 2. Revisión a mano

**Signos.**
Para $b=p-d_i(p)e_i$, las coordenadas $j,k$ del sitio son positivas.
El sitio cubre $b-e_j-e_k$.
Si $b_i>0$, otro sitio cubre $b-e_i$ por las desigualdades estrictas.
Los otros dos vecinos están ausentes.
Se obtiene coeficiente $-1$.
Ese exponente determina la pareja de vecinos y por tanto el eje $i$.
Sin empates, basta $b_j$ para determinar el sitio.

Con tres vecinos ausentes, dos sustracciones dobles presentes exigirían dos sitios.
Cada sitio tendría igualdad en las dos coordenadas sustraídas, por las ausencias simples.
Los sitios serían distintos porque cada uno supera la coordenada que no se sustrae.
Tendrían igualdad en una misma coordenada, imposible.
Así quedan justificadas las $3h$ ocurrencias negativas y, evaluando en uno, las $2h+1$ positivas.

**Órdenes y clausura.**
Las desigualdades estrictas establecen un abierto en $2h+1$ variables libres.
El criterio de vecino para un ausente mínimo solo necesita las comparaciones de coordenadas.
Cuando una coordenada es cero, su vecino no se exige.
Las etiquetas lineales quedan fijas.
El escalamiento y la densidad bastan para extender las identidades homogéneas de grados uno y dos.
La norma y la inversa izquierda de $B$ dan la invertibilidad de $A$.

Para extender la identidad del numerador basta conservar la etiqueta de cada mínimo coordenado.
Sobre una cara común, dos sitios que empatan allí dan el mismo mínimo.
Para $t>0$ la función $t^x$ es continua.
Las etiquetas de la fórmula genérica pueden compensarse al llegar a la frontera.
No se requiere que sigan describiendo los ausentes mínimos efectivos.
Todo conjunto de sitios enteros admite una perturbación que conserva sus sumas.
Por ejemplo, agregue $j\varepsilon(1,1,-2)$ al sitio de índice $j$.
Para $\varepsilon>0$ suficientemente pequeño los sitios siguen positivos y no empatan.

**Eliminación.**
Si $C^{\mathsf T}v=v$, la contracción de $U^{\mathsf T}$ anula $R^{\mathsf T}v$.
Esto da compatibilidad para cada columna de $R$.
Si $Cu=u$, la isometría aplicada al vector $(0,u)$ da $G_0u=0$.
Por ello los parámetros libres desaparecen de todas las salidas restantes.
Al sustituir cualquier solución y cancelar las entradas y salidas iguales se preservan ambas identidades.
No hace falta que el bloque $1-C$ sea invertible.

**Geometría.**
Al incorporar un punto sobre $d$ grupos aparecen como máximo $d$ rectas nuevas.
Cada grupo incrementa en uno la suma de $|L|-1$ sobre rectas.
Así $h$ sube $d-1$, y $2(d-1)\ge d$ desde que hay una base.
Al reservar entradas y salidas queda el mismo número de ambas para emparejar.
Con coincidencias se quitan tantas parejas como sea posible por cada masa.
La fila del total no se quita porque toda recta es propia.
La inversa entera por caminos de duraciones permite recuperar sitios enteros desde las salidas.
La igualdad del último coeficiente excluye que dos sitios coincidan.

La identidad matricial del §5 usa las matrices completas.
Después de cancelar filas por igualdad de masas en un peso concreto puede fallar.
Para el uniforme de rango tres y pesos $(1,1,2,2)$ se cancela la recta $01$ contra el punto $2$.
Los sitios $(1,1,4),(3,1,2),(2,2,2)$ dan el perfil.
El control verifica $VJa=Ka$ con las matrices reducidas, pero $VJ\ne K$.
En efecto, al quitar los dos indicadores cambian de manera distinta los productos de Gram.

## 3. El cálculo de siete sitios

Estas cuentas se refieren al orden de sitios y al emparejamiento del §6 de la nota.
Se verificaron por álgebra racional con el programa del §4 de esta revisión.
En el orden creciente de las seis masas canceladas del ejemplo, escriba $\tau$ para la sexta.
Con los pesos simbólicos, las otras cinco son
$$
 \begin{aligned}
 &-a_0+a_1+a_2+a_3+a_4-\tau,\\
 &a_2+a_3+a_4-\tau,\\
 &a_1+a_3+a_4-\tau,\\
 &a_0-a_1-a_3+a_5+\tau,\\
 &a_0-a_2-a_4+a_5+\tau .
 \end{aligned}
$$
El rango de $1-C$ es cinco.
Estas expresiones dan todas las soluciones de las ecuaciones canceladas para $w=Ja$.
El determinante absoluto de $A$ es 250.
Se comprueba $VJ=K$ con $V$ de tamaño $16\times9$.

Para los seis pesos $a_i=256-2^i$, el ejemplo usa $\tau=407$.
Los sitios varían linealmente con $\tau$.
En el orden de la nota, las pendientes son
$$
 (0,1,-1),\ (-1,0,1),\ (1,-1,0),\ (0,-1,1),\ (1,0,-1),\ (-1,1,0),\ (0,0,0).
$$
Al imponer el orden débil del ejemplo en cada coordenada se obtienen estos intervalos.

| Coordenada | Intervalo |
|---|---|
| Primera | $[739/2,485]$ |
| Segunda | $[763/2,488]$ |
| Tercera | $[755/2,487]$ |

Todos los sitios son positivos en la intersección $[763/2,485]$.
Se admiten los 104 enteros de 382 a 485 inclusive.
En todo ese intervalo la tercera coordenada del primer sitio es $742-\tau$.
Está entre 257 y $721/2$.
Supera el peso máximo 255 y no llega al doble del peso mínimo 224.
Por tanto no es representable por los pesos.

Se recupera así una parte de la familia de [Coordenada libre](COORDENADA_LIBRE.md).
El parámetro de esa nota cumple $c=\tau+479$ en este ejemplo.
Aquí se fija el triple de órdenes del §6.
No se excluyen otros órdenes ni otros emparejamientos.

## 4. Programa independiente

El [programa](revision_isometria_masas/revisar_isometria.py) produjo el [registro](revision_isometria_masas/revisar_isometria.log).
Use Python 3.10 o posterior con SymPy 1.14 y aserciones activas.

~~~sh
python3 -B revision_isometria_masas/revisar_isometria.py
~~~

Se calcularon las etiquetas mediante inclusión y exclusión multigraduada sobre intersecciones de cajas.
Se contrastaron los signos con los ausentes mínimos y las duraciones.
Se fijó el primer orden y se retuvo un representante por cada triple de órdenes.
Se usaron todos los representantes disponibles con masa total de tres a nueve.

| Cantidad de sitios | Órdenes representados |
|---|---:|
| 1 | 1 |
| 2 | 3 |
| 3 | 17 |
| 4 | 71 |

Se comprobó la isometría y la conservación de la suma en los 92 casos.
En 89 representantes había cancelaciones numéricas, con 303 parejas en total.
Se eliminaron simultáneamente las parejas elegidas en cada representante.
También se ensayaron 516 emparejamientos algebraicos de dos entradas con sistema singular.
Se eligieron pares de columnas de $U$ cuya diferencia era diferencia de dos unidades de duración.
No se exigieron órdenes ni positividad para esa última prueba.

Se probaron además 2389 conjuntos de uno a cuatro sitios distintos con suma de tres a siete.
En este recorrido se admitieron empates.
Se comparó el límite del numerador multigraduado perturbado con los monomios enumerados directamente.
Se verificaron por separado las coincidencias del uniforme y el caso de siete sitios.
Los recorridos son finitos y no intervienen en la prueba general de la isometría.

## 5. Segunda vuelta

El autor precisó las cancelaciones previas por valor en el §5.
También aclaró el regreso a las matrices completas para la identidad en abiertos.
Revisé esas dos modificaciones y el ejemplo del §6.
Leí después el [programa del autor](control_isometria_masas.py).
Usa el producto de cadenas de coordenadas para hallar los ausentes mínimos.
Sus fórmulas de duraciones y sus comprobaciones matriciales coinciden con la nota.
Repetí su ejecución y obtuve el mismo [registro](isometria_masas.log).
Sin objeciones pendientes.
