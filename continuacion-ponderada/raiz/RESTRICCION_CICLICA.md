# Reducir la Conjetura A a espacios lineales cíclicos

Llamamos cíclico a un espacio lineal sobre un grupo finito $\mathbb Z/v$ invariante por traslaciones.
Un conjunto Sidon tendrá aquí todas sus diferencias dirigidas no nulas distintas.

**Teorema.** Para demostrar la Conjetura A general basta tratar los siguientes espacios cíclicos.
Fuera de un conjunto Sidon todos los pesos son uno.
Dentro del conjunto solamente aparecen múltiplos positivos de un mismo entero $t$.
Podemos imponer $t=1+D$, donde $D$ cuenta los puntos exteriores al conjunto.
Los pesos sobre el conjunto Sidon pueden ordenarse de mayor a menor según su posición entera.

**Incrustación.** Tomemos un espacio cualquiera con $m$ puntos numerados en el orden deseado.
Pongamos $h_i=(2m^2+1)i+i^2$ para $0\le i<m$.
Trabajemos módulo $v=2h_{m-1}+1$ y escribamos $S=\{h_i\}$.
Una diferencia positiva $h_i-h_j$ permite recuperar $i-j$ mediante división entera por $2m^2+1$.
Su residuo vale $(i-j)(i+j)$ y permite recuperar también $i+j$.
Luego determina un único par ordenado.
Módulo $v$ las diferencias negativas están separadas de todas las positivas.
Así $S$ es Sidon.

Para cada recta original de tres puntos o más, traslademos su imagen por todo el grupo.
Si dos rectas trasladadas comparten dos puntos, sus dos pares originales tienen la misma diferencia dirigida.
La propiedad Sidon identifica ambos pares y después ambas traslaciones.
El par original determina una sola recta. Por tanto coinciden las rectas trasladadas.
Completamos todos los pares restantes con rectas ordinarias.
El resultado es un espacio lineal cíclico de rango tres, pues la restricción recupera el original.
En efecto, una recta trasladada que toca $S$ dos veces procede de una traslación nula.
La misma unicidad de diferencias lo garantiza.
El número de puntos ambientes es de orden cúbico en $m$.

**Proyección de una pila.** Vale en cualquier ampliación finita que conserve las incidencias originales.
Demos peso $t a_i$ a cada punto de $S$ y peso uno a los $D$ auxiliares.
Sea $t>D$. Supongamos que existe una pila numérica para esos pesos.
Por ahora conservemos todos sus centros, cortes y grupos.

Para una transición con centro nuevo $p$, cada corte superior $b$ tiene un corte inferior $c$.
Las dos desigualdades dicen $w(b)\le w(c)\le w(b)+w(p)$.
Aquí $p\notin b$. Cada lado es el peso de un subconjunto sin repeticiones.
Escribamos cada peso como $t$ veces su masa original más su cantidad de auxiliares.
La diferencia de las cantidades auxiliares tiene valor absoluto a lo sumo $D$.
Por integridad y $t>D$, las dos comparaciones persisten al suprimir los auxiliares.
El mismo corte $c$ sirve para ambas desigualdades.

En los centros originales suprimimos los grupos vacíos y los cortes duplicados o impropios.
Los grupos restantes son las intersecciones de sus rectas con los puntos originales presentes.
Un corte superior propio viene de un corte anterior a dicha limpieza.
Todo corte inferior que lo cubre también es propio tras la proyección.
En efecto, $0<b<W'$ y $b\le c\le b+a(p)<W'+a(p)=W$ en masas originales.
En los centros auxiliares el ancho vertical proyectado vale cero.
Sus desigualdades implican inclusión entre escaleras, incluso cuando aparecen cortes repetidos.
Suprimimos estos pisos usando transitividad de la inclusión.
Equivalentemente, al encadenar ventanas sus anchos se suman; los centros auxiliares aportan cero.

Paramos en el primer centro original que deja un conjunto colineal.
Ese paso existe, pues el resto terminal de la pila ambiente es colineal.
Mientras hay rango tres, algún punto original queda por retirar.
Se obtiene una pila para el espacio original con sus pesos $a_i$.
Esto demuestra la reducción tomando $t=D+1$. La implicación inversa es inmediata. □

**Alcance.** Una prueba de A para esta familia cíclica daría Stanley en corrango tres.
El teorema cíclico original exige pesos monótonos sobre todo el grupo.
En esta reducción aparecen auxiliares de peso uno entre puntos pesados.
La existencia de pilas para esa situación sigue abierta.
El argumento proyecta desigualdades de pilas; un certificado monomial cualquiera carece de esos cortes.

**Control.** El programa restriccion_ciclica.py verifica incidencias y diferencias.
En Fano proyecta 91 pilas ponderadas y reconstruye sus 17.423 monomios.
