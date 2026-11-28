# Continuación sobre clases paralelas

Una clase paralela agrupa elementos equivalentes de la matroide dual.
Su peso cuenta cuántos elementos contiene.
Una recta puede reunir varias clases.
El objetivo permite cualquier incidencia y cualquier combinación de pesos.

## Familias con demostración

- Cada recta del dual suma hasta cuatro elementos. La cantidad de clases es ilimitada. [Prueba por paridades](local/RECTAS_PESO_CUATRO.md)
- Podemos añadir una clase de tamaño arbitrario a cualquiera de esos núcleos. También podemos multiplicar primero los pesos del núcleo por un mismo entero. [Prueba del pegado](local/PEGADO_RECTAS_PESO_CUATRO.md)
- Un criterio explícito permite aplicar D′ con pesos arbitrarios en ciertas incidencias. Puede comprobarse directamente con las rectas. [Criterio y prueba](hall/criterio_firmado.md)

## Reducciones con demostración

- Fijada una geometría, existe un algoritmo que decide simultáneamente todos sus pesos. La construcción usa una cantidad finita de sistemas lineales enteros. Falta una respuesta afirmativa uniforme para todas las geometrías. [Prueba principal](geometry/SEMILINEAL.md) · [Revisión con otra descomposición de las cajas](hall/semilineal.md)
- Fijemos la geometría y los pesos exteriores a una clase. Un único certificado suficientemente lejano permite transportar todos los certificados grandes. La fórmula ofrece un umbral computable y una búsqueda finita inicial. [Teorema de estabilización](raiz/ESTABILIDAD.md)
- La compatibilidad con una contracción equivale a marcar casillas de una escalera. El histograma requerido se calcula directamente sobre las rectas. La existencia de marcas para alguna elección general sigue abierta. [Caracterización por distancias](raiz/MARCAS.md)
- Al relajar rectas, la diferencia de polinomios admite una descomposición positiva exacta. [Identidad y prueba](geometry/RELAJACION.md)

## Intentos descartados

- Hay vectores ponderados que ningún dual simple puede reproducir mediante truncamiento. Estirar tres ejes separadamente también falla. Orientar cada maximal del certificado canónico tampoco alcanza. [Contraejemplos](local/LIMITES_DE_REDUCCION.md)
- Una regla por pares de puntos falla en los 5.040 órdenes de Fano. Dos implementaciones compararon los polinomios resultantes. [Análisis](geometry/RELAJACION.md) · [Comprobación entera](hall/revision_nbc.log)
- La asignación directa de alturas por parejas falla en los 48 órdenes ensayados de Fano. Reordenar internamente cada eje tampoco garantiza marcas sobre esquinas de bloques. [Controles por columnas](raiz/columnas.log) · [Búsqueda exhaustiva restringida](raiz/marcas_gruesas.log)
- Un registro con resultado `unknown` significa que venció el plazo del buscador. Cada certificado afirmativo publicado admite verificación directa. [Buscador](hall/marcas.py) · [Control independiente de los certificados guardados](raiz/revisar_marcas.py)

## Reproducción

Desde esta carpeta, con Python 3, un compilador C++17 y Z3 para Python:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install z3-solver==5.4.1.0
.venv/bin/python reproducir.py --extenso
```

Los controles reutilizan algunos programas de la primera entrega, incluidos en este repositorio.
Los archivos `.log` conservan los resultados de cada implementación.
La identidad de los certificados SAT puede variar con la versión del buscador.
Los tiempos máximos de cada ensayo también pueden cambiar sus resultados.
Todos los controles publicados fueron ejecutados por instancias de IA.
Falta revisión matemática humana y arbitraje externo.
La demostración para todas las matroides de corrango tres sigue pendiente.
