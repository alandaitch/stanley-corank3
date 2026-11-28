# Un lápiz y una transversal con todos los pesos independientes

**Teorema.** Fijemos un punto $p$ y una recta $L$ que no lo contiene.
Toda recta no ordinaria, salvo $L$, pasa por $p$.
El número de rectas y sus longitudes pueden ser arbitrarios.
Todos los puntos pueden tener multiplicidades enteras positivas independientes.
El vector $h$ del dual es una O-sucesión pura.

Para cada recta por $p$ llamaremos rayo al conjunto de sus puntos distintos de $p$.
Usaremos los ejes $X,Y,Z$ de exponentes monomiales.
Una escalera dada por una lista de grupos tiene rectángulos $(c,W-c)$.
Aquí $c$ recorre los cortes internos y $W$ es el peso total presente.

**Dos escaleras.** Escribamos $b=w_p$.
Al comenzar cada rayo mantendremos dos inclusiones para el ideal ya construido.
Su proyección $YZ$ cabe en una escalera $E_X$ para extender $L$.
Su lista comienza con $p$. La parte de $L$ está junta y las demás son individuales.
Los cortes miden la coordenada $Y$. Así su anchura máxima sobre $Z$ es $W-b$.
La proyección $XZ$ cabe en una escalera $E_Y$ de grupos individuales.
Su primer grupo es $p$ y sus cortes miden $X$. También limita $Z$ a $W-b$.

Como semilla tomemos dos puntos temporales sobre $L$ y el punto $p$.
Pongamos el intervalo del peso $b$ en la coordenada $Y$.
La escalera de los dos puntos de $L$ ocupa $XZ$.
El producto realiza el polinomio de la base ponderada.
En $E_X$ hay dos partes, $p$ y $L$. Su rectángulo es $(b,w(L))$.
Contiene la proyección $YZ$ del producto.
Anteponiendo $p$ al orden de $L$, $E_Y$ contiene la escalera sobre $XZ$.
En efecto, cada corte anterior reaparece trasladado por $b$ en $X$, conservando la altura.

**Abrir un rayo.** Sea $v$ su punto sobre $L$, de peso $a$.
Agreguemos primero $v$ como extensión principal de $L$ en la configuración actual.
Todavía no aparece otro punto de su rayo.
Apilamos $a$ copias de $E_X$ y trasladamos el ideal anterior en $X$.
Como siempre, la proyección contenida garantiza cierre y todos los maximales alcanzan el grado requerido.
La [identidad de eliminación y contracción](MARCAS.md) verifica el polinomio.
Engrosar la parte $L$ mantiene el certificado $E_X$ para la próxima extensión de $L$.

En $E_Y$ fusionemos $v$ con el primer grupo $p$.
Esta composición representa ahora la contracción para una extensión principal del rayo $pv$.
Cada corte antiguo aumenta en $a$ y conserva la otra anchura.
Luego sigue cubriendo la proyección trasladada alta.
El primer rectángulo nuevo mide $(b+a,W-b)$.
Cubre la proyección de todos los pisos bajos, porque $E_X$ limitaba $Z$ a $W-b$.

**Alargar ese rayo.** Incorporemos sobre $pv$ un punto $u$ de peso $d$.
Su pared es la actual $E_Y$, con primer grupo todo el rayo junto con $p$.
Este grupo pesa al menos $b$; así $E_Y$ limita $Z$ a $W-b$.
En esta fórmula $W$ siempre significa el peso inmediatamente anterior a incorporar $u$.
Apilamos $d$ pisos en $Y$ y trasladamos el ideal anterior, usando la misma identidad.
Engrosamos el primer grupo de $E_Y$ en $d$, preservando la inclusión.
Para mantener $E_X$, insertemos $u$ como parte individual inmediatamente después de $p$.
Cada corte anterior $c$ de $E_X$ reaparece como $c+d$.
Para $c=b$ usamos el corte posterior a $u$.
Sus rectángulos contienen la proyección antigua trasladada en $Y$.
El rectángulo de corte $b+d$ contiene los pisos nuevos.
Sus anchuras $(b+d,W-b)$ bastan por la cota sobre $Z$.
El primer grupo de $E_X$ continúa siendo $p$.

Podemos repetir este paso para todos los puntos del rayo.
Al terminar, refinamos el primer grupo de $E_Y$ en partes individuales empezando por $p$.
El refinamiento conserva cada corte anterior. Quedan restauradas las dos inclusiones iniciales.

Procesamos así todos los rayos. Un rayo que no corta $L$ recibe un punto formal sobre ella.
Esa incidencia crea solamente las rectas especificadas y nuevos pares ordinarios.
Los dos puntos iniciales sobre $L$ también fueron formales.
Su eliminación se justifica por [la especialización de anchuras integrales](EXTENDER_TRES_RECTAS.md).
En efecto, todas las anchuras fueron sumas de pesos con órdenes fijos.
Queda exactamente la geometría buscada, con sus pesos originales. $\square$

**Controles.** Se completó cada incidencia y se contrastaron todos los grados de ideales pequeños.
También se verificaron proyecciones con pesos de cuatro y cinco cifras.
[Construcción directa](lapiz_transversal.py) · [Registro](lapiz_transversal.log)
· [Revisión independiente](../local/rev_lapiz_transversal.py) · [Registro](../local/rev_lapiz_transversal.log)
