# Revisión de Descenso modular de vértices enteros

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance y dictamen

Otra instancia del mismo modelo revisó [Descenso modular](DESCENSO_RIGIDO.md).
Los errores de ambas instancias podrían coincidir.
La primera vuelta incluyó revisión matemática y control propio.
El revisor terminó ese control antes de leer el programa y registro del autor.

No encontré errores matemáticos en los §§1–6.
La nota da pruebas candidatas a mano.
Se usaron [Isometría](ISOMETRIA_MASAS.md), §§3–5, y [Coordenada libre](COORDENADA_LIBRE.md), §§2–3, como antecedentes.
El descenso de soluciones enteras interiores puede perder desigualdades.
El ejemplo demuestra esa limitación para un sistema fijo.

## 2. Sistemas lineales y congruencias

Trabajar con las tres coordenadas evita expandir las terceras entradas de los sitios.
La igualdad de una masa con una duración necesita como máximo cinco ocurrencias de coordenadas.
El término de una columna de pesos tiene valor absoluto a lo sumo uno.
Las filas de una matriz con una columna adicional tienen por tanto norma euclídea hasta seis.
Las filas coordenadas añadidas en el §4 respetan la misma cota.

La clausura permite empates y, en principio, cajas vacías.
El numerador por intersecciones se extiende a datos reales como suma finita de potencias.
Las potencias con exponentes distintos son linealmente independientes en el semieje positivo.
Basta dividir por la mayor y tomar el límite en infinito, repitiendo después.
Las cajas sin volumen no contribuyen.
Si dos sitios distintos suman $n$, el mínimo coordenado de ambos tiene suma menor que $n$.
Por tanto el término de grado $n$ cuenta exactamente los sitios positivos distintos.
La igualdad del numerador fuerza las $h$ cajas positivas y distintas.

La desigualdad $B-1=2M$ hace que la última potencia presente en $c r$ domine las anteriores.
Además $P|cr|<D$.
Si $ca$ no se anula, es un entero de módulo al menos uno.
Así conserva su signo en $ca'$.
Si $ca'$ se anula, la fila $c$ debe ser cero.

Tomada una base activa $E$, la adjunta y la congruencia conservan las partes fraccionarias.
Los determinantes bordeados acotan cada comparación restante.
El signo de $\det E$ se mantiene y la desigualdad débil desciende.
Las igualdades se vuelven identidades lineales en los pesos.
Las mismas filas independientes fijan el vértice resultante.
Si hay varias bases activas, todas sus igualdades se conservan simultáneamente.
Por tanto las imágenes coinciden.
La rigidez de Isometría da unicidad de las masas canceladas.
Las masas y las duraciones determinan entonces las coordenadas de los sitios.

Para una solución interior, la base completada no exige que se anulen coordenadas de la solución.
Las filas activas originales son combinaciones de la parte no añadida.
Por tanto el segundo miembro obtenido por esas combinaciones coincide sobre $a'$.
Los determinantes bordeados convierten esa coincidencia en identidad.
La traslación de la nota recupera las igualdades abajo y conserva integridad.
La prueba no aplica esa afirmación a las desigualdades inactivas.

## 3. La cámara con seis pesos unitarios abajo

Con índices módulo tres, escriba $j=i+1$ y $k=i+2$.
Los órdenes estrictos de los cinco grupos de entradas se siguen de la cota $10D/B$.
En el eje $l$ las dos comparaciones internas requieren examinar
$$
 2c-n-w_{l-1},\qquad 2c-n+v_l-w_l-w_{l-1}.
$$
La primera expresión es positiva para $l=1$ y negativa en los otros dos ejes.
La segunda es negativa porque $\min_i w_i>\max_i v_i$ y una de esas dos $w$ alcanza $w_1$.

