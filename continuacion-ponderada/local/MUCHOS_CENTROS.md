# Muchos centros con paredes consecutivas compatibles

Sean dos centros laterales y una sucesión de otros centros $z_1,\ldots,z_k$, $k\ge1$.
Los exteriores formen un uniforme de rango tres.
Cada recta no ordinaria consiste en un centro y dos exteriores.
Todos los pesos son enteros positivos, independientes.
Los centros laterales tienen masas $u,v$. Sea $W$ la masa exterior.
Cada centro $z_i$ determina una partición $E_i$ de los exteriores en parejas e individuos.
Llamemos $S_i$ a los cortes propios de algún orden de esas partes.

El [teorema universal de tres centros](TRES_CENTROS_UNIVERSAL.md) entrega el certificado inicial.
Los laterales pueden asignarse a dos ejes y $z_1$ al eje vertical.
Esto se consigue permutando los ejes del cubo ya construido.
Así se obtiene cierto orden real para $E_1$.
El siguiente enunciado admite ese orden concreto.

**Teorema.** Basta que puedan elegirse órdenes de $E_2,\ldots,E_k$ con esta propiedad.
Para todo $s\in S_i$ existe $t\in S_{i+1}\cup\{0,W\}$ cumpliendo
$$s\le t\le s+w(z_i),\qquad 1\le i<k.$$
Entonces el vector $h$ del dual admite un ideal puro.

**Prueba.** La proyección lateral del cubo inicial tiene esquinas de anchuras
$$(u,W+v),\quad(W+u,v),\quad(u+s,W+v-s)\quad (s\in S_1).$$
En efecto, la pared horizontal del cubo contiene la proyección del núcleo uniforme.
Las paredes verticales proyectan dentro de los dos rectángulos extremos.
Los intervalos de dos coordenadas bajas realizan esos dos extremos.
Es una lectura directa de las [cajas del cubo](../raiz/PAREDES_PONDERADAS.md).

Al añadir $z_{i+1}$, ordenemos sus grupos de contracción como
$$u,\quad E_{i+1},\quad z_1,\ldots,z_i,\quad v.$$
Éstos son grupos verdaderos: todos los centros previos están en rayos individuales.
Por el [pegado de una clase](../raiz/MARCAS.md), alcanza contener la proyección anterior en esa escalera.
La proyección del ideal obtenido es entonces exactamente la nueva escalera.
Su banda inferior la realiza por completo y toda proyección superior está contenida.

Escribamos $H_i=\sum_{r<i}w(z_r)$.
Antes de agregar $z_{i+1}$, la esquina correspondiente a $s\in S_i$ tiene anchos
$$(u+s,W+v+H_i-s).$$
En la nueva escalera podemos usar el corte $u+t$ para el $t$ indicado.
Sus anchos son $(u+t,W+v+H_i+w(z_i)-t)$.
Ambos dominan los anteriores exactamente por la condición de ventana.
Los cortes $u$ y $u+W$ están presentes y resuelven también los extremos.
Después de $u+W$ se conservan los antiguos prefijos $u+W+\sum_{r\le j}w(z_r)$.
La coordenada vertical restante crece en $w(z_i)$.
Así quedan cubiertas todas las esquinas anteriores. Esto prueba la inducción. $\square$

**Corolario.** Sea $d$ el máximo común divisor de los pesos exteriores.
Si cada grupo de $E_{i+1}$ pesa a lo sumo $w(z_i)+d$, sirve cualquier orden de sus partes.
El primer corte de la nueva composición que alcanza $s$ exagera a lo sumo la brecha menos $d$.
Todos los cortes exteriores son múltiplos de $d$, y están disponibles ambos extremos.

En particular, sean $P,Q$ las dos mayores masas exteriores.
Pueden ser diferentes o iguales en clases distintas.
Si todos los centros salvo hasta tres pesan al menos $P+Q-d$, obtenemos el certificado.
Dos centros excepcionales pueden ser los laterales. Otro puede quedar último.
Todos los centros verticales anteriores alcanzan la cota.
La afirmación admite tantas clases de cada tipo como se desee.

**Variante.** Tras la primera transición, puede permitirse una parte grande al final de cada $E_i$.
Si esa última parte pesa $a_i$, el corte exterior mayor es $W-a_i$.
Cuando $a_i\ge a_{i+1}$, todos los cortes anteriores terminan antes del grupo final nuevo.
Sólo las partes anteriores a ese grupo deben respetar la cota $w(z_i)+d$.
La primera transición requiere el verdadero orden del certificado cúbico.

[Control de incidencias y del ideal](muchos_centros.py) · [Registro](muchos_centros.log)
[Obstrucción explícita sin la hipótesis de ventanas](OBSTRUCCION_CUARTO_CENTRO.md)
