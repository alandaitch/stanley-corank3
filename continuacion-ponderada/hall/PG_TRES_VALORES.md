# Hasta tres pesos diferentes sobre el plano proyectivo de orden tres

**Teorema asistido por computadora.** Consideremos el plano $PG(2,3)$ de trece puntos.
Asignemos a esos puntos hasta tres pesos enteros positivos distintos, en cualquier distribución.
Entonces existe una pila anidada de centros reales.
Por consiguiente, el dual tiene un vector $h$ que es una O-sucesión pura.

La prueba usa el criterio numérico de cortes, que recordamos.
Al eliminar un centro de peso $w$, la escalera siguiente tiene peso total inferior en $w$.
Cada corte superior $b$ debe tener algún corte inferior $a$ con $b\le a\le b+w$.
Estas condiciones equivalen a anidamiento de las escaleras.
Apilarlas con los espesores de los centros construye el ideal puro correspondiente.

## Reducción geométrica

Normalizamos los vectores no nulos sobre $\mathbf F_3$ poniendo uno en su primera entrada no nula.
Las trece ternas resultantes se ordenan lexicográficamente.
Los puntos de una recta anulan el producto escalar con su vector normal.
Los cambios invertibles de coordenadas respetan todas las incidencias.
Enumeramos sus matrices normalizando su primera entrada no nula.
La multiplicación por el escalar dos da la misma transformación proyectiva.
Se obtuvieron las 5.616 proyectividades de $PGL(3,3)$.

Usamos colores $0,1,2$, correspondientes a pesos ordenados $A\ge B\ge C$.
Cada coloración se identifica mediante sus trece dígitos en base tres.
El punto de menor índice ocupa el dígito menos significativo.
Enumeramos las coloraciones con los tres colores presentes.
Cada vez que elegimos una, marcamos todas las transformadas bajo el grupo anterior.
Quedan 753 representantes.
Con un empate de pesos, los colores correspondientes pueden ocupar clases igualmente ponderadas.
Así las coloraciones con menos de tres valores quedan también cubiertas.

## Reducción aritmética

Por homogeneidad, trabajamos en el triángulo $A=1$, $0\le C\le B\le1$.
Fijemos una órbita con $n_0,n_1,n_2$ puntos de cada color.
Cualquier comparación de cortes tiene la forma
$$ uA+vB+wC\ge0,\qquad |u|\le n_0,\ |v|\le n_1,\ |w|\le n_2.$$
En efecto, cada peso individual lleva coeficiente cero, uno o menos uno.
En la comparación superior $a\le b+w_q$, el centro $q$ no pertenece a $b$.
Por tanto, ni siquiera esa comparación genera coeficientes individuales de magnitud dos.

Trazamos todas las rectas de igualdad permitidas por estas tres cotas.
Eliminamos rectas repetidas y aquellas que no cortan el interior del triángulo.
La validez de cada ventana es constante dentro de cada cámara abierta.
Las desigualdades son cerradas. Un mismo tipo válido en una cámara sirve en su clausura.
Como las cámaras cubren el triángulo con sus clausuras, basta un ejemplo interior por cámara.

El programa representa los vértices como ternas enteras primitivas $(A,B,C)$, con $A>0$.
El signo del producto escalar decide el lado de una recta.
Para vértices $U,V$ en lados opuestos, el punto de corte homogéneo es
$$ (s\cdot U)V-(s\cdot V)U, $$
donde $s=(u,v,w)$ es el normal de la recta.
El signo y el máximo común divisor normalizan la terna.
Cada división de un polígono convexo conserva ambos polígonos resultantes.
Sumar sus vértices homogéneos produce una muestra estrictamente interior de dimensión dos.
Toda la construcción utiliza aritmética entera.

## Búsqueda y certificados

En una muestra buscamos directamente por centros y órdenes de sus grupos.
Cada conjunto de grupos proviene de las rectas que pasan por el centro actual.
Eliminamos una rama apenas un corte superior carece de ventana compatible.
Cuando queda un conjunto colineal, la pila está completa.
Probamos la pila encontrada en las restantes cámaras de la misma órbita.
Una cámara ya cubierta no necesita generar otra pila.

Se verificaron 747.008 cámaras, contando cada representante por separado.
Bastaron 4.764 pilas para las 753 órbitas.
pg_tres_valores.cert guarda los centros y todas sus máscaras de cortes.
Un encabezado indica el código ternario de la coloración y la cantidad de pilas.
Las líneas siguientes detallan las etapas como centro, número de cortes y máscaras.
El programa pg_tres_valores.cpp reproduce el certificado y las cifras completas.

Para compilar y ejecutar desde el directorio del archivo:
```sh
g++ -O3 -std=c++17 pg_tres_valores.cpp -o pg_tres_valores
./pg_tres_valores pg_tres_valores.cert
```

La afirmación se refiere al plano fijo de orden tres.
La cobertura demostrada comprende todas las magnitudes de los tres valores, sin tope numérico.
