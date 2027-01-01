# Revisión independiente de Un plano con varios rayos pesados

26 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Un plano con varios rayos pesados](RAYOS_PESADOS.md) en dos vueltas.
Hice el control propio antes de ver el programa y el registro del autor.

## Primera vuelta. Argumentos a mano

Los §§1–5 son correctos bajo las hipótesis indicadas.
Verifiqué los puntos siguientes.

**Bandas y frecuencias.**
Los residuos de $kq$ módulo $b$, para $0\le k<b$, visitan cada múltiplo de $g=\gcd(b,q)$ en $g$ bloques.
Cada bloque aporta $q$ copias.
Esto confirma (2).
Cuando $2j=b$ y $q$ es impar, $g$ es impar y divide a $b/2$.
En este caso $\Delta_j=q(q-g)$ es par.
En los demás casos de índice central la paridad se sigue de $q$ par.
Todos los pares de longitudes usadas suman $b$.
Por tanto al dividir por $b$ la longitud pendiente, tras sustraer techos y residuos, se obtiene exactamente el número de lugares por repartir.

Para $kq=tb+r$ con $1\le k\le b-2$ y $r>0$, se tiene
$kq<(t+1)b<(k+1)q$.
De aquí salen tanto $L_t=q(b-k-1)$ como la unicidad de la prescripción final en cada banda.
Si no cabe la bajada inicial, $L_t=q$ y el final es no vacío, así que solo puede ocurrir para $k=b-2$.
El índice central se debe contar doble tanto en los períodos como en las bajadas y los finales.
Con esa convención comprobé las cotas de ocupación de la nota.

- Si $q=b$, el máximo es $3(q-1)+2(q-2)=5q-7$.
- Si $q>b$, el par extremo usa a lo sumo $5n+b+q-5\le7q-16$.
  La diferencia con $q^2-q$ vale al menos $(q-4)^2$.
- Los demás pares usan a lo sumo $4n+2b-4\le6q-14$.
  La cota $2q^2/3$ basta y $g<b<q$ implica $q\ge3g$.

Para $b=2$ hay una sola división posible.
Para las demás bandas con lugares libres se puede repetir cualquier valor de la bajada inicial, así que no se impone otra restricción de ocupación.

**Contactos y proyecciones.**
En el primer punto del bloque de $k$ hay que controlar el extremo $kq$.
Si es un múltiplo de $b$, dicho corte ya estaba a la izquierda.
En caso contrario, el último corte de la banda prescrita a la izquierda es $kq+1$ o, con $r=b-1$, el borde de la banda queda en $kq+1$.
La transición por reinicio también usa el borde de la banda.
Esto prueba que el extremo de cada intervalo domina la etiqueta de la celda vecina de la izquierda.
En columnas de índice $x<b$ la condición adicional sobre $q\bmod b$ permite la tercera proyección.
La prueba del teorema solo requiere las dos primeras.

**Orden de centros.**
Hay dos casos en que las primeras $q$ masas se repiten al cambiar de centro dentro de un rayo.
Si todos los rayos posteriores son constantes se repiten de modo inmediato.
En el penúltimo rayo basta ordenar por masa pues cada centro ve exactamente una vez cada peso del último.
Al pasar al último rayo, el máximo marcado puede ir primero en la lista precedente sin alterar ese orden.

En los restantes casos dentro del mismo rayo, el intervalo exigido tiene ancho igual al peso del centro siguiente.
La condición 1 garantiza ese ancho incluso si el orden de las clases cambia completamente.
En el paso entre rayos la clase de unión mide $M_i+d$.
Todo corte nuevo es al menos $d$ porque empieza por una clase máxima.
Para los cortes mayores que $M_i+d$ confirmé las tres pruebas.
En la tercera, tanto el corte buscado como los sucesivos candidatos son múltiplos de $D_i$.
El exceso del primer candidato que alcanza el corte es entonces a lo sumo $M_i$.
El total de la lista anterior supera cada corte propio nuevo en más de $M_i$ y no puede dar una falsa cobertura.

La reposición del cruce por el eje $x$ usa la primera de las dos proyecciones tras permutar.
El traslado de la segunda queda cubierto por los mismos cortes $jb$ y la losa por el corte adicional $m$ cuando $c>0$.
La reposición posterior por el eje $z$ conserva el anidamiento requerido.

## Segunda vuelta. Comprobación independiente y reproducción

El [programa independiente](revision_rayos_pesados/control.py) produjo este [registro](revision_rayos_pesados/control.log).
Calculé las frecuencias por sustracción directa de las longitudes ya reservadas.
En los lugares libres alterné las dos orientaciones de cada par y recorrí las bandas en orden decreciente.
Verifiqué en cada celda el orden con la vecina izquierda, además de comprobar las frecuencias y las proyecciones.
Entre $q=3$ y $q=25$ resultaron 299 pares y 1 021 407 sitios.
Para todos los pares con $q\le12$ comparé también el numerador de la unión de cajas con el del perfil de rectas.

Para planos de órdenes $3,4,5,7$ generé las incidencias, incluidos los puntos del infinito.
Usé un rayo pesado en la recta del infinito y la tabla del cuerpo de cuatro elementos para el caso no primo.
Para cada $b$ probé cinco familias y $c=0,1,q+2$.
Verifiqué las hipótesis de los pesos en cada caso, las masas de las contracciones por las incidencias, las inclusiones de las proyecciones y los grados de los máximos.
Calculé el numerador de la unión de cajas por capas en $z$ y lo comparé con la fórmula de puntos y rectas.

| Orden | Casos | Sitios |
|---:|---:|---:|
| 3 | 30 | 780 |
| 4 | 45 | 2820 |
| 5 | 60 | 7400 |
| 7 | 90 | 30660 |

Releí las pruebas y revisé el programa del autor.
Reproduje los dos registros y no encontré discrepancias ni objeciones pendientes.
