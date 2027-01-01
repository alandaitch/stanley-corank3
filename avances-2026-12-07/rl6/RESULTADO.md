# Recta liviana con seis exteriores en posición general

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema RL6g, por cómputo.** Sea `N=L∪R` simple de rango tres, donde `L` es una recta y `R` consta de seis puntos sin ternas colineales. Si cada anfitrión de una secante de `R` pesa a lo sumo el menor peso exterior, hay una pila anidada de recta fija en un eje. Los pesos y la cantidad de puntos libres son arbitrarios. Esto prueba la Conjetura A literal en ese régimen.

| Patrones completos etiquetados | Certificado por patrón | Control independiente |
|---|---|---|
| 244.132 | Un solo orden de borrado y de lugares para toda la cámara | Verificación entera por rayos y vértices |
| 2 | Unión de 10 y de 33 pilas, respectivamente | Dos consultas de cajas con resultado `unsat` |
| **244.134** | **Todos cubiertos** | **Censo independiente coincidente** |

La [muestra de diciembre, §6](../../avances-2026-12-05/recta-liviana/RESULTADO.md) había certificado 597 de 600 cámaras ensayadas. El método de abajo permite resolver casi todas por aritmética entera sin consultar al solver.

## Los núcleos y sus testigos

En una pila de recta fija se borran los exteriores en un orden `σ`. En cada fila se ordenan las clases según un mismo orden `ω` de los lugares de la recta. Cada lugar lleva una masa de base `h` y las fichas exteriores que le corresponden en esa fila. Por homogeneidad normalizá el exterior más liviano a uno. Cada base de anfitrión pertenece a `[0,1]`.

Al pasar de una fila a la siguiente, la masa baja en el peso `δ` del pivote siguiente. Sea `u` un lugar de la fila anterior. Su clase empieza en `l` y tiene masa `h_u+t`, con `t` el peso de sus fichas. El [Lema de núcleos, §6.11](../../avances-2026-12-04/w2-fichas/RESULTADO.md) prohíbe cortes posteriores en

```
(l, l + h_u + t − δ).
```

En efecto, un corte posterior carece de testigo si el intervalo cerrado que va desde ese corte hasta él más `δ` cabe estrictamente entre dos bordes anteriores consecutivos. Los bordes extremos tampoco pueden servir porque el corte pedido es propio. Si `t+1≤δ`, el núcleo es vacío. Esto cubre todos los lugares sin ficha.

**Lema del lugar vecino.** Para cada `u` con ficha, elegí un lugar `v` de la fila siguiente. Sea `z` el peso de sus fichas. Sea `E` la diferencia de masa de fichas entre el prefijo estricto anterior a `u` en la primera fila y el prefijo estricto anterior a `v` en la otra. Se numeran los lugares por posición en `ω`. Alcanza con que, siempre que `t+1>δ`,

```
E ≥ max(0,v−u),        δ + z − E − t ≥ max(0,u−v).
```

*Prueba.* La diferencia de masas de base entre el segundo prefijo y el primero es a lo sumo `max(0,v−u)`. Luego la clase de `v` empieza a más tardar en `l`. Para los prefijos que incluyen ambos lugares, la diferencia de bases en sentido contrario es a lo sumo `max(0,u−v)`. La segunda desigualdad dice que la clase de `v` llega al menos hasta el final del núcleo. Ningún corte de la fila siguiente entra en él. ∎

En los certificados basta `v=u` o un vecino inmediato. Cada testigo sirve para toda la cámara. Un lugar puede usar testigos diferentes en filas diferentes. Permitir el vecino es importante porque las masas de base ya se cancelan salvo en una posición.

## Aritmética del barrido

Etiquetá los puntos por pesos `x_0≥…≥x_5=1`. Las variables son las cinco brechas no negativas `q_j=x_j−x_{j+1}`. Si el pivote siguiente tiene índice `d` y la ficha de `u` índice `i`, la condición de activación es automática para `d≥i`. Para `d<i` queda `q_d+…+q_{i−1}<1`. Al verificar desigualdades débiles podemos tomar el cierre.

