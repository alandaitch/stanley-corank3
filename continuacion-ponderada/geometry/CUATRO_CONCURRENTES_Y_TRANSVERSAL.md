# Cuatro concurrentes y una transversal

Sean cinco rectas no ordinarias, cuatro de ellas pasando por un punto $Z$.
La quinta recta evita $Z$.
Los puntos de la geometría tienen pesos positivos arbitrarios.
**Teorema.** El vector $h$ del dual admite un ideal puro.

**Prueba.** Completemos provisionalmente todo cruce ausente entre la transversal y el haz.
Los puntos añadidos son formales.
La especialización ponderada de [CINCO_RECTAS_GENERALES.md](CINCO_RECTAS_GENERALES.md) los eliminará al final.

Denotemos por $A,B$ dos de las cuatro concurrentes.
Reservemos las otras dos como lados $XZ,YZ$ del triángulo.
La transversal es el lado $XY$.
Aquí $X,Y$ son los cruces correspondientes con la transversal.
Los tres vértices son independientes.

El núcleo inicial contiene los puntos de $A,B$ distintos de $Z$.
Fuera de los vértices, las dos rectas residuales son disjuntas.
Denotemos por $a,b$ los pesos de sus respectivos cruces con $XY$.
Los puntos privados de los tres lados y todos los genéricos se agregarán después.
Si una recta residual tiene un solo punto en el núcleo, la rejilla sigue dando sus cajas.
Pueden añadirse temporalmente puntos formales privados para garantizar dos clases propias por recta.
Al final la misma especialización los suprime.

Sea $D$ la suma de pesos en $A\setminus\{Z\}$ y $F$ la correspondiente suma en $B$.
Pongamos $W=D+F$.
Ordenemos $A$ empezando en $a$ y ordenemos $B$ empezando en $b$.
Con sus prefijos $x_i,y_j$, la rejilla residual tiene cajas
$$(x_i,y_j,W-x_i-y_j).$$
Las cajas con altura cero se descartan.
La [demostración de la rejilla](../raiz/REJILLA_DOS_RECTAS.md) verifica su polinomio puro.

La pared de $Z$ en el plano $XY$ tiene sólo dos grupos, $A$ y $B$.
Poner $A$ primero produce el rectángulo de anchura $D$ y altura $F$.
Contiene toda la proyección horizontal.

La pared del centro $X$ mide prefijos en el eje $Y$.
Su primer grupo es $\{a,b\}$.
Después ubicamos los puntos de $B$ restantes en su orden, seguidos por los de $A$.
Para cada $y_j$ el corte $y_j+a$ cubre su proyección.
En efecto, $a\le x_i$ para toda caja.
La pared de $Y$ mide prefijos en el eje $X$.
Empezamos nuevamente por $\{a,b\}$, ubicando después los restantes de $A$.
Cada corte $x_i+b$ cubre su proyección.

El lado $XY$ contiene peso residual $a+b$.
Las paredes de $X,Y$ usan exactamente ese grupo en el extremo correspondiente.
Los lados $YZ,ZX$ no contienen puntos residuales.
Por consiguiente las tres paredes e intervalos satisfacen el pegado cúbico.
Para agregar principales, asignemos $XY$ al eje $Y$, $YZ$ al eje $Z$, $ZX$ al eje $X$.
Orientando la pared de $Y$ por el eje $Z$, el último grupo es justamente $\{a,b\}$.
En los otros lados la parte residual está vacía y se refina toda la pared anterior.
El argumento de CINCO_RECTAS_GENERALES.md permite entonces extender los tres lados y agregar los genéricos.
La especialización final elimina todos los auxiliares. $\square$

## Por qué estos casos agotan cinco líneas

Cada concurrencia de al menos tres rectas determina un subconjunto de las cinco.
Dos subconjuntos de concurrencia distintos tienen como máximo una recta común.
Un subconjunto de cuatro no puede coexistir con otro de tres.
Si hay dos subconjuntos de tres, tienen necesariamente una recta común.
Sus cuatro elementos privados forman dos pares disjuntos.
Un nuevo subconjunto de tres, sin su recta común, encuentra alguno de los pares dos veces.
Si contiene la recta común, tampoco puede usar sus otros cuatro elementos.
Por ello no existe una tercera concurrencia triple.
Las únicas posibilidades son ausencia de concurrencia triple, una, dos, una cuádruple o una quíntuple.
Para una quíntuple todas las líneas forman el haz, resuelto en EXTENDER_TRES_RECTAS.md.

**Control.** cinco_concurrencias.py construye 24 espacios de la presente familia y 48 de las dos familias de triples.
Verifica las composiciones por incidencias, cada proyección y los ideales después de extender los lados.
Los 727.426 monomios verificaron sus coeficientes y los grados máximos.
