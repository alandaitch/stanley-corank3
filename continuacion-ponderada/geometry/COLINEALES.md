# Clases excepcionales sobre una recta

Sea $L$ una recta de una matroide simplificada de rango tres.
Todas las clases excepcionales $p_1,\ldots,p_t$ pertenecen a $L$.
Cada $p_i$ tiene peso positivo $a_i$.
Las demás clases forman un núcleo simple $Q$ de rango tres.
Todas reciben un mismo peso $b>0$, independiente de los $a_i$.
Llamemos exteriores a los puntos de $Q$ fuera de $L$.
Desde cada $p_i$, las rectas distintas de $L$ particionan los exteriores.

**Teorema.** Supongamos que los bloques exteriores de cada $p_i$ tienen hasta tres puntos.
Cada una de las condiciones siguientes basta para obtener un certificado puro.

1. Cada bloque exterior tiene hasta dos puntos, con pesos $a_i$ arbitrarios.
2. Los pesos $a_i$ valen al menos $2b$, excepto posiblemente el último agregado.
3. Las particiones de tamaños exteriores admiten orden por refinamientos sucesivos.
   Los pesos $a_i$ pueden ser arbitrarios.

Los refinamientos comparan tamaños, permitiendo reordenar los puntos independientemente en cada centro.
La partición más gruesa corresponde al primer centro agregado.
No se restringen las rectas de $Q$ que evitan los centros excepcionales.

## El primer centro

Trabajemos inicialmente con pesos unitarios en $Q$. Fijemos el primer centro $p$.
Sea $g$ el tamaño de $Q\cap L$.
Ordenaremos los grupos de la contracción dejando primero ese grupo, cuando exista.
Los demás grupos admiten cualquier orden prescripto.

Primero describiremos una pared con el grupo $L$ al **final**.
Intercambiando ejes horizontales se revierten los grupos y se obtiene el orden deseado.
Si $g=0$, omitimos dicho grupo.
Sea $n=|Q|$, y sea $K$ el tamaño máximo de recta en $Q$.
Pongamos $k=n-K$. Fijando una recta máxima $L_0$, pongamos
$$R_1=\sum_{J\ne L_0}(|J|-2)^+.$$

Si $R_1\ge k$, el primer ladrillo mide al menos dos en cada piso.
Ésta es la propiedad de primera cadena demostrada en PARED_EN_NUCLEO_SIMPLE.md.
En su piso $s$, la pared cumple $y=s-1$ y $x\le n-s-3$.
Para pertenecer a la escalera basta un corte en $[s,n-x-1]$.
Este intervalo contiene $s,s+1,s+2$.
Si $s$ está en un grupo no final, alcanza su corte final.
En efecto, cada grupo anterior al último tiene hasta tres puntos.
El último grupo tiene tamaño a lo sumo $K$, y comienza después de $k$.
Por tanto siempre encontramos un corte.

Si $R_1<k$, el criterio de conos del mismo informe acepta cualquier orden.
En detalle, si $g_*$ es el máximo tamaño de grupo, tenemos
$$\sum_{J\text{ no grupo}}(|J|-2)^+
\le R_1+(K-2)-(g_*-2)^+\le n-g_*-1$$
cuando $g_*\ge3$. Es la hipótesis exacta de los conos.
Cuando $g_*\le2$, toda pared de grado hasta $n-3$ cabe directamente.
Por tanto existe un certificado de $Q$ contenido horizontalmente en la escalera solicitada.
La dilatación reemplaza cada monomio por un cubo de lado $b$.
La escalera dilatada corresponde exactamente a los tamaños de grupo multiplicados por $b$.
Apilando $a_p$ pisos inferiores y trasladando el núcleo obtenemos el primer certificado centrado.

## Transición entre centros

Sean $y$ el centro anterior y $x$ el centro recién agregado.
Ambos están sobre $L$. Denotemos por $v$ el peso previo sobre $L$, excluyendo $y$.
El primer bloque de la escalera anterior pesa $v$, omitiéndose cuando vale cero.
Ahora el primer bloque pesa $v+a_y$.
La suma de todos los pesos exteriores permanece fija.
Tomamos sus cortes relativos desde el principio de los bloques exteriores.
Incluimos el corte relativo cero, excluyendo el extremo final.

Un corte antiguo es $c=v+t$, con $t$ un corte relativo viejo.
Basta encontrar un corte relativo nuevo $u$ tal que
$$t-a_y\le u\le t.$$
En efecto, el corte nuevo $v+a_y+u$ pertenece a $[c,c+a_y]$.
Como los totales difieren en $a_y$, la nueva esquina domina la anterior.
Todas las esquinas quedan cubiertas y procede el pegado.

En la tercera condición, ordenamos las partes nuevas refinando las anteriores.
Conservamos todos los cortes previos, y sirve $u=t$.
Para tamaños uno y dos esta cadena siempre existe.
Ordenamos los centros por cantidad decreciente de pares exteriores.
En todas las composiciones van primero los pares.
Los cortes ausentes son los primeros enteros impares hasta dos veces aquella cantidad menos uno.
Después de multiplicar todas las posiciones por $b$, la inclusión persiste.
Esto demuestra la primera condición.

