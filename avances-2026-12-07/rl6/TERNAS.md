# RL6 para toda la geometría exterior

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema RL6, por cómputo.** Sea `N=L∪R` simple de rango tres, con `L` una recta y a lo sumo seis puntos exteriores. Si cada anfitrión pesa a lo sumo el menor peso exterior, hay una pila anidada de un eje que borra solo puntos de `R`. Se admiten ternas colineales, secantes sin anfitrión y cualquier cantidad y peso de puntos libres. Vale la Conjetura A literal en este régimen.

| Seis puntos exteriores | Una pila de recta fija por cámara | Unión de pilas de recta fija | Unión con órdenes variables | Total |
|---|---:|---:|---:|---:|
| [Posición general](RESULTADO.md) | 244.132 | 2 | 0 | 244.134 |
| Con alguna terna | 343.728 | 1.003 | 6 | 344.737 |
| Total | 587.860 | 1.005 | 6 | 588.871 |

Cada entrada cuenta patrones completos etiquetados con pesos exteriores en orden débil decreciente. Las seis últimas cámaras tienen cada una un vector que impide la recta fija. La tabla da exactamente **588.865** cámaras cubiertas en su totalidad por recta fija. La distribución entre una pila y varias refleja la búsqueda, sin afirmar minimalidad.

## 1. Enumeración

El caso de hasta cinco puntos se sigue de [RL5](../../avances-2026-12-05/recta-liviana/RESULTADO.md). Tomá seis puntos de pesos `x_0 ≥ … ≥ x_5 = 1`, por homogeneidad. Cada recta que determinan tiene un anfitrión en el patrón completo. El código da una letra por anfitrión. Escribe para los pares `01,02,…,05,12,…,45` en orden lexicográfico la letra de la recta que los contiene. Los pares de una misma letra forman uniones disjuntas de grafos completos. Cada componente es una recta exterior y cada par aparece una vez.

Para el primer par libre elegí todo subconjunto de los otros vértices que complete una recta sin repetir pares ya asignados. Elegí una letra anterior sin vértices en común con esa recta o abrí la siguiente letra. Marcá todos los pares de la recta y seguí. Cada paso queda determinado por el patrón final. La geometría se recupera leyendo las componentes por letra y agregando la recta L y los pares ordinarios restantes. Esto prueba la correspondencia. El filtro de esta sección exige alguna recta exterior de tamaño al menos tres.

Si hay menos de dos anfitriones, la geometría real tiene puntos libres suficientes para completar la recta. Se agregan antes de formar la pila. En el caso de una sola letra, todas las fichas están juntas y los cortes entre puntos libres y esa clase se conservan. En general, los puntos libres van al principio de todas las filas. Los anfitriones que faltan en la geometría deseada se modelan asignando peso cero a lugares privados, como en [RL6g](RESULTADO.md). Se descartan las clases vacías.

## 2. Certificados enteros

El [lema del vecino](RESULTADO.md) admite varias fichas en un lugar. En cada etapa, las fichas de una letra son los puntos vivos de la recta que une el pivote a ese anfitrión. Sus pesos se suman. El [motor](motor.h) comprueba cada una de las dos desigualdades necesarias para el testigo elegido como sigue.

Con `T` el conjunto no vacío de fichas en ese lugar de la primera fila y `δ` el peso del siguiente pivote, escribí `G=δ−a(T)−1`. Solo nos interesa `G<0`. Sea F la expresión que se exige no negativa. En las variables no negativas `q_i=x_i−x_{i+1}`, el término constante de G es `−|T|` y sus coeficientes son enteros a lo sumo uno. Se busca `λ≥0` tal que `F+λG` tenga constante y coeficientes no negativos. Basta tomar el menor λ que repara los coeficientes de F donde G tiene coeficiente uno. En los demás lugares aumentar λ nunca ayuda. Si sirve, `F≥−λG≥0`. La revisión también evaluó la condición sobre vértices y rayos, con otra implementación.

En [colineales.ok.xz](colineales.ok.xz) hay 343.728 órdenes universales. Cada línea da el patrón, la permutación exterior y el orden de los anfitriones. El barrido completo tardó unos 15 segundos en la máquina de trabajo. [Registro independiente](../revision6/ternas_universales.log).

