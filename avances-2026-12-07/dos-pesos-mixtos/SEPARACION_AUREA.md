# Separación superior mediante dos particiones y un intercambio

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ una geometría de rango tres con pesos enteros positivos.
En cada terna colineal, incluidas las de rectas más largas, pida a sus pesos ordenados $x\le y\le z$ que
$$
                              z\ge\lambda y.
$$
Escriba $\lambda_0=1+\sqrt5$ y llame $\lambda_1$ a la raíz en $(3,4)$ de
$$
                   t^3-2t^2-4t-8=0.
$$
Es única por monotonía en ese intervalo y vale aproximadamente $3{,}678574$.

**Teorema candidato a mano.**
Basta $\lambda=\lambda_1$ para que el vector $h$ del dual de la expansión sea una O-sucesión pura.
Se usan los rayos reales y listas puntuales en el orden de los pesos, con cualquier desempate.
Se puede dejar un máximo en un extremo de la fila final.
No se acota el número de puntos ni la longitud de las rectas.

El §5 da un segundo criterio con $\lambda=\lambda_0$, aproximadamente $3{,}236068$.
Tiene una condición adicional sobre filas sucesivas.
Para sistemas de ternas ya se obtuvo la constante tres en [Separación superior](SEPARACION_SUPERIOR.md), §1.
La mejora aquí concierne a rectas de longitud arbitraria.

## 2. Cuándo coordinar dos particiones

Use las filas de [Puente con herencia](PUENTE_CON_HERENCIA.md), §2.
En dos filas sucesivas $A,B$ escriba $g,b$ para los pesos de los centros respectivos y $h$ para el peso que precede a $g$.
En $B$ el rayo que contiene la letra de peso $g$ pesa $g+D$.
Si $D>0$, sus otras letras forman un rayo de $A$ de masa $D$.
Los pesados de $B$ son los rayos de masa mayor que $g+1$.
Se llamarán **otros pesados** los que además no contienen la letra nueva.
En las demás filas se usan las mismas definiciones con su propio centro anterior.
La primera fila, con una sola letra, es ligera.

Un rayo nuevo de masa $H$ que comienza en $s$ solo prohíbe cortes viejos en
$$
                          (s,s+H-g).                                  \tag{1}
$$
Por eso los ligeros se pueden reordenar dentro de un tramo sin cambiar la validez de la llegada.
Por otra parte, un rayo de al menos tres letras con mayor peso $x$ tiene masa restante a lo sumo $2x/\lambda$.
En efecto, en toda lista colineal la suma es a lo sumo el doble de su máximo, por inducción en la longitud.
Con una o dos letras es inmediato.
Con al menos tres, aplique la inducción al resto, cuyo máximo no supera $x/\lambda$.
Se usa $\lambda\ge\lambda_0>3$.

Cuando haya otros pesados en la transición siguiente, mantendremos todos los pesados actuales juntos en un extremo con un máximo en ese extremo, y los ligeros libres en el otro.
Si la fila es ligera toda ella es libre.
En los restantes pasos del primer teorema mantendremos un máximo en un extremo.

**Sin otros pesados.**
Si $B$ es ligera, su orden es libre.
Si solo es pesado el rayo de masa $g+D$, colóquelo en el extremo en que termina un máximo de $A$.
Ese máximo alcanza por lo menos $D$, de modo que (1) se cubre.
En este último caso $b\ge\lambda g$ porque el rayo tiene dos letras o más.
No puede haber otros pesados en la fila que sigue, pues todos sus rayos sin la nueva letra pesan a lo sumo $2g$.

**Con otros pesados y con $A$ pesada o $b\le 2g$.**
Todo otro pesado tiene mayor letra $x>g/2$.
Si $A$ tiene un pesado, su masa es a lo sumo $2g/\lambda$ por la cota para rayos no triviales de $A$.
Así $x\le h<2g/\lambda$.
Si $b\le2g$, directamente $x\le b/\lambda\le2g/\lambda$.
Por tanto un rayo de al menos tres letras en cuestión pesaría a lo sumo
$$
                   (1+2/\lambda)2g/\lambda\le g .
