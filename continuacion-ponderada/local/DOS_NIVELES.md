# Dos pesos y rectas que contienen varias clases pesadas

Sea $S$ un espacio lineal de rango tres. Particionemos sus puntos en $H$ y $U$.
Los puntos de $H$ pesan $A\ge2$. Los puntos de $U$ pesan uno.

**Teorema.** Supongamos lo siguiente.

1. Cada recta con al menos dos puntos de $H$ tiene hasta tres puntos.
2. Cada recta con exactamente un punto de $H$ tiene hasta $A+1$ puntos de $U$.
3. Podemos elegir $p_0\in H$ cuyas rectas tienen hasta tres puntos de $U$.

Entonces existe un certificado puro para el dual.
Las rectas contenidas en $U$ pueden tener cualquier tamaño.
Se permite multiplicar todos los pesos por un entero positivo común.
Cuando $H$ está vacío, se aplica el resultado del dual simple.

Para pesos uno y dos, la tercera condición se deduce de las otras.
En particular, todo espacio con rectas de hasta tres puntos admite cualquier asignación binaria.

**Prueba.** Formemos un grafo sobre $H$.
Unimos $u,v$ si su recta también contiene un punto de $U$.
Por la primera hipótesis, esa recta contiene exactamente esos tres puntos.

Agregamos los puntos pesados al conjunto inicial $U$.
Empezamos con $p_0$.
Luego elegimos un vértice con mínimo número de vecinos ya agregados.
Llamemos $m_x$ a ese número al elegir $x$.
La sucesión de valores $m_x$ no decrece.
En efecto, los grados hacia el conjunto agregado sólo pueden aumentar.
Además, cualquier candidato restante ya tenía al menos el mínimo anterior.
El primer valor vale cero para cualquier elección de $p_0$.

La escalera de cada contracción tiene grupos de los siguientes tipos:

- dos pesados, de peso $2A$;
- un pesado aislado, de peso $A$;
- un pesado y un liviano, de peso $A+1$;
- solamente livianos, con peso hasta $A+1$.

Esto sigue de las dos primeras hipótesis, incluso antes de completar todas las inserciones.
Salvo en el primer pegado, usamos los tipos en el orden indicado.
Dentro de cada tipo se permite cualquier orden.

Primero construimos un certificado en la primera etapa de rango tres con centro pesado.
Si $U$ ya tiene rango tres, sus pesos son unitarios.
En la contracción por $p_0$ todos los grupos tienen tamaño hasta tres.
El teorema PARED_EN_NUCLEO_SIMPLE proporciona el certificado inicial mediante pegado.
Su orden de grupos puede ser cualquiera que suministre ese teorema.
En este paso no hay grupos con pesados anteriores.

Si $U$ tiene rango menor, esperamos la primera inserción que alcanza rango tres.
Antes de ella, todos los puntos presentes están sobre una misma recta.
El centro nuevo queda fuera de esa recta.
Por tanto su contracción conserva la matroide exterior de rango dos.
Tomamos el producto de la escalera correspondiente con una columna de altura $A$.
Este producto tiene el polinomio correcto por suma directa.
Elegimos el orden de tipos antes indicado.
No se requieren certificados para las etapas anteriores de rango menor.

Consideremos dos centros sucesivos $y,x$, una vez construido el primer certificado.
Su proyección horizontal coincide con la escalera del primer piso, centrada en $y$.
Escribamos $t$ para los pesados presentes antes de agregar $y$.
En la contracción de $y$, exactamente $m_y$ de ellos forman un grupo mixto.
Los otros $t-m_y$ pertenecen a grupos puramente pesados.
Por tanto, el prefijo puramente pesado tiene ancho $A(t-m_y)$.
Sus cortes son todos múltiplos de $A$.
Esto vale también en el primer pegado sobre $U$, pues entonces $t=m_y=0$.

Al agregar $x$, existen $t+1$ pesados anteriores.
Entre ellos, $m_x$ quedan en grupos mixtos.
Si $q$ grupos nuevos tienen dos pesados, entonces
$$2q\le t+1-m_x.$$
Esos grupos ocupan las primeras $q$ posiciones.

Sea $V$ el peso total exterior a $x$.
Un corte antiguo $c$ satisface $1\le c\le V-A-1$.
Para cubrir su esquina necesitamos un corte nuevo en $[c,c+A]$.
Los extremos $0,V$ quedan fuera de esa ventana.
Dentro de una brecha de longitud hasta $A+1$ resulta imposible perder todos los cortes.
La única brecha mayor tiene longitud $2A$.
Si empieza en $2Aj$, los únicos $c$ prohibidos son
$$2Aj+1,\ldots,2Aj+A-1.$$
Esta lista carece de múltiplos de $A$. Para cualquier bloque doble su máximo satisface
$$
 2Aq-A-1\le A(t-m_x)-1\le A(t-m_y)-1.
$$
Todas las posiciones prohibidas quedan dentro del prefijo puramente pesado antiguo.
Ninguna era un corte. Esto prueba la cobertura buscada.
Para $q=0$ no hay posiciones prohibidas.

Así la nueva escalera contiene la proyección del certificado previo.
Apilamos $A$ copias suyas y colocamos encima el certificado.
El criterio de eliminación y contracción verifica divisibilidad, pureza y polinomio.
La inducción incluye todos los puntos.
La dilatación por cubos prueba la afirmación con factor común. ∎

## Comparación con los pisos delgados

Consideremos el plano de Fano, dejando unitarios los tres puntos de una recta.
Sus otros cuatro puntos llevan peso dos. Hay siete rectas y tres rectas por punto.
El presupuesto de los pisos delgados vale $b'=6-4(3-1)=-2$.
La identidad de área impide esos pisos.
El teorema anterior produce un certificado con 104 monomios y vector
$$(1,3,6,10,15,21,22,18,8).$$
Los centros sucesivos ocupan dos pisos cada uno.

minimo_binario.py verificó 756 sistemas, incluidas truncaciones de geometrías binarias hasta 127 puntos.
Reconstruyó 200.561 monomios en los controles de ideal completo.
pesos_dos_niveles.py examinó otros 143 espacios, con 880.201 monomios.
Incluyó centros con más de tres livianos en una recta y pesos pesados hasta seis.
La revisión independiente rev_minimo.py comprobó también el argumento del prefijo pesado.