## 3. Uniones exactas

Para las 1.009 cámaras restantes, [el buscador compilado](candidato.cpp) prioriza órdenes con pocos núcleos pendientes de control. [El programa de cubrimiento](residuales.py) exige simbólicamente que ningún corte posterior entre en esos núcleos. Una consulta pide un peso fuera de las regiones reunidas. Si en ese peso se agotan las pilas de recta fija, un programa dinámico recorre permutaciones de las clases en cada etapa y conserva las listas de cortes alcanzables. Para esas pilas verifica todos los núcleos. El certificado de cobertura es la respuesta `unsat` a la consulta final.

[Las 1.009 uniones](colineales.json.xz) contienen 12.378 pilas. Cada opción da los centros `sigma` y un orden común `omega` o los seis órdenes `filas`. En 22 opciones varía el orden de lugares. El [verificador independiente](../revision6/verificar_dos.py) reconstruyó todas las clases a partir de incidencias y pidió que cada caja posterior no vacía estuviera incluida en alguna caja anterior, con bases entre cero y uno. Repitió las 1.009 respuestas `unsat`. La revisión no requiere confiar en el filtro de núcleos del buscador. [Informe](../revision6/TERNAS.md) y [registro](../revision6/ternas_uniones.log).

La unión con RL6g y RL5, junto con la eliminación de anfitriones ausentes y la incorporación de libres, prueba el teorema. ∎

## 4. Dónde se necesita cambiar el orden de lugares

Las seis excepciones forman la configuración de Pasch sobre R, con cuatro ternas y una letra que reúne los tres pares restantes. Por ejemplo, `aabcbaddcceedbe` tiene ternas `012,035,134,245` en los lugares `a,b,d,e`. El lugar `c` aloja los pares `04,15,23`. Tomá

```
R = (74,67,65,62,59,58)
L = (57,53,57,57,24)
```

Todos los anfitriones son estrictamente más livianos que todos los exteriores. Entre las `6!·5!=86.400` parejas de órdenes fijos ninguna da una pila. La [revisión por incidencias](../revision6/pasch_punto.jsonl) encontró una pila con borrados `012345` al variar la posición de los anfitriones.

[pasch.cpp](pasch.cpp) da los vectores de las seis cámaras y enumera las 86.400 parejas en cada caso por sumas prefijas. [Otra enumeración](../revision6/pasch_seis.jsonl) obtuvo cero soluciones fijas y una pila variable explícita para cada uno. Este fenómeno usa ternas. La [refutación general de RLω en posición general](../rlomega/RESULTADO.md) tiene una prueba distinta.

## 5. Reproducción

Usá las variables de [RL6g](RESULTADO.md) y una carpeta de trabajo nueva. La generación de candidatos puede cambiar con la versión del solver. Las huellas de los paquetes exactos y los datos descomprimidos están en [huellas.txt](huellas.txt). Para repetir solo la verificación, usá los comandos del [informe independiente](../revision6/TERNAS.md).

```sh
python3 "$COLA" --gb 1 --nombre compilar -- clang++ -O3 -std=c++17 avances-2026-12-07/rl6/barrer.cpp -o "$W/barrer"
python3 "$COLA" --gb 1 --nombre ternas -- "$W/barrer" "$W/colineales" 720 120 --ternas
python3 "$COLA" --gb 1 --nombre candidatos -- clang++ -O3 -std=c++17 -fPIC -shared avances-2026-12-07/rl6/candidato.cpp -o "$W/candidato.so"
python3 "$COLA" --gb 1 --nombre residuales -- python3 -B avances-2026-12-07/rl6/residuales.py "$W/candidato.so" "$W/colineales.pend" "$W/nucleos" 300 1009
python3 "$COLA" --gb 1 --nombre guardar -- python3 -B avances-2026-12-07/rl6/empaquetar.py "$W" "$W"
python3 "$COLA" --gb 1 --nombre compilar -- clang++ -O3 -std=c++17 avances-2026-12-07/rl6/pasch.cpp -o "$W/pasch"
python3 "$COLA" --gb 1 --nombre pasch -- "$W/pasch"
```