Para el centro $C$ en el eje $i$ sirve $P_i$, el único que supera los otros dos valores.
Para $Q_i$ sirve $C$ porque los otros dos $Q$ tienen entrada $i$ menor que el centro.
Cada $P$ no sirve o tiene entrada $i$ menor.
En los otros dos ejes de $Q_i$ no hay candidatos por su máximo en $i$.

En $P_i$ la entrada del eje $i$ es la mínima y su duración coincide con ella.
Para la duración del eje $j$ del mismo sitio, $Q_k$ supera las entradas $i,k$ requeridas.
Solo $P_j$ podría competir, pero su entrada $j$ es mínima.
De ahí
$$
 d_j(P_i)=y_{ij}-x_{kj}=n-c-v_j+w_j-(n-c-v_j)=w_j.
$$
Para el eje $k$ sirve $Q_j$, frente al posible $P_k$ con entrada $k$ mínima.
Así
$$
 d_k(P_i)=y_{ik}-x_{jk}=c-w_j-(c-v_k-w_j)=v_k.
$$

Las quince duraciones fijadas recuperan las tres entradas del centro y los mínimos y máximos axiales.
Abajo los mínimos quedan en uno, el centro en dos y los máximos en tres.
Las dos sumas de pares del §5 fuerzan la alternancia $u,3-u$ en las seis entradas intermedias de los $Q$.
Por ejemplo, restar $x_{ij}+x_{ik}=3$ de $x_{kj}+x_{jk}=3$ relaciona los dos sentidos.
Más directamente, $x_{kj}+x_{jk}=x_{ji}+x_{jk}$ da $x_{kj}=x_{ji}$ para cada $i$.
Los dos órdenes opuestos exigen $u=3/2$.
La única solución de ese sistema abajo no es entera.
Los valores $c=3,4$ sirven en otros órdenes por Coordenada libre.

## 4. Control independiente

El [programa](revision_descenso_rigido/revisar_descenso.py) produjo el [registro](revision_descenso_rigido/revisar_descenso.log).
Use Python 3.10 o posterior con SymPy 1.14 y aserciones activas.

~~~sh
python3 -B revision_descenso_rigido/revisar_descenso.py
~~~

Se construyó la cámara usando un representante pequeño.
Sus pesos son $1000+2^i$ y se tomó $c=3537$.
Se calcularon las etiquetas del numerador por inclusión y exclusión multigraduada sobre siete cajas.
Se recuperaron las ecuaciones de sumas, duraciones asignadas, masas reservadas y seis emparejamientos.
Se exigió además la no negatividad de las 21 coordenadas y las 18 comparaciones consecutivas.

La matriz de 37 igualdades tiene rango 20, también al incorporar las columnas de pesos.
Fijamos 20 filas independientes.
Al agregar una de las 39 desigualdades hubo 30 bases invertibles.
Se verificó la cota de los coeficientes de las comparaciones restantes.
El módulo efectivo de estas bases y del complemento por una fila coordenada fue dos.
Se usó el valor exacto $B=2\cdot6^{22}+1$ de la nota.
Solo se sustituyó el módulo por dos y diez, respectivamente.

En ambos casos se verificaron las igualdades de la cámara en una solución entera interior.
Su traslación mediante la base completada satisface las igualdades abajo.
Viola al menos una desigualdad de orden o de positividad.
Arriba hay dos vértices sin integridad.
Ambos se reducen al mismo punto semientero.
Todas las bases probadas conservaron las partes fraccionarias.
Para los seis unos se verificaron también los certificados de otros órdenes con $c=3,4$.

## 5. Segunda vuelta

Revisé nuevamente la clausura, el uso de una base completada y las duraciones del §5.
No quedaron objeciones pendientes.
Leí después el [programa del autor](control_descenso_rigido.py).
Sus controles usan bases auxiliares de tres incógnitas y las comparaciones directas de los sitios.
Repetí la ejecución y obtuve el mismo [registro](descenso_rigido.log).
Ninguna de las dos verificaciones finitas se usa para la prueba a mano.
