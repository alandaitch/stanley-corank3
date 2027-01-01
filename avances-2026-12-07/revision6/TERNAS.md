# Control independiente con ternas colineales

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

La enumeración independiente dio 344.737 patrones completos con al menos una recta de tres o más puntos de R. El verificador C++ confirmó 343.728 certificados universales. Los 1.009 patrones faltantes coinciden exactamente con la lista del barrido principal. La unión de 12.378 pilas de ese lote dio `unsat` en todas las cámaras residuales, con pesos de anfitriones en `[0,1]`. Así se verificó cubrimiento completo por pilas P1. De las 12.378 construcciones, 22 cambian el orden de lugares entre etapas y pertenecen a seis cámaras.

## Incidencias y prueba entera

Por cada letra, los componentes conexos del grafo que forman sus pares deben ser cliques disjuntas. Cada clique es una recta de R alojada en el punto de L correspondiente. Para enumerar, se elige primero una clique que contiene al par libre lexicográficamente mínimo. Se retiran sus pares y se continúa hasta agotar los quince. Se agrupan luego las cliques disjuntas bajo una misma letra, en orden de primera aparición. El procedimiento genera cada geometría con todos sus anfitriones una vez. Las cliques se recuperan de la cadena, así que no hay ambigüedad entre un par y una recta larga.

La desigualdad de los testigos adyacentes de [INFORME.md](INFORME.md) sigue siendo suficiente. Una clase de la contracción puede llevar varias fichas. Se usa su masa exterior total para `t` o `z`, sin cambiar los bordes del núcleo. La clase de L del anfitrión permanece identificada por su letra.

Sea `F(q)` una de las dos desigualdades que se exige no negativa. Es afín en `q_i=x_i−x_{i+1}≥0`. El disparador limita una forma lineal `a·q < K`, con `K` igual al número de fichas de la clase anterior, siempre positivo. Se revisa sobre el cierre. Sus vértices son el origen e intersecciones positivas sobre los ejes de `a_i>0`. Sus direcciones no acotadas son los ejes con `a_i≤0` y las parejas de índices `i,j` con `a_i>0>a_j`, en proporción `(−a_j,a_i)`.

Para ver que estos controles bastan, si la contribución de las coordenadas de coeficiente positivo excede `K`, se descompone ese exceso emparejándolo con coordenadas de coeficiente negativo. Cada pareja retirada es uno de los rayos mixtos. Quedan las contribuciones negativas sobrantes como rayos coordenados y un punto del simplex no negativo de los índices positivos con presupuesto `K`. El simplex es la envolvente convexa del origen y los interceptos sobre sus ejes. El algoritmo evalúa las formas lineales en estos vértices y rayos sin redondeos.

En los patrones residuales, el verificador por cajas reconstruye cada clique desde sus aristas, intersecta las rectas con los puntos vivos y comprueba la unión exacta de pilas. Acepta un orden de lugares común o un orden por etapa. Acepta el archivo agrupado o un directorio con un JSON por patrón. El modo `--subconjunto` sirve para verificar parciales conforme aparecen.

## Un punto sin pila de recta fija

En `aabcbaddcceedbe` se tomaron los pesos exteriores `(74,67,65,62,59,58)` y los de L `(57,53,57,57,24)`. [diagnosticar_punto.py](diagnosticar_punto.py) reconstruyó todas las contracciones y enumeró los 86.400 pares de órdenes de R y de lugares. Ninguno da pila de recta fija. Sí hay una pila P1 con los borrados `012345`, al permitir que el orden de lugares cambie entre etapas. Sus clases y cortes están en [pasch_punto.jsonl](pasch_punto.jsonl). Los anfitriones son estrictamente más livianos que todos los puntos exteriores.

En las otras cinco cámaras Pasch se repitieron los 86.400 órdenes sobre los vectores de [pasch.cpp](../rl6/pasch.cpp). Cada comprobación dio cero pilas de recta fija y una P1 explícita. Se cubren por recta fija 344.731 cámaras con ternas. En cada una de las seis restantes hay un peso que requiere otra familia para dar una pila de un eje. Los seis controles están en [pasch_seis.jsonl](pasch_seis.jsonl).

## Reproducción

Compilá el mismo verificador del [informe de GP6](INFORME.md). Usá `W` para la carpeta de certificados, `R` para el repositorio y `COLA` para el programa de cola.

```sh
xz -dc "$R/avances-2026-12-07/rl6/colineales.ok.xz" > "$W/revision6/colineales.ok"
xz -dc "$R/avances-2026-12-07/rl6/colineales.json.xz" > "$W/revision6/colineales.json"
python3 "$COLA" --gb 1 --nombre revisar -- "$W/revision6/verificar" "$W/revision6/colineales.ok" --adyacentes --ternas --parcial --faltantes "$W/revision6/colineales.faltantes" --tope 90
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B "$R/avances-2026-12-07/revision6/verificar_dos.py" "$W/revision6/colineales.json" --ternas --faltantes "$W/revision6/colineales.faltantes" --tope-total 1800
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B "$R/avances-2026-12-07/revision6/diagnosticar_punto.py" aabcbaddcceedbe 74 67 65 62 59 58 57 53 57 57 24 --tope 60
```

Registros [ternas_universales.log](ternas_universales.log) y [ternas_uniones.log](ternas_uniones.log).