$$
Quedan solo parejas y ambas letras pesan más de $g-2g/\lambda>g/\lambda$.
Son sueltas de $A$.

Aplique el despliegue de [Separación superior](SEPARACION_SUPERIOR.md), §3.
Desde el extremo libre de $A$ se copian las parejas como dos sueltas consecutivas, y en $B$ se colocan juntas desde el mismo extremo, empezando por una de masa máxima entre ellas.
Cada primera suelta cubre (1) porque la segunda pesa a lo sumo $g$.
En el extremo opuesto se coloca $g+D$ en $B$.
Si hace falta, en $A$ ya hay un máximo en ese extremo o, si $A$ es ligera y $D>0$, se reserva allí el rayo de masa $D$.
Los puntos de este rayo no pertenecen a las parejas.
Se obtiene el máximo requerido en uno de los extremos.
Si en la fila siguiente hay otros pesados, entonces $b<2g$, el rayo de masa $g+D$ es trivial y los ligeros quedan libres en el lado opuesto a las parejas.

**Paso restante.**
En adelante $A$ es ligera, $b>2g$ y hay otros pesados en $B$.
No habrá otros pesados en la fila siguiente.
Para este paso se usan las dos particiones.

## 3. Incluir los ligeros en las dos particiones

Mida ahora en unidades de $g/\lambda$.
El margen es $\lambda$.
La clasificación en ligeros y pesados sigue hecha en las unidades enteras originales.
Para un pesado basta cubrir su zona de longitud $H-\lambda$ en las nuevas unidades.

Reserve en el extremo derecho el rayo de la letra nueva en $B$ y, si $D>0$, su parte previa en $A$.
Entre los demás rayos de $B$ aparte las parejas con ambas letras mayores que uno.
Son sueltas en $A$.
Pueden desplegarse al comienzo o justo antes de la reserva derecha, haciendo coincidir exactamente las masas de esos tramos en las dos filas.

En cada otro rayo de $B$, ligero o pesado, separe su letra mayor si pesa más de uno.
Es una suelta en $A$ y la llamaremos ancla, de masa $x$.
En ausencia de ancla use $x=0$.
Como en un rayo de al menos tres letras la segunda no supera $x/\lambda$ cuando hay ancla, todas las letras restantes pesan a lo sumo uno.
Escriba $y=H-x$ para la masa restante.
Los rayos sin resto se pueden copiar al final del tramo, alineados.
Todo pesado tratado aquí tiene ancla porque $H>\lambda>2$.

Quedan dos particiones de las mismas letras.

- Los bloques positivos son los restos no vacíos de los rayos de $B$.
- Los negativos son los rayos completos de $A$ después de retirar la reserva, los despliegues y las anclas.

En ambas particiones cada bloque pesa a lo sumo dos.
En cada bloque de al menos tres letras la suma sin la mayor es a lo sumo $2/\lambda$.
Por [Centros de caminos](CENTROS_DE_CAMINOS.md), §1, con $u=1$ y $v=2/\lambda$, se pueden ordenar e intercalar con todas las sumas parciales en
$$
                       [0,C],\qquad C=2+4/\lambda\le\lambda.          \tag{2}
$$
Al emitir un negativo, ponga su rayo en $A$.
Al emitir un positivo, ponga su rayo completo en $B$ y su ancla, si existe, en $A$.
Si el saldo previo es $e$, la posición inicial del rayo en $B$ supera en $e$ la posición inicial del ancla en $A$.
Para un pesado basta
$$
                          e\ge0,\qquad e+y\le\lambda,                 \tag{3}
$$
pues así la zona (1) queda contenida en el ancla.
Se cumple por (2).
Al terminar el saldo vuelve a cero.
Quedan alineados los tramos anteriores a la reserva derecha.
Se ha probado el paso sin imponer la posición del máximo.

## 4. El intercambio del primer crítico

Tome $\lambda=\lambda_1$.
Si la reserva de la derecha alcanza el máximo de $B$, o una pareja apartada lo alcanza, ya se puede dejar ese máximo en un extremo.
En el segundo caso despliegue la pareja al principio.
De lo contrario fije un máximo $E$ entre los rayos del orden positivo del §3.
Es pesado porque $B$ tiene otros pesados.
Deje las parejas apartadas detrás de toda la lista positiva.
Identifique cada rayo con su masa cuando se use en una cuenta.

