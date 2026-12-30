# Contacto con dobles en corrango tres

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Tomemos un matroide $N$ de rango tres sin lazos.
Usemos los puntos de su simplificación.
Cada peso cuenta los elementos de la clase paralela.
La masa suma los pesos.
Fijemos un punto $p$ de peso positivo arbitrario.
Llamemos rayos a las rectas por $p$ después de quitar $p$.
Llamemos transversales a las rectas que evitan $p$.
Incluyamos las transversales de dos puntos.

**Teorema candidato.**
Supongamos que cada punto exterior a $p$ pesa al menos dos.
Supongamos que cada transversal tiene masa a lo sumo ocho.
Cualquiera de las siguientes condiciones alcanza para la conclusión.

1. Todos los puntos de peso dos están en un rayo, salvo posiblemente $p$.
2. Los puntos de peso mayor que dos fuera de $p$ comparten un rayo.

Entonces el vector $h$ de independientes de $N^*$ es una O-sucesión pura.
Ambas pruebas son a mano.
La segunda usa [Cuadrados por rayos](CUADRADOS_RAYOS.md), §§3–4, abreviado CR.
Ambas pruebas permiten cualquier cantidad de puntos.

En particular, basta un punto de peso seis distinto de $p$.
En efecto, fijemos su rayo $R$.
Cada punto de otro rayo forma una transversal con ese punto.
Así cada punto de otro rayo pesa dos.
Se aplica la segunda condición.

Probamos dos versiones generales en los §§3 y 4.

## 2. Tablero

Apliquemos [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), §2, abreviado CT.
Ordenemos los rayos de izquierda a derecha.
Cada rayo aporta una franja de ancho igual a su masa.
La altura suma las masas posteriores.
Alineemos las bases.
Marquemos algunas celdas.
La edad mínima cuenta pasos arriba o a la derecha hasta una marca.

Escribamos $[a]=1+t+\cdots+t^{a-1}$.
Para cada transversal de pesos ordenados $a_1,\ldots,a_j$ pidamos el histograma
$$
         T(a_1,\ldots,a_j)=\sum_{i=1}^{j-1}[a_i]\left[\sum_{\ell>i}a_\ell\right].
$$
Este polinomio no depende del orden.
Para cero o un punto usemos $T=0$.
Según CT, basta realizar la suma de estos histogramas.
Si quitar la clase de $p$ deja rango dos, CT da la conclusión por producto.

Dentro de cada franja usemos una columna por punto.
Su ancho será su peso.
Para cada transversal por ese punto tomemos la masa restringida a rayos posteriores.
Usemos las masas positivas como partes verticales de la columna.
Suman la altura porque cada par de puntos determina una única recta.
Una transversal encuentra cada rayo a lo sumo una vez.
Ordenemos las partes de abajo arriba.
Llamemos cortes a las sumas de prefijos no vacíos.
Marquemos las esquinas superiores derechas de los rectángulos obtenidos.

Verifiquemos el contacto de CT entre columnas consecutivas de altura positiva.
Para cada corte $s$ de llegada debe existir un corte anterior en $[s,s+c]$.
Aquí $c$ es el ancho de llegada.
Esto impide acortar distancias cruzando columnas.
Basta que las partes anteriores midan a lo sumo $c+1$.
También basta que los cortes anteriores contengan los de llegada.
Con contacto, cada rectángulo de lados $u,v$ aporta $[u][v]$.
Al leer cada transversal según los rayos, obtenemos exactamente $T$.

## 3. Fusión uniforme

**Proposición candidata a mano.**
Fijemos un rayo $R$ y un entero $a\ge1$.
Supongamos que cada punto de otro rayo pesa al menos $a$.
Supongamos que cada transversal de tres o más puntos consta de los siguientes tres puntos.

- Un punto de $R$.
- Dos puntos de peso $a$ de otros rayos.

Entonces vale la conclusión del teorema.

Con dos rayos, pongamos $R$ primero.
Cada columna positiva admite la misma lista de partes, dada por el otro rayo.
Hay contacto.

Con al menos tres rayos, elijamos el orden siguiente.

1. Empecemos por $R$.
2. Reservemos para tercer rayo un rayo $U\ne R$.
   Elijamos $U$ con un punto de peso máximo entre los rayos distintos de $R$.
3. Para segundo rayo elijamos cualquier $S$ distinto de $R,U$.
4. Ordenemos los demás rayos arbitrariamente.

