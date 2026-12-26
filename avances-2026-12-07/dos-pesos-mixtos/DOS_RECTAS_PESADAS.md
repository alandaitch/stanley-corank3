# Dos rectas pesadas impiden toda pila real en un eje

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano.**
En cualquier plano proyectivo finito de orden $q\ge5$ hay pesos enteros positivos que impiden una pila real anidada en un eje.
Se permite elegir libremente el orden de los centros y el orden de las clases en cada centro.
La construcción usa dos rectas pesadas.
En el plano sobre el cuerpo de cinco elementos basta una masa total de 182 en 31 puntos.
Una restricción de ese plano requiere solo 26 puntos y masa 84 para la misma obstrucción.

Esto refuta, como resultado candidato, la Conjetura A de [Resultado](../../RESULTADO.md), §§2, 4 y 8.
También descarta el pedido más fuerte de su Conjetura B.
El resultado se refiere a las pilas reales en un eje.
Deja abiertas las demás formas de construir ideales puros y la conjetura de Stanley.

## 2. Dos pasos consecutivos

Recordemos las definiciones de la referencia.
Una clase en el centro $p$ es el conjunto no vacío de los demás puntos actuales de una recta por $p$.
Se ordenan las clases y se suman sus pesos.
Los cortes son las sumas de los prefijos propios no vacíos de esta lista de masas.
Luego se borra $p$.
Hay que continuar mientras el conjunto tenga rango tres.

Sea $u$ el centro siguiente, de peso $a_u$.
Para el anidamiento se necesita que cada corte $b$ de $u$ tenga un corte $c$ de $p$ con
$$
                              b\le c\le b+a_u.                          \tag{1}
$$
En efecto, si las masas totales de las clases en $p,u$ son $W,W'$, se tiene $W-W'=a_u$.
Para contener el rectángulo de lados $W'-b,b$ de la segunda escalera basta y hace falta que su celda maximal pertenezca a algún rectángulo de lados $W-c,c$ de la primera.
Esto da (1).

**Observación sobre las ventanas.**
Suponga que $a_u=1$, que $u$ tiene $q+1$ clases y que cada una tiene masa al menos dos.
Entonces $p$ también debe tener $q+1$ clases.
Es más, las masas de clases en una misma posición difieren a lo sumo en uno.

En efecto, los $q$ intervalos de (1) son disjuntos y están ordenados.
Hay a lo sumo $q$ cortes en $p$, pues por cada punto pasan $q+1$ rectas.
Por tanto todos los cortes se usan en el mismo orden.
La diferencia entre cada corte de $p$ y el correspondiente de $u$ es cero o uno.
Al agregar los prefijos vacío y total, sus diferencias son cero y uno respectivamente.
Al restar prefijos sucesivos se obtiene la afirmación.
Este argumento de ventanas disjuntas se debe al agente de revisión independiente.

## 3. Asignación de pesos

Tome dos rectas distintas $r,s$ con intersección $o$.
Llame pesados a los puntos de $H=r\cup s$.
Los otros $q(q-1)$ puntos son livianos y tienen peso uno.
Ponga $T=q+1$.
Los pesos en $H$ son $T$ veces los números siguientes.

- En $r$ elija dos marcas distintas $x,y$ fuera de $o$.
  Asigne $q+1$ a $x$, dos a $y$ y uno al resto de $r$, incluido $o$.
- En $s$ fuera de $o$ asigne los números de la lista $1,\ldots,q$, sin repeticiones.
  Escriba $z_j$ para el punto al que se asigna $j$.

Así la masa total es
$$
                  q(q-1)+(q+1)\left(2q+2+\frac{q(q+1)}2\right).
$$

En cualquier clase escriba la masa como $Th+l$, donde $h$ suma los números asignados a los pesados presentes y $l$ cuenta los livianos.

## 4. No pueden comenzar dos livianos