**Prefijos.**
Conserve el orden de los negativos.
Antes de cada positivo use el prefijo negativo más largo cuya masa no exceda la suma de los positivos anteriores.
Estos prefijos se anidan.
El saldo $e$ queda no negativo y menor que dos porque el siguiente negativo pesa a lo sumo dos.
Si no queda ningún negativo el saldo es cero por igualdad de los totales y no negatividad.
Así (3) vale para todo pesado con $y\le\lambda-2$.
Los ligeros no tienen condición.
Llame críticos a los pesados con $y>\lambda-2$.

Si no hay crítico anterior a $E$, adelante $E$ al principio junto con su ancla.
Cumple (3) al entrar con saldo cero.
Los rayos que atravesó son ligeros o pesados no críticos.
En las posiciones posteriores las sumas previas de positivos no cambiaron.
El prefijo elegido es por lo menos tan largo como el del §3, así que basta (2).

En otro caso, sea $P$ el primer crítico, anterior a $E$.
Sus letras restantes son al menos dos porque $y_P>\lambda-2>1$.
Por ello
$$
                 x_P\ge \lambda y_P/2>\lambda(\lambda-2)/2 .
$$
Intercambie los rayos $P,E$ en la lista de $B$, distinguiendo dos casos para la lista de anclas de $A$.

- Si $y_E\ge y_P$, intercambie también las anclas.
  La primera de las masas positivas afectadas aumenta en $\delta=y_E-y_P\le4-\lambda$.
- Si $y_E<y_P$, deje las anclas en sus posiciones.
  La primera masa positiva aumenta en $\delta=E-P\ge0$, con
  $$
               \delta\le x_E-x_P\le\lambda(4-\lambda)/2 .
  $$
  Ahora la masa positiva asignada a un rayo es su masa menos la del ancla colocada frente a él.
  La segunda masa afectada es $P-x_E>0$ porque $P$ es pesado y $x_E\le\lambda$.
  Para cubrir (1) solo importa la longitud del hueco viejo, aunque su letra no pertenezca al rayo.

En ambos casos la segunda masa afectada disminuye en $\delta$.
Si se conserva por ahora la intercalación del §3, los saldos aumentan en $\delta$ desde la primera emisión afectada hasta antes de la segunda.
Los otros no cambian.
Ninguno supera
$$
                  C+\lambda(4-\lambda)/2=\lambda,                   \tag{4}
$$
por la ecuación de $\lambda_1$.
Todos siguen siendo no negativos.

Finalmente adelante $E$ con el ancla que tiene ahora hasta el principio del orden positivo.
Su nueva masa positiva cabe en $\lambda$ por (4).
Cruzó solo rayos no críticos y sus anclas no variaron.
Use los prefijos más largos antes descritos.
Después del tramo cruzado, las sumas previas siguen siendo las del orden intercambiado.
Los prefijos más largos no dejan saldo mayor que el de esa intercalación, acotado por (4) incluso al emitir el siguiente positivo.
Así se conserva (3) para todos los pesados.
Complete los negativos restantes al final del tramo.
Las masas totales coinciden y el máximo está al principio.

La primera fila es ligera.
Esto completa la inducción del §2 y la prueba del teorema. $\square$

## 5. Versión sin intercambio

Con $\lambda=\lambda_0$ basta pedir que después de cada paso restante del §2 la fila siguiente, si existe, sea ligera.
La hipótesis se comprueba directamente con los rayos.
En efecto, al terminar el §3 no hace falta un máximo en un extremo si la fila que llega es ligera o ya se terminó.
Al llegar a una fila ligera se recupera libertad total.
Los demás pasos tienen el mismo tratamiento del §2.
Esto demuestra la versión indicada, sin imponer la posición del máximo de la última fila. $\square$

El [control del autor](control_separacion_aurea.py) usa el [programa de los caminos](control_centros_de_caminos.py).
Véanse el [registro](separacion_aurea.log) y la [revisión independiente](REVISION_SEPARACION_AUREA.md).
Las pruebas de ambos criterios son a mano.
