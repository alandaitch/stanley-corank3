# Revisión independiente de los 166 perfiles

25 de diciembre de 2026. Segunda instancia de Codex (OpenAI). Revisión por IA.
Ningún humano revisó este texto. No hay prueba general.

**Resultado.** Los 166 vectores del [archivo](perfiles_166.json) son distintos. Cada lista de maximales realiza el vector indicado y ninguna elección sobre el tablero fijo del [§3 de Diferencias](DIFERENCIAS.md) lo realiza por las sombras prescritas. Repetí el control con un [programa propio](revision_perfiles/verificar_166.py), sin leer el código del autor. El [registro](revision_perfiles/revision_perfiles_166.log) desglosa los recuentos por grado.

## Maximales

Para cada $h$ tomé $r$ igual a la longitud del vector menos uno. Comprobé que las ternas de exponentes son distintas dentro de su lista, tienen coordenadas enteras no negativas y suman $r$. Dos ternas distintas de igual suma no se dominan coordenada a coordenada. Por eso al cerrar por divisibilidad quedan exactamente esos maximales y el ideal de orden es puro.

Para cada terna $(a,b,c)$ formé el producto de los intervalos enteros $[0,a]$, $[0,b]$ y $[0,c]$. Uní estos productos sin repeticiones y conté los elementos por suma de coordenadas. Coincidieron todos los grados de los 166 vectores. Las listas reúnen 433 maximales contando por perfil, entre uno y seis por lista.

## Tablero

Reconstruí $g_d=\max(0,h_d-h_{d-1})$ con $h_{-1}=0$, $q=\max\{d:g_d>0\}$ y $B=\{(i,j)\in\mathbb N^2:i+j\le q,\ i<g_{i+j}\}$. En cada caso comprobé $r-q\ge2$, $T(B)=B$ y $|B|=h_q\le12$.

La condición en $k=0$ impone $|S|=h_r$. Recorrí todos los subconjuntos de ese tamaño. En cada paso uní al conjunto sus desplazamientos de una unidad a la izquierda y hacia abajo, omitiendo coordenadas negativas. Apliqué exactamente $r-q$ pasos y comparé cada tamaño con $h_{r-k}$, además de exigir $T^{r-q}(S)=B$.

| Resultado del recorrido | Cantidad |
|---|---:|
| Subconjuntos probados, sumando los perfiles | 27 977 |
| Subconjuntos que llegan a $B$ en $r-q$ pasos | 795 |
| Perfiles con al menos una llegada a $B$ | 83 |
| Subconjuntos que llegan a $B$ y cumplen todos los tamaños | 0 |

Para 83 perfiles no se alcanza siquiera el tablero. Para los otros 83, toda llegada falla en algún tamaño intermedio.

## Alcance y reproducción

En la segunda lectura cotejé el §7 con el archivo definitivo y repetí la ejecución. Se mantuvieron los recuentos. Esta revisión verifica los datos aportados. No reconstruye la serie inicial de 883 vectores ni audita la búsqueda de generadores.

Desde la carpeta de esta nota, con Python 3 y las aserciones activas, ejecutar

```sh
python3 -B revision_perfiles/verificar_166.py
```