Considere un centro liviano $u$ sin borrados anteriores.
La recta por $u,o$ tiene un pesado y da $l=q-1$.
Cada una de las otras $q$ rectas toca $r,s$ en dos puntos distintos y da $l=q-2$.
Estas últimas rectas emparejan biyectivamente los puntos de $r$ fuera de $o$ con los de $s$ fuera de $o$.

El multiconjunto de valores $h$ de las clases determina $u$.
En efecto, denote por $z_j$ la pareja de $x$ y por $z_k$ la de $y$.
El máximo de los valores es $q+1+j$.
Los demás valores son a lo sumo $q+2$, y se admite empate.
Por tanto se recupera $j$.
Quite una copia del máximo y una copia del uno correspondiente a $o$.
Lo que queda es el multiconjunto
$$
                        \{1+i:1\le i\le q,\ i\ne j\}
$$
con un solo valor, $1+k$, aumentado en una unidad.
El único déficit de multiplicidad recupera $k$.
Así se conocen las rectas $xz_j$ e $yz_k$.
Son distintas, pues una recta por $x,y$ sería $r$.
Su intersección es $u$.

Suponga ahora que los dos primeros centros son livianos.
El segundo tiene las mismas cantidades de pesados por recta que tendría sin borrados.
En una sola clase perdió un liviano.
Luego todas sus clases tienen al menos $q-3\ge2$ livianos.
Por el §2 las masas de clases correspondientes difieren en uno a lo sumo.
Los valores de $l$ difieren a lo sumo en dos, pues están entre $q-3$ y $q-1$.
Esto fuerza la igualdad de los $h$ correspondientes, ya que $T>3$.
Los dos centros se recuperarían del mismo multiconjunto y serían iguales.
Es imposible.

## 5. No se puede pasar de un pesado al próximo liviano

Por el §4 hay un pesado entre los dos primeros centros.
Tome el primer centro liviano $u$ posterior al primer pesado.
Tiene que existir.
En efecto, mientras se hayan borrado a lo sumo un liviano y cualquier cantidad de pesados, quedan al menos $q(q-1)-1>q+1$ livianos.
Ese conjunto tiene rango tres y no permite terminar la pila.

El centro inmediatamente anterior $p$ es pesado.
Como en el §4, cada una de las $q+1$ clases de $u$ tiene entre $q-3$ y $q-1$ livianos.
Borrar pesados no cambia esas cantidades.
El §2 exige que en $p$ estén presentes las $q+1$ clases.
En particular, una recta de $r,s$ por $p$ debe aportar una clase no vacía.
Esta clase tiene $l=0$, luego su masa es múltiplo de $T$.

En la posición correspondiente de $u$, la parte liviana satisface
$$
                              2\le l\le q-1=T-2.
$$
La masa dista al menos dos de todo múltiplo de $T$.
Esto contradice el §2 y concluye la prueba.

## 6. Restricción a 26 puntos

**Corolario candidato a mano.**
En el plano de orden cinco hay una restricción a 26 puntos que no admite una pila real anidada para pesos de masa total 84.
La reducción y el uso de la igualdad de masas pesadas totales se deben al agente de revisión independiente.

Para todo $q\ge5$ conserve todos los livianos y solamente los pesados
$$
                         x,\ y,\ z_2,\ldots,z_q.
$$
Use ahora $T=4$.
Asigne los números $q,1$ a $x,y$ y el número $i-1$ a $z_i$ para $2\le i\le q$.
Los pesos de estos puntos son $T$ veces los números asignados.
Quedan $q^2+1$ puntos y la masa es $q(q-1)+4(q+1+q(q-1)/2)$.

Las cantidades de livianos de cada recta no cambiaron.
En un centro liviano al inicio, el emparejamiento geométrico del §4 sigue definido en el plano original.
Para calcular $h$ se asigna cero a los pesados suprimidos.
La clase por $o$ da cero.
Si $z_j,z_k$ son las parejas originales de $x,y$, el máximo es $q+j-1$, incluso si $j=1$.
Al quitarlo junto con el cero del cruce queda
$$
                            \{i-1:1\le i\le q,\ i\ne j\}
