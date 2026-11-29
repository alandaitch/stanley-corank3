# Intentos fallidos y por qué fallaron

Fecha: 29 de noviembre de 2026. Notación de `RESULTADO.md` de esta carpeta.
"Vivo", "admite", "sostenido" y "cadena universal" están definidos ahí.

## 1. Una clase explícita de órdenes siempre vivos

Meta: una familia flexible de órdenes del primer piso que sirva de hipótesis de inducción.

| Clase | Resultado | Causa de la falla |
|---|---|---|
| E1: bloque del punto más pesado en una punta | Falso. 2 muertos en 15.480 órdenes de AG(2,3). | El segundo bloque más pesado queda pegado al primero. Su zona no se salta. |
| Em: bloque de mayor masa en una punta | Falso. 3 muertos en 21.600 órdenes de AG(2,3). | Igual. |
| E2m: los dos bloques de mayor masa en las puntas | Falso. 9 muertos en 324.000 órdenes de AG(2,3). | El tercer bloque pesado queda en el medio. |
| Valle: masas que bajan hacia el medio | Falso. 32 muertos en 324.000 órdenes de AG(2,3). | Igual. |
| TB: bloques del medio livianos | Sin muertos en 549.606 órdenes. | No existe con tres pares pesados. No cubre los pesos casi iguales. |

Lección: las muestras chicas engañan. E1, Em y E2m no fallaron en Fano. Tampoco en el catálogo de 5 a 8 puntos.
Las fallas aparecieron en AG(2,3) con pesos dispares, a razón de una en diez mil.
Ninguna clase de este tipo salió de un argumento. Todas salieron de mirar órdenes muertos.

## 2. Cierre de clases en un paso

Meta: una clase cerrada bajo "tiene un piso siguiente anidado en la clase".

- E1, Em, E2m y A1 no son cerradas. La unión de E1, Em y TB tampoco. Los números están en `RESULTADO.md`, sección 3.3.
- TB es cerrada en Fano y en el catálogo. No lo es en AG(2,3): 28 de 27.540.
- E1 necesita hasta tres pasos para volver a E1 en el catálogo. No hay una cota visible.
- "Admite" no es cerrada: 36 órdenes de Fano admiten y están muertos.

Causa común: un orden puede admitir un piso siguiente y morir dos pisos después.
"Vivo" no tiene una descripción local. Depende de todos los pisos siguientes.

## 3. Agregar un piso abajo con hipótesis sobre un solo orden

Esquema: la hipótesis da un orden vivo del piso de arriba. El piso nuevo debe cubrirlo.

- La hipótesis no controla el medio del orden de arriba. El piso nuevo no puede cubrir un orden desconocido.
- Prescribir las puntas del orden de arriba no alcanza. Y la hipótesis de puntas prescritas es falsa:
  con primer centro de peso máximo falla en 308 de 24.096 casos de Fano (`exp_puntas_libres.py`).
- Prescribir el segundo centro de peso máximo falla: 168 de 14.000 pares de Fano (`exp_fc2.py`).

Salida: pedir que el piso nuevo cubra todos los órdenes de arriba. Eso es el cubrimiento universal de `RESULTADO.md`, sección 4.

## 4. Cubrimiento universal de nivel 1 para todo primer centro

Meta: para todo `p`, un `q` universal. Todo orden del piso de `q` debe anidar en el piso de `p`.

- Falla en 2,7 % a 3,9 % de los primeros centros. Esos casos tienen cadena universal de nivel 2 o 3.
- Con dos pares hay una condición exacta de pesos (Lema 1′). Falla cuando un par tiene los dos puntos más pesados de los cuatro.
- Con tres pares no hallé la condición.

Boceto sin revisar del caso malo con tres pares. Pares inferiores `{h_i, l_i}` con `h_i` pesados y `l_i` livianos, pesos casi iguales.
Un orden superior que hace entrar `h_1, h_2, h_3` antes que los demás deja tres pares partidos.
Antes de `G` hace falta que los puntos de afuera superen a los de adentro. Después de `G` hace falta otra cosa.
Dos puntos de adentro deben pesar menos que `q` más uno de afuera.
Las dos cosas fallan si los `l_i` son muy livianos. Ese `q` no es universal.

## 5. Pilas de líder: reglas para la permutación

| Intento | Resultado | Causa |
|---|---|---|
| `σ = (p, resto decreciente)` | Falla en 52 de 3.000 instancias de Fano y en 100 de 1.000 de AG(2,3). | Los compañeros livianos adelantados bajan las sumas parciales del piso superior. |
| Dos o tres puntos libres y resto decreciente | Falla en 41 y en 1 de 600 instancias de AG(2,3). | La cabeza de `σ` no es casi decreciente. |
| Resto creciente | Falla casi siempre. | Con centro liviano la ventana es angosta. Los tamaños de los prefijos deben coincidir. |
| Voraz desde la cola, sin retroceso | 1 falla en 300 instancias de AG(2,3). | Una cola buena puede ser un callejón. |
| Insertar un punto en una permutación buena de `N − x` | Sirve en 63 % a 75 % de los casos. | Quitar un punto cambia todos los pisos de abajo. |
| Primer centro prescrito | 6 fallas en 31.571 pares. | La forma de líder es más rígida que V2. |
| Normalizar una pila a forma de líder con el mismo orden de borrado | Falso. En Fano, 4.398 de 35.017 órdenes de borrado con pila. | El orden de líder fija los bloques. No siempre anida. |

## 6. Órdenes semiordenados

Un orden es semiordenado si cumple esto. Cada bloque tiene un representante. Los bloques van por peso decreciente del representante.
Probé R1 con primer centro libre (`exp_semi.py`). No hay pila en 11 de 2.000 instancias de Fano. Tampoco en 8 de 500 de AG(2,3).
Causa: los sueltos quedan atados a su peso. A veces un suelto debe ir antes de un par más pesado. Así cambia la fase.

