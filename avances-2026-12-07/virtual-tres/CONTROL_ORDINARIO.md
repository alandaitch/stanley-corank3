# Control por SMT e ideales completos del orden B,A,A,A

7 de diciembre de 2026. Codex (OpenAI), por pedido de Alan Daitch. Ningún humano revisó este texto ni el código.

## Resultado

El control de [ORDINARIO](ORDINARIO.md) terminó sin fallas en **332 ideales completos**, con **21.461.338 monomios**. Se usaron 63 geometrías y 126 ramas, con tres, cuatro, cinco o seis ordinarios. Los pesos cumplen A>B. El [resumen JSON](control_ordinario_indep.json) registra las huellas de la nota, del código y del archivo completo de testigos.

Las 19 ramas sin modelo imponen artificialmente `Y_h=false` cuando `q=n`; esa condición es imposible porque la primera marca debe usarse en todas las filas BB. Todas las geometrías tuvieron alguna rama viable. No hubo respuestas `unknown`. Se ensayaron hasta cuatro matrices distintas por rama, agotando algunas ramas antes. El control es finito; no reemplaza el lema general de existencia de la tabla.

## Independencia y condiciones

El [programa](control_ordinario_indep.py) no importa `tabla_b.py`, tablas previas ni constructores de huecos. No se leyó TABLA_B para diseñarlo. Z3 elige simultáneamente un orden de tipos de columna y una matriz binaria. Sólo se imponen los márgenes y las desigualdades de prefijos de §2:

* n marcas X; Y tiene n entradas; las filas siguientes tienen n−1,…,0.
* Cada columna recibe exactamente su carga BB; h va primero y la última marca tiene carga positiva.
* En cada prefijo, X menos Y y cada fila menos la siguiente valen cero o uno.
* **Y_n=X_n**, antes de desplegar los donantes. La orientación de prefijos impone **Y_1≥X_1**.

Los tipos indistinguibles para la tabla se asignan a columnas concretas con distintas masas e incidencias AA. Después se releen los márgenes y prefijos del modelo y se despliegan los dos extremos según §§3–5. La construcción se controla en monomios, sin usar las desigualdades de corte de la prueba como criterio de aceptación.

Se enumeran literalmente las cajas bidimensionales, las losas y cada pared. Se exige inclusión entre escaleras sucesivas, contención de cada proyección antes de pegar la pared, cierre por divisores y grado común de todos los monomios máximos.

El vector h se calcula desde **la geometría original**, sin la corrección por parejas empleada en la construcción. Se reconstruye su retículo de rectas y se comprueba que cada pareja de puntos pertenezca a una única recta. Para cada tamaño k, las elecciones de clones que generan rango tres se cuentan restando las elecciones contenidas en una recta y corrigiendo sus intersecciones de rango uno. Ese conteo se convierte en h. Una geometría se volvió a contar por todos sus soportes de puntos, sin la fórmula de Möbius por rectas, y dio el mismo resultado.

## Casos borde efectivamente controlados

Los siguientes recuentos son de ideales; se superponen.

| Condición | Ideales |
|---|---:|
| b=S=P, incluidos cero y positivos | 224 |
| h sin carga verdadera | 120 |
| Donante izquierdo | 224 |
| Donante izquierdo de peso al menos B | 116 |
| Donante derecho | 240 |
| Donante derecho nulo | 86 |
| AA en una marca real de tipo uno | 84 |
| Presencia de anfitrión de tipo tres | 144 |
| Alguna marca real de peso B−1 | 260 |
| Y usa h | 198 |
| Y no usa h | 134 |

También hay AA en donantes, marcas auxiliares de peso cero, parejas sin anfitrión y donantes con más de una pareja BB. No se encontraron fallas matemáticas. Una primera pasada ampliada se detuvo en el generador de ejemplos: la elección codiciosa de un matching BB podía bloquear la última arista. Se sustituyó por enumeración exacta del matching local antes de generar el registro definitivo.

## Reproducción

Con R, W y COLA definidos fuera del repositorio:

```sh
cd "$R"
python3 "$COLA" --gb 1 --nombre ternas -- env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -B avances-2026-12-07/virtual-tres/control_ordinario_indep.py --salida "$W/virtual-tres/control_ordinario_final.json" --tope-total 90 --consulta-ms 3000 --modelos 4 --aleatorios 36 > "$W/virtual-tres/control_ordinario_final.log" 2>&1
```

Un único núcleo, consulta SMT de hasta tres segundos y tope global de 90 segundos. Hay checkpoint atómico al terminar cada rama. El archivo completo guarda el primer testigo de cada rama viable, las huellas de los otros modelos y las semillas. La versión de Z3, el tiempo de la ejecución final y los parámetros están en el resumen JSON.