$$
con $k-1$ aumentado en una unidad.
Se recuperan ambas parejas como en el §4.
La diferencia de partes livianas sigue siendo a lo sumo dos, así que $T=4$ basta para excluir dos primeros centros livianos.

En el paso del §5 el centro pesado $p$ está en una sola de $r,s$.
Se necesita una clase no vacía en esa recta por el §2.
Esa clase tiene cero livianos.
En cualquiera de las otras rectas por $p$ hay $q-1$ livianos, con la posible pérdida de uno.
Al comparar esas clases con las posiciones correspondientes en $u$, la diferencia de partes livianas es a lo sumo dos.
Por tanto las partes pesadas coinciden en todas esas comparaciones.
También coinciden en la posición restante por igualdad de los totales pesados.
En efecto, las dos listas cuentan los mismos pesados, pues el segundo centro es liviano.
Quedaría comparar cero livianos con al menos dos, imposible.

## 7. Pesos sin secciones puras

Use el ejemplo del §3 o su variante del §6.
Numere sus $v$ puntos desde cero y llame $a_i$ a sus pesos.
Sea $n$ la masa total.
Use los nuevos pesos
$$
                          a'_i=n2^v a_i+2^v-2^i.
$$
Por [Rigidez de las pilas virtuales](SECCIONES_PURAS.md), §§1 y 5, una pila virtual con espesores que certificara la serie de los nuevos pesos produciría una pila real para los originales.
Los §§5 y 6 excluyen esa posibilidad.
Así, para los pesos $a'_i$, cualquier certificado debe tener alguna sección impura en cada eje.
En efecto, tener todas las secciones puras sobre algún eje equivaldría a tener una pila virtual con espesores.

Esta consecuencia usa la perturbación indicada.
Las masas 182 y 84 del §1 se refieren a la obstrucción para pilas reales.

## 8. Control

El [programa](control_dos_rectas_pesadas.py) produce el [registro](dos_rectas_pesadas.log).
El control no interviene en la demostración.
Usamos Python 3.12 con aserciones activas.

Construimos los planos sobre los cuerpos de cinco y siete elementos a partir de vectores normalizados de tres coordenadas.
Para cada pareja ordenada de centros livianos probamos si se pueden ordenar sus masas para que las diferencias de prefijos de igual longitud sean cero o uno.
El centro siguiente pierde el punto del primero.
El programa retira una parte de cada lista en cada paso.
Como la diferencia de masas totales es uno, las listas restantes determinan la diferencia de prefijos ya retirados.

Para un paso de pesado a liviano probamos todas las elecciones de ambos centros y del posible liviano borrado antes.
En este caso pedimos que las diferencias de prefijos sean cero o uno módulo $T$.
Esto cubre cualquier subconjunto de pesados ya borrados.
Basta contar livianos por clase.
Si una clase del centro pesado quedara vacía, el §2 ya descartaría el paso.
Incluso al conservar las $q+1$ posiciones, el programa no encuentra órdenes de partes que pasen la prueba modular.

| Orden del plano | Masa | Inicios con dos livianos | Pasos de pesado a liviano por residuos |
|---|---:|---:|---:|
| 5 | 182 | 380 | 4400 |
| 7 | 394 | 1722 | 26460 |

No hubo coincidencias en ninguno de los cuatro grupos de pruebas.

Para la restricción a 26 puntos probamos los 380 comienzos con dos livianos.
También probamos los 76 800 pasos potenciales de pesado a liviano, contando por separado cada subconjunto de pesados presentes que incluye el centro pesado.
Descartamos por el §2 los casos con menos de seis clases en ese centro.
En los demás probamos directamente las diferencias de prefijos sin reducir módulo $T$.
No hubo ningún paso compatible.
