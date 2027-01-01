# Control independiente de la familia de recta larga

7 de diciembre de 2026. Codex (OpenAI), por pedido de Alan Daitch. Ningún humano revisó este texto ni el código.

## Resultado

Se reconstruyeron **12 ideales completos**, en seis geometrías y con `w=1,2`. Todos pasan el control de cierre, pureza y función de Hilbert calculada desde las rectas originales. Se contaron **54.092 monomios** en los ideales finales y **23.485** en los núcleos. La ejecución final tomó **0,136 s** de trabajo, dentro de la cola compartida y con tope de 90 segundos.

No se encontró un error en estas construcciones de [RECTA_LARGA](RECTA_LARGA.md). El control es finito: no prueba por enumeración el teorema general ni cubre k=0. Las notas originales no se editaron.

## Geometrías y pesos

Cada geometría se da mediante una recta M y una lista explícita de rectas adicionales; las parejas no cubiertas se completan con rectas de dos puntos. Se comprueba que cada pareja pertenezca a una única recta, tanto en N como en el núcleo Q. Esto produce espacios lineales simples válidos, por tanto matroides de rango tres. No se afirma una inmersión en un plano proyectivo concreto.

Los seis perfiles se detallan a continuación. Cada uno se ensaya con w=1 y w=2. Los pesos excepcionales se mantienen fijos al cambiar w.

| Perfil | Excepciones fuera de M | k | m | Pesos en V | S | Demanda restante |
|---|---:|---:|---:|---|---:|---|
| `tres_torres` | 3 | 4 | 15 | 1,3,2 | 1 | E=(1) |
| `tres_ordinaria_izquierda` | 3 | 4 | 15 | 1,3,2 | 1 | E=(1) |
| `tres_ordinaria_derecha` | 3 | 4 | 15 | 1,3,2 | 1 | E=(1) |
| `dos_cuatro` | 2 | 3 | 7 | 1,4 | 0 | E=(2,1) |
| `dos_sin_clase` | 2 | 2 | 5 | Ninguno | 0 | E=(1) |
| `dos_seis_remanentes` | 2 | 4 | 9 | Ninguno | 0 | E=(6) |

Las tres excepciones exteriores son independientes. Pesan `(1,2,4)`; en los casos de dos pesan `(1,2)`. Con w=2 se tiene un peso exterior menor que w y también un peso de V menor que w.

En `tres_torres`, las clases de pr y qr contienen los puntos de V de pesos 1 y 3, respectivamente, y un ordinario exterior cada una. Así se controlan **ambos extremos de masa excepcional sobre M**, incluido `a_v<w`. Hay además una clase puramente ordinaria de tamaño g=3 y una torre con h=1 y t=0. Esta última obliga a usar en la pared una unidad adicional junto a la clase, en vez de agregarla al núcleo. Una remanente adicional deja una cadena restante `(1)`.

En los dos perfiles reflejados, la clase g=3 se coloca sobre pr o sobre qr. Su ladrillo de dos unidades muere al pasar del primer piso al segundo. Se comprueba directamente que queda una unidad en el extremo correspondiente, suficiente para la pared lateral. La clase sobre la otra arista contiene un punto de V. La recta pq **no contiene ningún punto de Q**, por lo que su masa d es cero.

Los tres perfiles con triángulo están en el borde exacto `m=3k+S+2`. Los perfiles de dos excepciones están en `m=2k+1`. El caso `dos_cuatro` contiene una remanente de cuatro puntos y da J=k−1 con cadena `(2,1)`. El último perfil aloja las seis parejas de cuatro ordinarios exteriores en seis puntos distintos de M: da `D=k(k−1)`, `E₁=6>k=4` y las dos cadenas `(4)` y `(2)`. Se controla así tanto una etiqueta igual a k como el reparto entre distintos valores de t.

## Arquitectura del control

El [controlador](control_recta_larga_independiente.py) arma el núcleo, sus torres y sus cadenas directamente desde las incidencias. Implementa por separado los trozos del primer piso y las composiciones de las paredes. No importa un constructor histórico de pilas ni de pegados. Sólo reutiliza de [control_ideales.py](control_ideales.py) el completado y control de incidencias, la verificación monomial y el conteo de h por rectas. La huella de esa dependencia se registra.

Para w=2 se vuelve a construir MT con las masas `a_v+w·j_s` y arena de ancho w. No se multiplica por dos el peso de los puntos de V. Así se verifica el cambio de escala independiente que requiere el enunciado, incluidos los casos `a_v<w`.

Se comprueba que cada torre y cada cadena aparezcan exactamente una vez en el primer piso, que los trozos correspondientes tengan igual masa y que las composiciones de los pisos sumen `W−sw`. Se realizan literalmente las transiciones de MT. Cuando no hay afectados se elimina arena interior; esto conserva las unidades de los extremos tras morir sus ladrillos. Se enumeran las escaleras y las losas, se exige inclusión entre pisos y se verifica G como ideal puro de grado W−3.

Las tres caras se construyen en sus ejes respectivos: Bₚ en y,z, B_q en x,z y B_r en x,y. Se comprueba su cierre y pureza en grado W−2 y su histograma contra el h de la contracción de rango dos calculada desde las clases originales.

Se controlan literalmente las proyecciones G→Bᵢ. Para cada pareja de excepciones se calcula d desde su recta original y se exige que las proyecciones de las dos caras sobre el eje restante quepan en `[0,W−d)`. Si d>0, al menos una debe alcanzar todo ese intervalo. Los casos d=0 se verifican sin imponer esa igualdad adicional.

El ideal final se forma por regiones disjuntas, según qué coordenadas estén debajo del peso de la excepción correspondiente. Se insertan G, las caras, los intervalos de arista y, con tres excepciones, el bloque de las tres coordenadas bajas. Se verifica todo el conjunto de monomios: divisores inmediatos, grados de sus máximos e histograma. Esto controla también los cruces entre las regiones, no solamente sus piezas aisladas.

## Cómputo independiente de H

El polinomio de Q y el de N ponderado se obtienen por las **rectas originales**. Para cada tamaño de subconjunto de clones se cuenta lo que genera rango tres, restando lo contenido en cada recta y corrigiendo las intersecciones de rango uno. Ese conteo se transforma en h. Para cada cara se hace el conteo de rango dos por sus clases paralelas.

El cálculo no utiliza los pagos de cadenas, la lista de trozos ni la identidad de Hilbert del pegado como criterio de aceptación. Coincide grado a grado con los histogramas monomiales de G, de todas las caras y del ideal final en los doce controles.

## Archivos, huellas y reproducción

El [resumen](control_recta_larga_independiente_resumen.json) registra estadísticas, masas, aristas y huellas de las notas, del código, de su dependencia y del registro completo. El archivo completo está en `$W/h-salto/control_recta_larga_independiente_final.json`; contiene incidencias, composiciones, cadenas y parámetros. No guarda listas grandes de monomios. Las [huellas del paquete](huellas_recta_larga_independiente.txt) permiten verificar los archivos del control.

Con R, W y COLA definidos fuera del repositorio:

```sh
cd "$R"
python3 "$COLA" --gb 1 --nombre ternas -- env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -B avances-2026-12-07/h-salto/control_recta_larga_independiente.py --salida "$W/h-salto/control_recta_larga_independiente_final.json" --tope-total 90 > "$W/h-salto/control_recta_larga_independiente_final.log" 2>&1
```

Un único núcleo, tope de 90 segundos y checkpoint atómico después de cada ideal. No se hizo un barrido intensivo. No hubo commits ni pushes del autor de este control.
