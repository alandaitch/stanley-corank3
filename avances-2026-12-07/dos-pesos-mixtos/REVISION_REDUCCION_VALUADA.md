# Revisión del espectro de grados para iniciales valuadas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Reducción valuada](REDUCCION_VALUADA.md).
Comprobé la prueba y preparé un programa independiente antes de leer el del autor.
Las dos instancias pertenecen a la misma familia de modelos.

El argumento de los extremos se aplica a cada prefijo original.
Dividir por los factores de la otra dirección conserva el grado dominante cero en la carta.
La fila uno absorbe todas las fracciones adicionales.
Los coeficientes de las demás filas siguen siendo polinomios con las cotas originales.

En el §2, la fila uno de $M^{-1}$ es el vector $(Y_j/F_j)_j$.
Por (1) también vale $(1/f_i)_i P$.
Multiplicar por $QD$ deja efectivamente una fila de unos.
La recurrencia para $A$ solo divide por cocientes de grado dominante cero.
Los denominadores obtenidos tienen término constante no nulo.
La evaluación en cero es legítima y $C$ es invertible por su diagonal.

Para $i>1$, el lado derecho de $MU=QDC^{-1}$ tiene grado a lo sumo $g_i$ en esa fila.
La entrada no diagonal $U_{ik}$ se anula en cero.
Si no es idénticamente nula, su producto por $f_i$ tiene grado dominante mayor que $g_i$.
Solo puede dominarlo o empatarlo el término con $B_i$.
Si $i=k-1$, ese término tiene grado dominante cero y el empate queda excluido.
Esto inicia la desigualdad estricta.
Los factores de comparación se multiplican por tramos consecutivos.
Así la prueba para $U^{-1}$ conserva la desigualdad estricta en todas las entradas necesarias.
No hace falta acotar las entradas de su primera fila.
La expresión (3) se homogeneiza porque cada sumando tiene grado a lo sumo $s-b$.

El hueco del §3 se comprueba desde ambos extremos de cada ancho.
A la izquierda de la abscisa $s$ el exponente de $z$ alcanza al menos $n-s$.
Por tanto el de $x$ alcanza a lo sumo $s-b$ en grado $n-b$.
Los otros generadores exigen al menos $s$ en $x$.
La forma heredada del tramo, por el factor omitido al comenzar, cae estrictamente dentro del hueco.
Para el grado partido la multiplicación adicional por los factores de la otra dirección conserva el exponente de $x$.
Esto justifica usar el prefijo original aun con índices intercalados.

En la construcción del §4 comprobé por separado las omisiones del factor inicial y de cada factor posterior.
Si $e>0$, la omisión de $A$ pasa a un múltiplo de la omisión de $AB$.
El multiplicador adicional es $B$.
Tiene grado $h$ y el coeficiente previo admitía grado $e-g_k$.
El nuevo límite es por tanto $a-g_k$.
Si $e=0$, se incorpora directamente $f_1$.
La homogeneización también funciona cuando hay empate de los dos primeros grados parciales.
La coprimalidad entre grupos resulta de los líderes en variables distintas.

En el ejemplo, tras retirar 24, tres de los primeros cuatro grados en una parte violarían la regla.
El resto de la separación se obtiene sumando los prefijos.
Para seis grados o menos, cada cola de longitud dos o tres suma a lo sumo el doble de su máximo.
Sirve la cola de menor máximo si ambas tienen al menos dos entradas.
La minimalidad queda justificada.

## 2. Programa propio

Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_reduccion_valuada/control.py
~~~

El [programa](revision_reduccion_valuada/control.py) generó el [registro](revision_reduccion_valuada/control.log).
Representé cada forma en la carta por un diccionario de coeficientes enteros.
En cada grado eliminé el líder de una fila solo si ya estaba utilizado.
Al terminar los líderes son distintos.
Para cada monomio estándar se comprueba si tiene alguna prolongación estándar en el grado siguiente.
Basta una falla para descartar la pureza.
El primer grado afectado por el ideal pierde solo un monomio.
Por eso no puede desaparecer allí una pareja de prolongaciones del grado anterior.

- Se recorrieron las 247 listas de dos o más grados distintos entre 1 y 8.
  Se fijó la dirección del segundo grado por simetría.
  De las listas, 237 admitieron alguno de los 1728 repartos encontrados.
  Se usaron constantes impares positivas, incluso en el último polinomio.
  En todos los casos hubo pureza y los anchos fueron los previstos.
  Hubo 493 construcciones con líder mixto.
- Para $(24,13,12,11,7,4,3)$ apareció un único reparto salvo intercambio de ejes.
  Dio los anchos $(12,13,24,11,7,4,3)$.
- Se usaron 96 listas de formas densas de tres a seis factores de grupo.
  Cada forma se obtuvo multiplicando formas lineales con pendientes positivas distintas.
  Se probaron las valuaciones $11\nu_2$ y $11\nu_3$, tres pesos y dos desempates.
  Los 1152 ensayos dieron iniciales impuras.
  En 999 de ellos los líderes ya descartaban la pureza por el criterio necesario.
  Los demás ilustran que el espectro garantiza existencia para alguna elección de formas.

## 3. Segunda lectura

Propuse añadir la consecuencia para [Dos puntos externos](DOS_PUNTOS_EXTERNOS.md).
Verifiqué la adición y sus hipótesis.
Para $r\ge5$ con grados positivos distintos, $G-g_1>1$ y $G>2r-1$ son automáticas.
Ahora basta $g_1<2g_r$ incluso con valuaciones.

Leí el programa del autor después de concluir el propio.
El autor obtiene los generadores minimales por comparación con las prolongaciones de los pivotes anteriores.
Su prueba de pureza usa los grados de las esquinas consecutivas.
Las 1566 construcciones hasta cinco formas y grado siete cuentan ambas orientaciones.
Sus 1920 ensayos adicionales incluyen 200 iniciales puras.
Reproduje ambos registros sin diferencias.
Los controles son datos y no se usan para las pruebas generales del espectro.