En cada columna de $R$ empecemos con los pesos de los otros rayos.
Cada transversal de tres puntos por esa columna fusiona dos partes $a$ en una $2a$.
Sea $f$ la cantidad de fusiones de la columna.
Sea $n$ la cantidad de puntos de peso $a$ en los otros rayos.
Ordenemos las columnas de $R$ por $f$ no decreciente.
En cada una usemos las siguientes partes, en este orden.

- Un mismo prefijo de pesos distintos de $a$ en los rayos posteriores a $S$.
- $f$ partes $2a$ y luego $n-2f$ partes $a$.
- Un mismo sufijo de pesos distintos de $a$ en $S$.

Solo importan los tamaños de las partes.
Cada fusión adicional elimina un corte sin agregar cortes.
Así hay contacto dentro de $R$.

Desde $S$ en adelante todas las partes son pesos individuales.
En efecto, ninguna transversal conserva tres puntos al quitar $R$.
En todas las columnas de $S$ usemos el mismo prefijo de $R$.
Agreguemos las partes $a$ de los rayos posteriores a $S$.
Esta es la lista completa requerida en $S$.
Cada corte posterior al prefijo está en el tramo central de $R$.
Su distancia ascendente al próximo corte de salida es cero o $a$.
Esto alcanza porque cada ancho en $S$ es al menos $a$.

Empecemos la franja de $U$ con el punto de peso máximo elegido.
Ninguna parte de $S$ supera ese ancho.
Desde $U$ usemos listas de pesos individuales en orden inverso de rayos posteriores.
Fijemos un mismo orden dentro de cada rayo.
Al cambiar de rayo solamente se quita un sufijo.
Esto da todos los contactos. $\square$

**Consecuencia.**
Sea $m\ge1$ entero.
Supongamos pesos al menos $m$ fuera de $p$ y masa transversal a lo sumo $3m+2$.
Supongamos que los puntos de peso $m$ fuera de $p$ pertenecen a un rayo $R$.
Si faltan tales puntos, elijamos cualquier $R$.
Tres puntos de otros rayos sumarían al menos $3m+3$.
Así cada transversal de tres o más puntos contiene exactamente tres.
Uno está en $R$ y los otros dos pesan $m+1$ cada uno.
Apliquemos la proposición con $a=m+1$.
Para $m=2$ resulta la primera condición del teorema.

## 4. Dilatación con borde

**Lema de la pérdida con unitarios.**
Supongamos que todos los puntos de los rayos pesan uno.
Supongamos masa transversal a lo sumo cuatro.
Entonces se puede realizar el histograma del §2 con cualquier primer rayo prescrito.

Con un solo rayo, usemos el tablero vacío.
Con varios rayos y rango dos después de quitar $p$, hay una sola transversal.
Cada rayo contiene un solo punto.
Marquemos la esquina superior derecha de cada franja positiva.
Son las marcas del §2 con una parte por columna.
Hay contacto porque las alturas decrecen de uno en uno y los anchos son uno.

Consideremos el caso restante.
Usemos CR, §§3–4.
Sean $l$ la cantidad de rayos y $g_i$ sus masas.
Escribamos
$$
  G=\sum_i g_i,\qquad U=\sum_{i<j}g_i g_j.
$$
Sea $Q$ la cantidad de transversales de cuatro puntos.
En CR, §4, prescribamos el primer rayo.
Denotemos por $L$ la cantidad de celdas fuera de los cuadrados obtenidos.
Por CR, (3), basta probar $L\le U-4Q$.
Si $l\le3$, vale $Q=0$ y alcanza $L\le U$.
Para $l\ge4$, CR, (2), y su variante con prescripción dan
$$
                  L\le G+l/2-1.
$$
En efecto, con cantidad par de masas impares vale $L\le G$.
Con cantidad impar, CR da $L\le G+h-1$ con $h\le l/2$.

Cada transversal de cuatro puntos consume seis pares exclusivos.
Así $Q\le U/6$.
Al expandir $g_i=1+(g_i-1)$ resulta $U\ge(l-1)G-\binom l2$.
Como $G\ge l\ge4$, obtenemos
$$
\begin{aligned}
 U-4Q-L
 &\ge U/3-G-l/2+1\\
 &\ge (l-4)G/3-l(l-1)/6-l/2+1\\
 &\ge ((l-5)^2-19)/6>-4.
\end{aligned}
$$
Además $U-L$ es múltiplo de cuatro porque cada cuadrado cubre cuatro celdas.
Entonces $U-4Q-L\ge0$.
Esto evita el control finito de CR. $\square$

