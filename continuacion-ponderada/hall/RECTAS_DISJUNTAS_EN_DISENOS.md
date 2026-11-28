# Varias rectas ponderadas en un diseño de bloques uniformes

Sea un diseño lineal de rango tres S(2,k,v), con k≥4.
Designemos r≥1 rectas completas y mutuamente disjuntas.
Podemos agregarles un conjunto X de puntos exteriores.
Llamemos E a la unión de las rectas designadas y X.
Toda recta restante debe contener a lo sumo dos puntos de E.

**Teorema.** El exterior de E tiene peso común b.
En E los pesos son enteros positivos.
Salvo una, cada recta designada tiene algún punto de peso ≥(k−1)(k−2)b.
Si X es no vacío, algún punto suyo tiene peso ≥(k−2)b.
Entonces el h-vector dual admite un ideal puro.

Así, una sola recta completa admite pesos totalmente independientes.
Esto vale en cualquier diseño S(2,k,v), sin hipótesis numéricas adicionales.

## Conteos de la pared terminal

Escribamos c=k−2, d=k−1 y n=(v−1)/d.
Hay n rayos por punto.
Un punto exterior a cualquier recta ve sus k puntos por rayos distintos.
Por tanto, n≥k.
El conteo de bloques implica que k divide n(n−1).

Eliminaremos primero todas las rectas designadas y después X.
Consideremos el último centro q, después de las demás eliminaciones.
Escribamos m para los rayos cortos de q, con c puntos del fondo.
Los restantes rayos efectivos contienen d puntos.
Los grupos vacíos se descartan.
Sean s los rayos efectivos y N=binom(s,2).
Hay A=binom(m,2) cuadrados cortos, B=m(s−m) mixtos y C=binom(s−m,2) largos.
Los cortos van primero en la composición.
Así todos los rectángulos mixtos tienen ancho d.

Si q pertenece a X, tenemos s=n y m=|E|−1.
Los demás excepcionales determinan m rayos distintos hacia q.
Pongamos U=r binom(k,2).
Las exteriores restantes de tamaño c son A−U.
Cada pareja borrada determina una exterior, salvo las parejas internas de rectas designadas.
Las rectas exteriores de tamaño d son B+rk(k−2).
En efecto, hay m(n−1) incidencias entre borrados y exteriores originales.
Debemos restar dos por cada exterior corta y k por recta designada.
Las exteriores de tamaño k completan el total 2dN/k−r.

Si X está vacío, q pertenece a la última recta designada.
Los otros d puntos de esa recta desaparecieron.
Su rayo desaparece y quedan s=n−1 y m=(r−1)k.
Cada otro punto borrado está en un rayo corto diferente.
Las exteriores cortas provienen de parejas borradas situadas en rayos originales diferentes.
Son A+md antes de descartar las parejas internas de otras rectas designadas.
Estas últimas consumen (r−1)binom(k,2)=md/2 parejas.
Luego las cantidades de exteriores cortas y medianas son

    e_c=A+md/2,      e_d=B+d(s−m).

La segunda fórmula sale de (m+d)s−2e_c−m, contando incidencias originales.
Las exteriores de tamaño k completan el total 2d(N+s)/k−(r−1).

## Construcción del histograma

Usamos Q_l(j)=(l−1−j)^+.
Cada exterior de tamaño l contribuye Q_l al histograma requerido.
Inicialmente marcamos el techo y la derecha de cada rectángulo.
El histograma inicial resulta A(Q_c+Q_d)+2BQ_d+C(Q_d+Q_k).
Usamos los patrones demostrados en [diseños y caps](DISENOS_Y_CAPS.md).
Escribamos Δ_t=(t−1)Q_(t+1)−(t+1)Q_t.
El histograma requerido menos el inicial es λΔ_d+γΔ_c, donde

| Ubicación final | λ | γ |
| --- | --- | --- |
| q en X | (N−U)/k | rk/2 |
| q sobre una recta | (N−ds+m(c+3)/2)/k | −m/2 |

La igualdad sigue comparando los coeficientes de Q_c y Q_k.
El área determina el coeficiente restante.
Los valores de 2λ son enteros, usando k divisor de n(n−1).
En la segunda fila también usamos k divisor de m y s=n−1.
Una λ semientera exige d impar.
En efecto, para k impar el numerador de 2λ es par antes de dividir.
Una γ semientera exige c impar, pues m es múltiplo de k.

Para q en X, apartamos U cuadrados cortos.
Realizamos allí γ aperturas de ancho c, admitiendo una media apertura.
En particular, ceil(γ)≤U.
Abrimos primero las baldosas anchas para realizar λ.
Cada incremento restante consume k cuadrados cortos según el patrón del cap.
Cuando falta una mitad, el patrón consume k/2 cuadrados.
Las P=B+C baldosas anchas dejan demanda de cuadrados cortos

    k max(0,λ−P) ≤ A−U.

Aquí N=A+P y U≤A.

Supongamos X vacío y r≥2.
Ahora s≥m≥k.
En s≥m, la función N−ds es creciente.
En s=m, la expresión N−ds+m(c+3)/2 vale m(m−c)/2≥k.
Por tanto λ≥1.

