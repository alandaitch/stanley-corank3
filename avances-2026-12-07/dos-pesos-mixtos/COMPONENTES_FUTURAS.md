# Una pareja pesada por componente futura con pesos propios

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres con rectas de hasta tres puntos damos pesos enteros positivos arbitrarios. Como en [GIRO_CICLOS](GIRO_CICLOS.md), el primer punto se elige libremente y después se borra siempre un punto de peso máximo. Paramos al quedar una recta.

Después de borrar el pivote $p_i$ quedan los puntos del piso $i$. Las parejas de ese piso son los dos puntos restantes de cada terna que contenía aún al pivote. Denotamos el emparejamiento por $F_i$. Si hay un piso siguiente, ponemos $q=p_{i+1}$ y $b=a_q$. Una pareja de $F_i$ es **pesada** si su masa alcanza $b+2$. En el último piso no declaramos pesada ninguna pareja.

Sea $G_i$ el grafo sobre los puntos del piso $i$ con las aristas de $F_i,F_{i+1},\ldots$ hasta el final. Al pasar al piso siguiente se suprimen las aristas actuales y el punto $q$. Las componentes pueden partirse pero no se unen.

**Teorema.** Pedimos dos condiciones.

1. Cada componente de $G_i$ contiene a lo sumo una pareja pesada de $F_i$.
2. Para cada pareja pesada $E$ de masa $h$ en esa componente, en el piso siguiente queda en el tramo de sus hijas al menos una parte de masa $\ge h-b$ que no es pesada en el piso siguiente.

Entonces existe una pila real anidada en ese orden. En particular el vector $h$ del dual de la expansión es una O-sucesión pura.

El número de parejas pesadas del piso puede ser arbitrario. También los grados de los grafos. Basta, por ejemplo, que en cada componente del grafo inicial todas las aristas compartan un vértice. En una estrella solo puede haber una arista en cada emparejamiento. Se admiten también componentes que se deshacen en varias estrellas si se verifica la segunda condición en los pasos de separación.

## 2. Ventana al cambiar de lado

Cada componente de $G_i$ ocupará un intervalo contiguo en el orden del piso. Los intervalos de sus componentes hijas en $G_{i+1}$ ocuparán juntos el lugar correspondiente, omitiendo $q$ si estaba allí. Los intervalos de dos madres nunca se entrelazan. Dentro de un piso las parejas se usan fusionadas y los demás puntos van individuales.

Para una parte de masa $h$ con inicio $s$ solo se prohíben cortes enteros del piso siguiente en
$$
 (s,s+h-b).
$$
Así basta verificar las parejas pesadas. Si el intervalo de la componente está antes de $q$, usamos su extremo izquierdo. Si está después, usamos el derecho, leyendo desde la derecha. Si contiene a $q$ se puede usar cualquiera. Llamamos **extremo elegido** al que usemos. En todos los casos la distancia del extremo elegido al borde correspondiente de la lista se conserva al pasar al piso siguiente. La lectura desde la derecha es equivalente por la diferencia $b$ entre las masas totales.

Ponemos la pareja pesada de la componente junto al extremo elegido. Para cubrir su intervalo basta que, en ese extremo del tramo de las hijas, la primera parte mida al menos $h-b$. Cada miembro de la pareja pesa al menos $h-b$, porque el otro pesa a lo sumo $b$. Al menos uno sobrevive. Elegimos una hija que conserve alguno de ellos y la ponemos al extremo pedido. Debemos asegurar allí una primera parte de masa suficiente. La hija puede estar ahora del otro lado del próximo pivote.

## 3. Elegir la hija y la parte

La segunda condición se comprueba sobre las masas de las partes reales antes de ordenar nada. Para la madre que tiene pareja pesada elegimos en el siguiente piso una parte testigo no pesada de masa al menos $h-b$. Ponemos a la hija que la contiene en el extremo pedido. Todas las demás hijas de esa madre quedan sin petición. No se mezclan peticiones de madres distintas.

Una vez fijadas las posiciones de las hijas sabemos para cada una cuál es el extremo que puede usar hacia el próximo piso. Si la hija que recibe la petición tiene que poner una pareja pesada precisamente en el extremo pedido, esa pareja sirve por sí sola. En efecto, al contener el tramo de las hijas algún miembro sobreviviente de la pareja anterior, el máximo peso de un punto del nuevo piso es al menos $h-b$. La nueva pareja pesada supera ese máximo. Si la nueva pareja pesada va en el extremo opuesto o no hay ninguna, colocamos la parte no pesada elegida en el extremo pedido. Ambas partes son distintas. Esto incluye una hija con una sola parte, necesariamente no pesada si es la testigo.

En el piso inicial no hay petición. Repetimos el procedimiento hasta el último, que no necesita reservar ninguna pareja pesada. Por §2 se satisfacen todas las ventanas. Las contracciones reales dan la serie del dual y las esquinas de las losas alcanzan la masa total menos tres, como en [DOS_RAYOS, §§2 y 3](DOS_RAYOS.md). Esto prueba el teorema. $\square$

## 4. Cuándo se cumple la segunda condición

Basta que al menos un miembro sobreviviente de $E$ no pertenezca a una pareja pesada nueva. En efecto la parte que contiene a ese miembro ya mide al menos $h-b$. Si el otro miembro es el pivote borrado, el sobreviviente es necesariamente individual. La recta por ambos contenía al pivote anterior y no admite un cuarto punto.

Si ambos sobreviven y pertenecen a la misma hija, esta tiene a lo sumo una pareja pesada. No puede contener a ambos porque ninguna pareja se repite. Esto confirma la suficiencia para las estrellas y, más generalmente, para una partición fija del conjunto en grupos sin aristas entre ellos, con a lo sumo una pareja pesada de cada piso por grupo. En este último caso se usa la partición fija durante toda la prueba, sin refinar aunque el grafo se desconecte. Las dos condiciones se verifican con un único tramo descendiente por grupo no vacío.

También se puede elegir en cada piso una partición en intervalos futuros más gruesa que la de $G_i$, con tal de que refine la anterior tras el borrado, mantenga juntas las dos letras de cada pareja y cumpla ambas condiciones. La prueba de §§2 y 3 no pide conexidad.

## 5. Intento de quitar la segunda condición

Con pivotes $p,q,v$ de peso diez y cuatro puntos $x,y,u,z$ de peso nueve, tomemos solo las ternas $pxy,qxu,qyz$. Es un matroide simple de rango tres al completar por pares. El componente de $xy$ se separa en las parejas $xu$ y $yz$. Cada una es pesada. En el primer paso el intervalo de las hijas no tiene parte no pesada de masa al menos ocho.

Así el argumento que pide elegir siempre un miembro libre de la pareja anterior falla aunque se cumpla la primera condición en todos los pasos. El ejemplo no refuta la conclusión. En el primer piso podemos poner $18,9,9,10,10$ y dejar $18,18,10$ en el segundo. Los cortes 18 y 36 coinciden. En el tercero quedan todas las partes individuales y se puede usar $9,9,9,9$. Los cortes 9, 18 y 27 alcanzan 18 o 36. El resto admite el orden maestro. Queda abierta la eliminación de la condición en esta construcción.

[Revisión independiente](REVISION_COMPONENTES_FUTURAS.md).
