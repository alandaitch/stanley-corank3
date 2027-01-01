# Revisión independiente de los rectángulos por rectas

25 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.
No hay prueba general. Ningún humano revisó este texto.

Nota revisada [Rectángulos por rectas](RECTANGULOS_POR_RECTAS.md).
Terminé el [programa propio](revision_rectangulos_por_rectas/control.py) y el
[registro propio](revision_rectangulos_por_rectas/control.log) antes de consultar el programa del autor.

## 1. Primera lectura

**Suficiencia.**
Los bloques del tablero están dispuestos por columnas de alturas decrecientes.
Los huecos en el triángulo completo corresponden a las parejas dentro de cada punto.
En el hueco de $i$, la columna de índice local $u$ tiene altura $a_i-1-u$.
Su etiqueta vale
$$
 c_{i-1}+u+1+n-c_i+a_i-1-u=n.
$$
La monotonía se extiende porque el tablero es un ideal y las demás etiquetas no superan $n$.
Por el balance (1), el número de rectángulos es $\sum_L(|L|-1)$.
Esto da los términos constantes de la contribución rectangular.
Los términos restantes se leen directamente de (1).
El perfil coincide con [Abanicos y piezas de Ferrers](ABANICOS_FERRERS.md), §§5–6.
Se obtiene la serie matroidal completa.

**Bosque.**
En la igualdad de listas de masas, cada puesto de recta tiene que recibir un rectángulo.
Una recta no puede recibir un punto porque la representación de cualquier subconjunto es única.
Cada rectángulo recibe exactamente dos hijos.
Los caminos ascendentes terminan en raíces por crecimiento estricto de la masa.
Al expandir una raíz en hojas se obtiene precisamente el conjunto de puntos de su recta.
Por tanto una pareja de puntos aparece en una sola bifurcación.
Es la de su primer ancestro común en el árbol de su recta.

**Orientación.**
En un corte vertical del bloque $i$, las alturas suman $n-c_i$.
Sus conjuntos de puntos son una partición de la lista posterior a $i$.
Esto vale para cada columna unitaria atravesada.
Por tanto cada $q$ participa como punto del hijo derecho en exactamente $c_{q-1}$ columnas.
El recuento alternativo suma una vez cada peso orientado hacia $q$.
La unicidad iguala esos puntos con todos los anteriores a $q$.
De aquí se deduce el orden de cada bifurcación.
El argumento no requiere que los bloques de la recta sean intervalos del conjunto global.

**Transporte.**
Un corte horizontal da la partición análoga de los puntos anteriores.
Así cada extremo horizontal y vertical corresponde a una suma de subconjunto.
Las coincidencias de exponentes en la identidad bivariada son coincidencias de las etiquetas.
Por ello se preservan todos los coeficientes al sustituir pesos, incluso con nuevos empates.
La igualdad de series de celdas implica recubrimiento y disjunción para los nuevos pesos.
Al anular pesos se descartan piezas de ancho o altura cero.

En particular, en cada rectángulo la suma de sus extremos superiores no supera el total.
Esto vale para cualquier elección positiva de pesos.
La repetición de un mismo punto en los cuatro conjuntos sería imposible al aumentar solo ese peso.
Resulta la disjunción por pares de $X,P,Y,Q$.

**Monotonía y descenso.**
Las comparaciones de contacto bastan por cadenas de celdas vecinas en el tablero.
En la especialización del §5 verifiqué el cambio de monotonía.
Para $(1,1,1,4)$ las etiquetas en las celdas vecinas $(0,2),(1,2)$ son siete y seis.
La desigualdad falla.

En el descenso, cada extremo es suma de subconjunto y cada etiqueta también.
Las perturbaciones de esos subconjuntos son no negativas y menores que la escala.
Tomar partes enteras recupera cada dato.
Para cada celda descendida, las coordenadas elegidas arriba son crecientes en ambos índices.
Por tanto se pueden comparar directamente etiquetas sin transportar los contactos.
Esto prueba la conservación de la monotonía en ese descenso.

## 2. Control propio

Tomé cuatro puntos con pesos $63,62,60,56$.
El total $241$ requiere exactamente cuatro sumandos y la expansión binaria fuerza unicidad.
Probé las cinco geometrías etiquetadas, incluyendo cada orientación de cada árbol.
Para elegir la primera celda libre recalculé las franjas desde los rectángulos ya puestos.
En cada una busqué el fin del prefijo cubierto.
Usé todas las piezas aún disponibles para cubrir ese primer hueco.

| Terna larga con índices desde cero | Bosques | Recubrimientos | Monótonos iniciales |
|---|---:|---:|---:|
| Ninguna | 64 | 39 | 36 |
| 012 | 96 | 19 | 14 |
| 013 | 96 | 15 | 9 |
| 023 | 96 | 15 | 12 |
| 123 | 96 | 19 | 19 |

Verifiqué la orientación y la disjunción de etiquetas.
Para cada recubrimiento probé los 81 vectores de pesos en $\{0,1,2\}^4$.
Los 8667 transportes cubrieron exactamente sus respectivos tableros.
En los casos positivos comparé la monotonía por contactos con todas las parejas comparables de celdas.
Hubo 1600 casos monótonos para esos pesos.
En cada uno enumeré los monomios del certificado.
El numerador coincidió con la suma independiente por soportes generadores.
También verifiqué 1444 descensos desde las perturbaciones monótonas.
En cada celda comprobé la fórmula de la etiqueta descendida.

## 3. Segunda lectura

Revisé el [programa del autor](control_rectangulos_por_rectas.py) y el
[registro](rectangulos_por_rectas.log).
El recorrido de la nota usa masas iniciales distintas de las mías.
Para cuatro puntos coinciden los totales de 448 bosques, 107 recubrimientos y 90 monótonos.
Para cinco puntos el recorrido restringe las orientaciones al orden del tablero.
La actualización de los intervalos libres conserva la altura ocupada y la altura del tablero.
La verificación de (2) es bivariada y exacta.

Reproduje ambos registros sin diferencias.
La segunda lectura no dejó observaciones pendientes.
Conforme como resultado candidato a mano.
Queda abierta la existencia de una colocación monótona en general.
