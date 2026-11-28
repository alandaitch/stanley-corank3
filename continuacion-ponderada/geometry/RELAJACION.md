# Descomposición exacta al relajar rectas

Sea S la simplificación y sean arbitrarios sus pesos positivos.
Escribimos U para el uniforme de rango tres sobre los mismos puntos ponderados.
Se conservan las clases paralelas al pasar de S a U.
Para cada recta L con al menos tres puntos, sea \(U_L\) el correspondiente uniforme ponderado restringido.
Denotemos por W el peso total y por \(w_L\) el suyo.
Entonces
\[
 H_U(t)-H_N(t)=\sum_{|L|\ge3} t^{W-w_L} H_{U_L}(t).
\]

**Prueba.** Un subconjunto genera U si toca tres clases distintas.
Si además no genera N, sus clases están en una recta única de S.
Dentro de esa recta genera \(U_L\).
Recíprocamente, cada generador de \(U_L\) pertenece a esa diferencia.
Las familias son disjuntas por unicidad de la recta.
La expansión de Tutte por generadores da la suma de polinomios.
La normalización por el peso total aporta \(t^{W-w_L}\).

## Intento de realizar la resta mediante cajas

Fijemos un orden \(p_1,\ldots,p_m\); sea \(s_i=\sum_{j\le i}a_{p_j}\).
Los dos cortes \(1\le i<j<m\) determinan tres intervalos.
Sus pesos son las anchuras de una caja pura.
Eliminamos cajas indexadas por pares de puntos no mínimos de una misma recta.
Esos pares se identifican con los puntos posteriores a los respectivos cortes.
Cada recta de q puntos elimina \(\binom{q-1}{2}\) esquinas.
Así se obtiene el tipo correcto en cualquier orden.

En Fano, sus siete triples son \(\{i,i+1,i+3\}\), módulo siete.
Con pesos \(1,2,4,8,16,32,64\) fallan los 5.040 órdenes.
El script `nbc_fingerprint.py` certifica el fallo comparando numeradores en un cuerpo finito.
Una discrepancia modular prueba desigualdad de polinomios enteros.
Los dos conteos del orden natural están en `relajacion.log`.
No falla el tipo. Falla un coeficiente anterior.
Para los pesos desde uno hasta siete, dos órdenes funcionan por enumeración directa.
La familia propuesta resulta demasiado rígida para resolver los pesos generales.