**Proposición candidata a mano.**
Fijemos un rayo $R$ y un entero $b\ge1$.
Supongamos que cada punto de $R$ pesa al menos $b$.
Supongamos que cada punto de los otros rayos pesa exactamente $b$.
Supongamos masa transversal a lo sumo $4b$.
Entonces vale la conclusión del teorema.

Pongamos $R$ primero.
Retiremos de $R$ los puntos de peso mayor que $b$.
En los rayos restantes dividamos los pesos por $b$.
Cada punto restante de los rayos queda unitario.
Toda transversal restringida de dos o más puntos tiene masa a lo sumo cuatro.
En efecto, restringir a esos puntos y $p$ conserva las rectas determinadas por pares.
Cada transversal nueva es la intersección con una transversal original.

Si queda parte de $R$, prescribamos $R$ como primer rayo.
Apliquemos el lema anterior, incluido el caso del tablero vacío.

Dilatemos el tablero por $b$ en ambas direcciones.
Para cada marca conservemos una sola marca en la esquina superior derecha del bloque.
Tomemos coordenadas desde cero.
Una celda de edad $d$ origina un bloque con edades
$$
              bd+2b-2-i-j,\qquad 0\le i,j<b,
$$
donde $i,j$ son las coordenadas internas.
En efecto, cada celda del bloque ve exactamente las mismas marcas dominantes originales.
El histograma $H(t)$ pasa a $[b]^2H(t^b)$.
Como $[bu]=[b][u](t^b)$, esto realiza las transversales restringidas con sus pesos originales.

Repongamos a la izquierda las columnas retiradas, en cualquier orden.
Apliquemos el §2 dentro de esas columnas.
Cada transversal por un punto retirado contiene solamente pesos $b$ además del punto.
Su masa residual es positiva y menor que $3b$.
Así cada parte mide $b$ o $2b$.
Cada corte de llegada entre columnas repuestas es múltiplo de $b$.
Alcanzamos un corte anterior subiendo cero o $b$.
Esto da contacto porque cada ancho repuesto supera $b$.

Falta descartar atajos hacia el tablero dilatado.
Consideremos la última columna repuesta, si existe.
En la fila $y$ de su borde derecho, escribamos $j=y\bmod b$.
La distancia a la esquina asignada es a lo sumo $2b-1-j$.
En efecto, la parte empieza en una fila múltiplo de $b$.
Si existe la celda inmediata a la derecha, está en la primera columna dilatada.
Su coordenada interna horizontal es cero.
Por la fórmula de edades, su edad es al menos $2b-2-j$.
Así entrar al tablero dilatado cuesta al menos $2b-1-j$, contando ese paso.
La desigualdad vale fila por fila.
Dentro de las columnas repuestas rige el contacto.
Por tanto ningún camino que cruce el borde acorta la distancia asignada.
Las marcas repuestas tampoco afectan las edades del tablero dilatado.

Cada transversal pierde a lo sumo un punto en la retirada inicial.
Si pierde uno, su rectángulo repuesto realiza el primer sumando de $T$.
El tablero dilatado realiza el resto.
Si no pierde ninguno, ese tablero realiza todo $T$.
Esto completa la prueba. $\square$

Para $b=2$ resulta la segunda condición del teorema.

## 5. Comprobaciones auxiliares

Las pruebas anteriores son a mano.
El [programa](control_contacto_con_dobles.py) hace dos comprobaciones.
El [registro](contacto_con_dobles.log) incluye sus parámetros.
Ejecutá con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_contacto_con_dobles.py
~~~

Para el §3, fijamos las seis listas de rayos del registro.
La primera entrada de cada lista es $R$.
Enumeramos todas las familias de ternas permitidas sin pares repetidos.
Completamos los pares restantes entre rayos con transversales de dos puntos.
En las 732 familias comparamos los histogramas calculados con CT, (1).
Usamos las hipótesis de la proposición, sin imponer masa máxima ocho.

Para el §4, enumeramos los tableros de Ferrers contenidos en tres por tres.
Incluimos todas las marcas posibles que dejan edades finitas.
Resultan 512 tableros marcados.
Ensayamos $1\le b\le6$.
Repusimos dos columnas de anchos $b+2,b+1$.
Usamos la altura dilatada máxima, o $b$ para el tablero vacío.
Probamos todas las composiciones de esa altura con partes $b,2b$ en ambas columnas.
En los 25 584 ensayos verificamos las edades celda por celda.
Este control incluye tableros sin interpretación geométrica.
