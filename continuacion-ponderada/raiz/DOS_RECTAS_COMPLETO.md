# Dos rectas y un punto exterior, con cualquier multiplicidad

**Teorema.** Sean $L,T$ dos rectas y $p$ un punto exterior a ambas.
Todos los demás puntos pertenecen a $L\cup T$.
Cada clase paralela tiene un peso entero positivo arbitrario.
El vector $h$ del dual admite un ideal puro.

Las rectas por $p$ emparejan puntos propios de $L$ y $T$ o quedan sin pareja.
Una recta que evita $p$ y tiene tres puntos debe coincidir con $L$ o $T$.
En efecto, dos de sus puntos caen en el mismo lado.
Si falta la intersección $c=L\cap T$, agregamos una formal.
Por cada pareja incompleta creamos un punto formal sobre el lado correspondiente.
Los pares distintos siguen perteneciendo a rectas únicas, completando con parejas ordinarias.
Tratamos primero todos esos puntos con pesos positivos.

Llamemos $b=w_p$. Empezamos con $p,c$ y agregamos las parejas una por vez.
Contamos soportes que generan rango tres en el espacio final.
Por eso la región inicial correspondiente a $p,c$ está vacía.
En cada paso $W$ es la masa total incorporada hasta entonces.

**Invariante.** La proyección $YZ$ del ideal actual cabe en una escalera $E_L$.
Su primera parte es $p$, otra reúne los puntos actuales sobre $L$.
El resto son partes individuales. Los cortes miden $Y$.
Hay una escalera análoga $E_T$ en $XZ$, con cortes midiendo $X$.
Ambas limitan $Z$ a $W-b$ y alcanzan ese extremo en su primer rectángulo.
Para $p,c$, ambas composiciones son $(b,w_c)$ y contienen la proyección vacía.

**Incorporación doble.** Agreguemos dos puntos, de pesos $a$ sobre $L$ y $d$ sobre $T$.
Su recta común contiene $p$. No contiene otro punto antiguo.
Dividimos el espacio por los umbrales $X=a$ e $Y=d$.

- Con ambas coordenadas altas trasladamos el ideal anterior por $(a,d,0)$.
- Si sólo $X$ es baja, ponemos $a$ copias de $E_L$, desplazadas por $d$ en $Y$.
- Si sólo $Y$ es baja, ponemos $d$ copias de $E_T$, desplazadas por $a$ en $X$.
- Si ambas son bajas, permitimos $0\le Z<W-b$.

Clasifiquemos los soportes generadores según toquen cada clase nueva.
Con ninguna clase nueva resulta el núcleo anterior.
Al tocar una sola, la contracción agrupa exactamente los puntos antiguos de su lado.
Al tocar ambas, basta elegir algún punto antiguo fuera de su recta con $p$.
El peso antiguo disponible fuera de esa recta es $W-b$.
Los soportes generadores dan así el polinomio
$$y^{a+d}H_{\rm anterior}+y^d[a]_yH_{E_L}
+y^a[d]_yH_{E_T}+[a]_y[d]_y[W-b]_y.$$
La misma partición de regiones produce exactamente esos cuatro sumandos.
Vale también en el primer paso, donde $H_{\rm anterior}=0$.

Al cruzar un umbral hacia abajo basta la inclusión de la proyección correspondiente.
Ambas paredes caben en el intervalo común sobre $Z$.
La caja inferior tiene anchuras $(a,d,W-b)$.
El primer rectángulo de $E_L$ llega al extremo $W-b$ y tiene anchura $b$.
Su copia prolonga la caja inferior en $Y$.
Entonces todos los maximales provienen de cajas altas o de paredes.
Todos suman $W+a+d-3$ en exponentes. El ideal es puro.

**Restaurar las proyecciones.** Aumentemos en $a$ la parte $L$ de la primera composición.
Insertemos el nuevo punto del otro lado, de peso $d$, inmediatamente después de $p$.
Después de sólo la inserción, cada antiguo corte $u$ reaparece en $u+d$.
Esto incluye $u=b$, usando el corte posterior a la nueva parte.
La posterior ampliación de $L$ aumenta alguna anchura de cada rectángulo.
Por tanto la nueva escalera contiene $E_L$ trasladada en $Y$ por $d$.
Contiene así todas las proyecciones con $Y$ alta, por el invariante previo.
Cuando $Y$ es baja, alcanza $Z\le W-b$ tanto en $E_T$ como en el intervalo común.
El corte $b+d$ cubre toda esa región, con altura $W+a-b$.
El primer grupo sigue siendo $p$. La construcción simétrica conserva $E_T$.
Esto demuestra la inducción para todos los pesos positivos.