Para probar `c+Σ b_j q_j ≥ m` en ese dominio, todos los coeficientes fuera del tramo acotado deben ser no negativos. Dentro basta probar el origen y cada vector unitario del tramo. En el programa se guarda la holgura `c+min(0,min b_j)` sobre ese tramo o un valor negativo si falla. Los coeficientes de brechas son las sumas parciales de los coeficientes de los pesos. Solo hay enteros pequeños.

**Enumeración.** Cada par de exteriores tiene un anfitrión en el patrón completo. Las fibras de este mapa son emparejamientos. Para los 15 pares `01,02,…,05,12,…,45` en orden lexicográfico, se prueba cada letra ya usada disjunta en extremos y una letra nueva. Las letras se asignan por primera aparición. Esto enumera una vez cada partición. El orden fijo de pesos ya representa todas las cámaras por reetiquetado, incluidos los empates.

[El motor en C++](barrer.cpp) recorre órdenes de borrado y construye `ω` por prefijos. Los lugares usados y el último lugar determinan las masas de fichas acumuladas y los testigos que todavía se necesitan a la derecha. La búsqueda puede descartar prefijos. Para la prueba solo se necesitan las pilas emitidas. El cómputo con tope de 60 segundos terminó con 253.518 órdenes de borrado ensayados. En [general.ok.xz](general.ok.xz), cada línea da la partición, `σ` y `ω`. [Huellas de los archivos](huellas.txt).

Las dos cámaras restantes son `abcdecdebeadbac` y `abcdecdebeafbac`. [El programa](dos.py) usa la búsqueda de RL5 y el criterio exacto de todos los cortes. Se piden pesos positivos, ordenados en el exterior, con cada anfitrión acotado por `x_5`. La negación simultánea de las regiones de [las pilas guardadas](dos.json) dio `unsat` en ambas. El [segundo verificador](../revision6/verificar_dos.py) repitió la cobertura por cajas, admitiendo incluso bases nulas.

## Regreso a la geometría original

Un par sin anfitrión recibe un lugar propio de peso cero. Un punto libre se pone al principio de todas las filas con su peso verdadero. Los nuevos cortes tienen testigos iguales y los demás se trasladan por la misma cantidad. Suprimí las clases vacías, conservando el lugar virtual de cada par ausente cuando lleve ficha. Todo corte numéricamente interior sobrevive y la diferencia de masas conserva su ventana. Es también el argumento de [restricción](../restricciones.md). Se conserva la recta original de al menos dos puntos. Esto concluye la prueba. ∎

## Controles y reproducción

La [revisión independiente](../revision6/) enumeró las particiones desde cero, comprobó las clases y los testigos de las 244.132 pilas, y cotejó que las claves de las otras dos fueran exactamente las faltantes. [Registro del censo](../revision6/gp6_universales.log) y [registro de las uniones](../revision6/gp6_uniones.log). Las dos uniones dependen de Z3. La parte entera se puede revisar sin él.

Desde la raíz, con `W` para las salidas y `COLA` para el programa de la cola. Usá un prefijo de salida nuevo. El motor toma como argumentos el prefijo, el número máximo de órdenes por cámara y el tope en segundos.

```sh
python3 "$COLA" --gb 1 --nombre compilar -- clang++ -std=c++17 -O3 avances-2026-12-07/rl6/barrer.cpp -o "$W/barrer"
python3 "$COLA" --gb 1 --nombre barrer -- "$W/barrer" "$W/general" 720 60
python3 "$COLA" --gb 1 --nombre dos -- python3 -B avances-2026-12-07/rl6/dos.py "$W/general.pend" "$W/dos.json"
```

Una búsqueda nueva puede elegir otras pilas en las dos cámaras. Para verificar la entrega se usan los archivos depositados.