## 7. Pesos casi iguales

- **Todos los órdenes vivos.** En Fano y AG(2,3) no hubo órdenes muertos. En el catálogo hay 150 en 1.775.784.
  El enunciado "todo orden admite" es falso. Los muertos tienen sueltos que fijan el orden superior.
- **Cadena en fase.** Sin sueltos, el anidamiento es una cadena de sumas parciales (Proposición 4). El peso del centro no cuenta.
  En un sistema de Steiner la cadena en fase dura dos transiciones. El cuarto centro crea sueltos de más en el piso superior.
  Cuenta: en fase hace falta que la cantidad de rectas completas por el centro no baje. El cuarto centro tiene 0 y el tercero tiene 1.
- **Tres emparejamientos.** La cadena `B ≤ C ≤ D` de la Proposición 4 puede no existir.
  Ejemplo de la causa: `B` y `D` emparejan pesado con liviano y `C` empareja pesado con pesado. Ningún orden de `C` queda entre las dos curvas.
- **Órdenes alternados.** Tomá pisos pares crecientes con `G` primero y pisos impares decrecientes con `G` último. Son coherentes entre sí.
  Fallan porque piden centros en el bloque más liviano. Con centro liviano las condiciones de tamaño son estrictas.

## 8. Errores propios corregidos

- **Primer centro prescrito en `lider.py`.** La primera versión dejaba al punto prescrito dentro de la cola inicial.
  Contaba como éxito una permutación con otro primer punto. Lo corregí y repetí las corridas.
  La afirmación "pila de líder con todo primer centro" pasó de evidencia a falsa.
- **Generador de pesos `casi`.** Fallaba con 14 puntos o más. Lo cambié. Cumple (CI) para todo tamaño.
- **Clase E1.** La di por buena con muestras de Fano y del catálogo. La muestra de AG(2,3) la refutó.
- **Corolario 2.** Lo había llamado "clase nueva". Si (H) vale con primer centro `p`, el Teorema B ya lo cubre.

## 9. Límites de cómputo

- La cola de la Mac estuvo llena toda la sesión. Mis corridas encoladas no arrancaron. Corrí lotes livianos con prioridad baja.
- Las corridas de pilas de líder en STS(19) y STS(21) no terminaron. Las detuve al cierre.
- `exp_uc_k.py` enumera todos los órdenes de cada piso. En STS(15) solo corrió el nivel 1, en 9 casos.
- `pisos.py` decide "vivo" con memoria por estado. Sirve hasta 10 puntos. Más arriba usé el buscador de `avances-2026-11-28/casi-iguales`.
- El ascenso de colinas contra FC en el catálogo de 9 puntos no terminó.

## 10. Ternas dañinas en el régimen lexicográfico

Marco: Teorema 7 de `RESULTADO.md`. Una terna dañina pone al punto más pesado del piso superior dentro de `G`.
Los dos pisos comparan entonces prefijos del mismo tamaño de dos particiones distintas.

| Intento para los dos pisos de la terna | Resultado | Causa |
|---|---|---|
| Regla A en los dos pisos | Falla en 10 % a 44 % de los primeros centros con terna dañina. | Los dos prefijos son livianos. Ninguno contiene un punto que decida. |
| Bloque del punto más pesado restante segundo en el piso superior | Arregla la terna. Rompe la transición siguiente. | La transición siguiente compara al compañero inferior de ese punto con su compañero superior. |
| Pisos decrecientes desde la terna hacia arriba | Falla. | Es la regla de líder con resto decreciente. |
| Espejo: `G` último en los dos pisos de la terna | Arregla la terna. Rompe la transición anterior. | El piso de abajo contiene un punto pesado que el prefijo superior no tiene. |
| Fase: un suelto inferior primero y los pares superiores primero | Sirve cuando hay sueltos. | El primer piso de un sistema de Steiner no tiene sueltos. |

Hechos que sí valen: no hay dos ternas seguidas. La terna del primer piso se evita con la elección de `p`.
Falta un análisis de casos de los tres últimos bloques de cada piso. No lo terminé.
`exp_v4_lex.py` busca con R1 y `G` primero. Halla pila con algún primer centro en toda instancia probada.

## 11. Otras hipótesis descartadas

- **Regla alternada con R1** (`exp_alternado.py`). Pisos de una paridad con `G` primero y resto creciente por punto más pesado.
  Pisos de la otra paridad con resto decreciente y `G` último. En el régimen lexicográfico no hay pila en 25 de 1.000 instancias de Fano.
  En AG(2,3) no hay pila en 52 de 500.
- **Nivel 1 con tres pares por rangos** (`exp_tres_pares.py`). Probé los 15 patrones de rangos con `q` más pesado.
  Ninguno da cubrimiento universal con toda partición superior. El mejor sirve en 70 % de los casos.
- **Cubrimiento punto a punto** (`exp_uc_puntual.py`). Cubrir cada unión de bloques superiores no alcanza: falla en 7.145 de 42.000 pares de Fano.
- **UC sin cota de nivel.** Equivale a FC. No es un enunciado más débil.
- **Regla A fuera del régimen lexicográfico.** Con desvíos al azar falla aun sin terna: 1.447 de 4.729 primeros centros de Fano.

## 12. Qué no intenté

- El análisis de casos de las ternas dañinas.
- Una prueba del nivel 1 con tres pares que use la partición superior.
- Una cota del nivel de las cadenas universales.
- La pista de discrepancia de intervalos de `RESULTADO.md`, sección 7.
- Una prueba de la Conjetura TB.
- Rectas de 4 puntos o más.
