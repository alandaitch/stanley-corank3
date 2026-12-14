# Revisión de la integración y del desvío por la recta dominante

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [TRES_EXCEPCIONES](TRES_EXCEPCIONES.md) a mano. Para la integración tomo como insumos los resultados citados, incluidas sus revisiones. La proyección adicional presupone independencia y peso máximo alcanzado en una excepción.

## 1. Integración

Con tres puntos distintos en una geometría simple, o están en una recta o son independientes. En el primer caso CENTROS_FIJOS se aplica con tres marcados. En el segundo, cada restante contiene un par de ordinarios que no puede repetirse en otra restante. Así $e/n^2$ es acotado. Una sucesión de fallos tendría una subsucesión con límite positivo o nulo. Las dos ramas del triángulo se aplican sin suponer pesos fijos en la sucesión. Esto prueba la existencia del umbral uniforme.

## 2. Proyección por la coordenada del máximo

Si todos los maximales alcanzan $A-1$ en la misma coordenada, la suma de las otras dos es a lo sumo $D-A-2$, por el grado común. Esto vale en todo el ideal por divisibilidad. Para un punto proyectado $(b,c)$, el primer corte después de $b$ en cualquier orden mide a lo sumo $b+A\le D-c-2$. Es propio y cubre el punto. En CUBO una coordenada por debajo del umbral puede subir hasta el umbral menos uno dentro de la misma pieza. Sirve el umbral de la excepción de peso máximo, incluso en la rama dominante si esa excepción está fuera de la recta elegida.

## 3. Cuando la excepción máxima está en la recta dominante

Comprobé el desvío de §3.1, incluido el caso con dos paredes exteriores. La torre de $a$ queda primera en la composición del núcleo. Su ancho es al menos $A$, por lo que cualquier esquina de un piso alcanza $A-1$ en $x$. Las unidades de una disminución aparecen a la derecha de la torre. Tampoco un borrado de arena puede quitar la torre.

- Con una pared exterior se reservan en ella $k$ clases unitarias antes de la clase final de $a$. Hay al menos $m-k$ disponibles. Los cortes $sw$ son propios por la clase que queda al final. El otro lado de cada rectángulo tiene longitud al menos $A$.
- Con dos exteriores $p,r$ se tiene $a\notin pr$ por independencia. Así $d=gw$ con $0\le g\le k+1$. En la preparación del primer piso de RECTA_LARGA se puede colocar el trozo de $a$ primero con la torre a la izquierda y el de $pr$ último, si existe, con su parte a la derecha. Vale el presupuesto $m\ge3k+S+2$ desde cierto índice, pues $S\le k$ y $k=o(m)$. El centrado de los trozos no exige otro extremo y da la inclusión en la pared de $r$. Sus cortes en $x$ son al menos $A$.
- En la pared de $p$, después del posible corte $d$ hay $k$ unidades y queda al final la clase de $a$. Para $s<g$ la última parte del núcleo mide al menos $(g-s)w$. Si es un ladrillo en descenso, siempre es el último afectado. Al acabarse deja una unidad. Si $g=2$ basta la unidad inicial. Así $x<W-sw-(g-s)w=W-d$ y sirve el corte $d$. Para $s\ge g$ sirve $sw$. La arista $W-d$ en $x$ contiene la masa de $a$ íntegra y, para $d>0$, ambas paredes la alcanzan.

Cuando $k=0$ el núcleo es una recta. Basta CUBO para núcleo de rango dos y las mismas clases extremas en las paredes. En todos los casos las piezas conservan el mínimo $A-1$ de los maximales en $x$. Este argumento comprueba la afirmación de proyección sin determinar un umbral efectivo.