Para obtener −Δ_c, usamos c−1 cuadrados cortos con ambos bordes marcados.
Ponemos una marca (u,0) en cada uno, para u=0,…,c−2.
El cambio individual es la diferencia de indicadores

    μ_u = 1_[0,u] − 1_[c−1−u,c−1].

Sólo cambian las distancias en la fila inferior.
Allí los sitios hasta u se acercan a ese nuevo extremo.
Sumar los c−1 cambios produce −Δ_c.
Para una media corrección, usamos μ_u=μ_(c−2−u).
Si c es impar, los c−1 índices se agrupan en parejas diferentes.
Así pagamos γΔ_c usando m(c−1)/2 cuadrados.
Caben porque m≥k.

Abrimos las baldosas anchas disponibles y luego usamos el patrón del cap.
Si λ>P, su demanda adicional es k(λ−P).
La capacidad alcanza, pues

    N−m(c−1)/2−kλ = d(s−m) ≥ 0,    A=N−P.

En cada columna corta ordenamos los patrones desde abajo.
Primero van los cuadrados con marcas inferiores adicionales.
Después van los cuadrados con una puerta marcada en su izquierda.
Finalmente van los demás patrones cortos.
Una marca inferior adicional tiene sus dos bordes superiores sellados.
Las puertas y aperturas superiores nunca alcanzan una marca inferior situada debajo.
Ninguna apertura corta sin puerta encuentra puertas izquierdas sobre ella.
Los demás cruces entre baldosas cumplen la prueba del cap.
Así funcionan las distancias globales.

Queda el caso X vacío y r=1.
Aquí m=0 y todas las baldosas son cuadrados d×d.
La corrección es λΔ_d con kλ=N−ds.
Si λ≥0, las N baldosas admiten sus aperturas, incluyendo medias.
Si λ<0, aplicamos las marcas inferiores, ahora con ancho d.
La capacidad (d−1)(−λ)≤N equivale a s≥d.
Ya tenemos s=n−1≥k−1=d.

En todos los casos, cada rincón maximal permanece marcado.
La construcción de [marcas](../raiz/MARCAS.md) produce el ideal del fondo.
La dilatación por b ofrece su proyección en la pared terminal requerida.

## Restauración de los centros

Numeremos las rectas designadas comenzando por la exenta del umbral.
Eliminamos cada recta completa en ese orden.
En cada recta posterior, eliminamos primero un punto q_i cuyo peso alcanza dcb.
Luego eliminamos X, comenzando por el punto x de peso ≥cb.
La reconstrucción recorre el orden inverso.

Agrupemos k partes cb consecutivas por cada recta completamente eliminada.
La pared terminal lo permite, pues todos los rayos cortos son consecutivos.
Las partes sobrantes representan las clases ya eliminadas de X.
Cada transición interior en X convierte una parte cb en cb+w_u.
Los cortes situados después aumentan w_u.
Los anteriores conservan su posición.

Para pasar de X a la última recta, usamos el reemplazo

    (cb,…,cb) de longitud k    →    (cb+w_x, db,…,db) de longitud k−1.

En posición interna jcb, con 1≤j<k, tomamos el corte nuevo

    cb+w_x+db floor((j−1)c/d).

Su diferencia con jcb pertenece a [0,w_x], porque w_x≥cb.
Los demás cortes siguen fijos o trasladados por w_x.

En una misma recta designada crece exclusivamente el grupo de esa recta.
En su primera incorporación se inserta el grupo recién creado.
Colocamos dicho grupo tras las k partes reservadas para la recta precedente.
Los demás bloques reservados conservan su continuidad.
En la primera recta designada, la posición del grupo es libre.

Consideremos la transición desde q_i hacia su recta precedente.
La composición antigua contiene k partes cb seguidas de un grupo de masa D.
Este grupo reúne los d puntos restantes de la recta i, ya restaurados.
Reemplazamos el tramo por k grupos: cb+w_(q_i), luego cb+w_v para cada punto restante.
Los grupos son correctos porque ninguna otra recta contiene tres excepcionales.
Cada uno contiene c fondos además de su punto excepcional.
La masa del tramo aumenta exactamente w_(q_i).
Para sus antiguos cortes jcb, 1≤j≤k, basta el nuevo corte cb+w_(q_i).
Su diferencia pertenece a [0,w_(q_i)] porque w_(q_i)≥(k−1)cb.
Fuera del tramo se conservan ventanas por igualdad o traslación.

La recurrencia de eliminación y contracción construye así las restantes capas puras.
Sus polinomios coinciden con los polinomios matroidales en cada paso. □

**Controles.** El [verificador](rectas_disjuntas_disenos.py) reconstruye las paredes y las composiciones.
Controla las incidencias, las ventanas y cada coeficiente final.
Los 35 espacios incluyen 23 ejemplos con varias rectas y 18 sin X.
Confrontó 452 capas y 1.724.124.748 monomios por conteo graduado. [Registro](rectas_disjuntas_disenos.log)

[Verificador independiente](../geometry/rev_rectas_disjuntas.py) · [Registro sobre diseños genuinos](../geometry/rev_rectas_disjuntas.log)