En la segunda condición, $t$ es múltiplo de $b$.
Las brechas nuevas exteriores tienen tamaño $b,2b$ o $3b$.
El corte precedente $u$ satisface $t-u\le2b\le a_y$.
La condición sólo utiliza el peso del centro ya agregado.
Así se completan las tres demostraciones.

**Consecuencia.** Con $b=1$ basta que todas las clases de peso superior a uno sean colineales.
Se exige además que sus grupos exteriores tengan hasta tres puntos.
No hay cota para la cantidad de clases pesadas, sus pesos ni $|Q\cap L|$.

## Exterior ponderado arbitrario

La transición funciona también para puntos exteriores con pesos individuales arbitrarios.
Supongamos conocido el primer certificado centrado, con el bloque de $L$ al principio.
Para cada nueva escalera, basta conservar todos los cortes exteriores anteriores.
Podemos igualmente emplear la condición $t-a_y\le u\le t$ para cada corte previo.
La demostración de transición anterior no usa uniformidad ni cotas de tamaños.
Queda abierta la existencia general del primer certificado compatible.

## Controles

colineales.py verifica 39 sistemas y 193.436 monomios, incluyendo tres planos proyectivos.
La revisión independiente rev_especiales_tres.py incluye 126 sistemas y 427.635 monomios.

## Planos finitos con una recta ponderada arbitraria

**Corolario.** En cualquier plano proyectivo finito, elijamos una recta $L$.
Asignemos pesos positivos independientes a todos sus puntos.
Los puntos restantes reciben un peso común $b$.
Entonces el dual admite un certificado puro.

**Prueba.** Sea $q$ el orden del plano.
Retiremos inicialmente toda $L$, dejando un plano afín con $q^2$ puntos.
Sus $q(q+1)$ rectas tienen exactamente $q$ puntos.
Así $k=q^2-q$ para la pila simple.
Cada primer centro sobre $L$ reparte el exterior en $q$ grupos iguales de tamaño $q$.
Para $q=2$, toda pared simple cabe directamente.
Para $q\ge3$, cualquier recta exterior máxima puede actuar como principal.
Entonces $R_{q-2}=q(q+1)-1\ge k$.
Por el criterio lateral de PARED_EN_NUCLEO_SIMPLE.md, la pared cabe en la escalera elegida.
En detalle, la primera cadena conserva tamaño mínimo $q-1$ durante los $k$ pisos.
Alcanza todos los cortes necesarios, cuyas distancias sucesivas valen $q$.
La dilatación por $b$ conserva la inclusión.

Agreguemos ahora los puntos de $L$ en cualquier orden.
Después del primer centro, empieza el grupo de puntos anteriores sobre $L$.
Cada centro conserva las mismas $q$ partes exteriores de peso $qb$.
Todos los cortes relativos subsisten exactamente.
La transición demostrada arriba permite cualquier peso nuevo.
No se requiere coordinatizar el plano. $\square$

**Versión afín.** La misma conclusión vale para una recta de cualquier plano afín finito.
Al retirar dicha recta quedan $q(q-1)$ puntos.
Hay $q-1$ rectas paralelas de tamaño $q$ y $q^2$ transversales de tamaño $q-1$.
Los grupos exteriores por cada centro tienen todos tamaño $q-1$.
Para $q=3$ esos tamaños ya valen dos.
Para $q\ge4$, tenemos $k=q(q-2)$ y $R_{q-3}\ge q^2\ge k$.
Nuevamente el criterio lateral admite el primer centro, y los cortes relativos se conservan.
Para $q=2$ el plano afín es $U_{3,4}$, con certificado uniforme ponderado.

**Un punto excepcional exterior adicional.** En el caso proyectivo, elijamos $p\notin L$.
Permitimos que pese $A\ge(q-1)b$, manteniendo pesos individuales arbitrarios sobre $L$.
Primero formamos el plano afín como antes, pero incorporando $p$ al final.
Tras retirarlo, quedan $q^2-1$ puntos y otras tantas rectas máximas de tamaño $q$.
Para $q\ge4$, sobran rectas máximas en el criterio lateral para grupos de tamaño $q-1$.
En efecto, $R_{q-3}\ge2(q^2-2)\ge k$.
Para $q=2,3$, esos grupos tienen hasta dos puntos y cualquier pared cabe directamente.
Al incorporar $p$, la escalera tiene $q+1$ partes idénticas de peso $(q-1)b$.

Para el primer centro sobre $L$, comenzamos con la parte que contiene $p$.
Su peso vale $A+(q-1)b$ y las siguientes $q-1$ partes pesan $qb$.
Un corte anterior vale $c=s(q-1)b$, con $1\le s\le q$.
Para $s=1$, el primer corte nuevo vale $c+A$.
Para $s\ge2$, usamos el nuevo corte de índice $s-1$.
Este supera a $c$ en $A-(q+1-s)b$, entre cero y $A$.
Por tanto las dos escaleras anidan.
Cada siguiente centro de $L$ tiene exactamente las mismas partes exteriores.
Volvemos a aplicar la transición por cortes relativos.
La revisión independiente confirmó los índices extremos.
plano_recta_y_punto.py verificó 12 instancias y 226.106 monomios.

plano_recta.py comprueba también cinco planos del corolario principal, hasta orden once.
Para los cuatro primeros reconstruye el ideal completo, con 163.821 monomios acumulados.