Todas las anchuras son sumas de pesos con coeficientes enteros.
La [especialización por pesos cero](EXTENDER_TRES_RECTAS.md) elimina los puntos formales.
El ideal correspondiente realiza la geometría original. $\square$

**Controles.** Esta construcción admite los ejemplos donde fallaban simultáneamente las tres proyecciones anteriores.
El primer programa reconstruye las paredes en cada ronda.
El segundo forma directamente las cajas mediante sumas de sufijos.
[Control iterativo](dos_rectas_todas.py) · [Registro](dos_rectas_todas.log)
· [Control independiente](../local/rev_dos_rectas_todas.py) · [Registro](../local/rev_dos_rectas_todas.log)

## Dos rayos adicionales con puntos privados

Conservemos $p,L,T$. Ahora se permiten más puntos fuera de $L\cup T\cup\{p\}$.
Se ubican sobre dos rectas por $p$, llamadas $R_0,R_1$.
Toda recta larga distinta de $L,T$ pasa por $p$.
También se pueden agregar puntos genéricos al final, con pesos individuales libres.
Bajo estas condiciones, el vector $h$ del dual sigue siendo una O-sucesión pura.

**Prueba.** Completamos formalmente los encuentros ausentes entre los rayos y los lados.
Sean $a_0=R_0\cap L$, $b_0=R_0\cap T$, con $a_0,b_0,c$ distintos.
Si $R_0$ pasa por $c$, lo tratamos aparte más abajo.
Comencemos con $R_0\cup\{c\}$. La recta ponderada $R_0$ da una escalera en $XY$.
Pongamos $a_0$ primero y $b_0$ último, midiendo los cortes en $X$.
Multipliquemos por el intervalo de peso $w_c$ en $Z$.
Es el polinomio de la suma directa. El máximo ancho en $Y$ es $w(R_0)-w_{a_0}$.
En $X$ alcanza $w(R_0)-w_{b_0}$.
Para $E_L$ pongamos $p$ primero y el grupo $\{a_0,c\}$ último.
Su último rectángulo contiene toda la proyección $YZ$.
Análogamente sirve $p$ primero y $\{b_0,c\}$ último para $E_T$.

Procesemos las parejas siguientes como en el teorema, dejando último el rayo $R_1$.
Escribamos $a,d$ para los pesos de sus dos puntos sobre los lados.
Antes de agregar sus privados, preparemos una nueva pared normal a $X$.
Su primer grupo reúne $p$ y la pareja final, con peso $b+a+d$.
Los otros puntos reproducen el viejo orden de $E_L$, refinado en individuales.
Cada antiguo corte $u$ reaparece en $u+a+d$, con altura $W-u$.
Por tanto incluye la proyección con $Y$ alta, anteriormente dominada por el corte $u+d$.
Con $Y$ baja alcanza el primer corte, de altura $W-b$.
Esta pared representa la contracción de un nuevo punto sobre $R_1$.
Agregando un privado se engrosa su primer grupo para el siguiente paso.
Tras terminar, refinar toda la composición admite tantos puntos genéricos como se quiera.

Si un rayo excepcional contiene $c$, lo colocamos primero.
La semilla entonces es solamente esa recta con sus puntos privados, $p$ y $c$.
En rango ambiente tres su ideal inicial es vacío, pues ninguna clase externa está presente.
Las composiciones $E_L,E_T$ para las clases siguientes son individuales, con $p$ primero.
En efecto, sus lados tocan la recta inicial únicamente en $c$.
El primer paso doble sólo exige que su intersección contenga $p$ como grupo común.
La identidad por soportes y el invariante se aplican igual que antes.
Existe a lo sumo un rayo por $p,c$, así $R_1$ admite dos encuentros distintos.
Con un solo rayo excepcional alcanza la semilla correspondiente.
Las especializaciones eliminan todos los auxiliares. $\square$

[Control con dos rayos excepcionales](dos_rayos_privados.py) · [Verificación independiente](../local/rev_dos_rayos_privados.py)
