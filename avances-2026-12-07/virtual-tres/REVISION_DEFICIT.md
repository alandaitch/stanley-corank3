# Control independiente de DEFICIT

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

[control_deficit.py](control_deficit.py) comprueba el tramo `b<P` de [DEFICIT](DEFICIT.md) sobre geometrías construidas para tener déficit efectivo. Genera incidencias por emparejamientos disjuntos y reserva los anfitriones de ambas paredes antes de completar las demás cargas. Usa Z3 para elegir el orden de columnas y todas las celdas, con sumas de fila, cargas de columna y entrelazado de prefijos. Luego despliega las clases y construye conjuntos de monomios para cada losa. Comprueba cada inclusión, pega las dos paredes por sus proyecciones y verifica clausura por divisores, pureza y conteo por grado. El cálculo independiente de Tutte cuenta todas las selecciones de copias de cada tamaño, resta las colineales por recta y repone las de rango uno que aparecieron varias veces.

Pasaron **45 ideales completos**, con 640.869 monomios en total. Los ordinarios fueron de tamaños 3, 5, 6, 7 y 8, con nueve casos de cada tamaño.

| Condición | Ideales |
|---|---:|
| Déficit en ambos extremos | 36 |
| Déficit en un extremo | 9 |
| Donante pesado en ambos extremos | 23 |
| Solo donantes livianos | 16 |
| Pareja AA liberada en ambas paredes | 6 |
| Ambos extremos de carga real positiva | 6 |
| `A>B` | 16 |

Las cotas de financiación y soporte también pasan por lectura. El déficit se reparte porque la reserva total alcanza `P+Q`. En ambos lados deficitarios, `b′≤Q−1≤P−2` da margen para el exceso del primer grupo donante. Al conservar una pareja BB suelta en su columna de carga uno, el caso par de soporte insuficiente queda excluido. La revisión numérica empieza con déficit positivo. La rama sin déficit y con soporte insuficiente se comprobó por lectura de las cotas.

Reproducción desde esta carpeta, mediante la cola: `python3 -B control_deficit.py --casos 45 --consulta-ms 3500 --tope 100`. El [registro](control_deficit.log) conserva el resumen y cada geometría ensayada por sus pesos, déficits y cantidad de monomios. Las incidencias completas se regeneran con la semilla fija del programa.
