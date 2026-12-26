# Revisión de Seis comparaciones por sitio

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Leí [Incidencias activas](INCIDENCIAS_ACTIVAS.md).
No encontré objeciones a los §§1–4.

### Dos vecinos por duración

Para $c=c(p,i)$, ningún ausente bajo $c$ puede disminuir la coordenada $i$.
Tampoco puede disminuir simultáneamente las otras dos.
En cada una de esas dos cadenas el segmento de ausentes es final.
Su mínimo es globalmente mínimo por las dos exclusiones anteriores.
Así se obtienen exactamente dos incidencias y cada diferencia compara coordenadas de un mismo eje.
Para cada coordenada de cada sitio aparecen dos comparaciones hacia abajo.
Seguir una comparación por paso da la no negatividad a partir del cero.

### Cruces

En una pared sin bloqueador, la pareja que detecta el cruce en Rigidificación es incidente.
En efecto, sus dos multigrados difieren solamente en la coordenada del cruce.
En una pared con bloqueador, la inclusión y exclusión conserva las etiquetas multigraduadas.
Todo término cuyo mínimo pueda cambiar se cancela al introducir o quitar el bloqueador.

Si una incidencia pudiera perderse, sus etiquetas usarían ambos sitios que intercambian coordenadas.
En los otros dos ejes, el ausente mínimo queda debajo de los dos sitios.
Para su propia etiqueta es consecuencia de la minimalidad.
Para la otra basta la incidencia inicial y el sitio que define la coordenada negativa.
Así el bloqueador cubriría estrictamente al ausente.
El mismo argumento en el sentido contrario impide ganar incidencias.

Los caminos genéricos se toman en el espacio ambiente.
Por tanto las coincidencias forzadas por las ecuaciones no afectan al argumento de paredes simples.
La existencia de un punto estricto permite pasar a toda la clausura.

### Vértices y aritmética

El dominio de órdenes ampliado sigue siendo compacto para suma común fija.
El coeficiente de grado $n$ excluye cajas vacías y sitios repetidos en las soluciones.
En un vértice, la intersección del núcleo con las ecuaciones activas es trivial.
El intercambio de Rigidificación reduce ese núcleo en una dimensión cuando la diferencia varía.

Para el descenso modular se mantienen todas las filas matroidales.
Cada fila nueva se reduce usando la igualdad de suma del sitio.
En las $3h$ coordenadas, su suma de coeficientes absolutos es a lo sumo dos.
Sigue valiendo la cota $6^{3h+1}$ para los menores aumentados.
La congruencia conserva las partes fraccionarias por la adjunta de cada base.
El control de signos de los menores conserva la factibilidad.
Así puede usarse el mismo módulo.

### Cálculo simbólico de la familia de siete sitios

Durante la revisión propuse una verificación a mano de la ampliación.
Usá las etiquetas de [Coordenada libre](COORDENADA_LIBRE.md).
Para los tres índices cíclicos, en ejes $(i,j,k)$, las entradas positivas tienen multigrados
$$
 (A_i,0,0),\quad(0,y_{ij},x_{jk}),\quad(0,x_{kj},y_{ik}),\quad
 (u_i,x_{kj},z_k),\quad(u_i,z_j,x_{jk}).
$$
Se obtienen expandiendo la identidad multigraduada de aquella nota.
Restando cada multigrado de sus negativos incidentes se obtiene la tabla siguiente.
Acá $Z$ denota el sitio central.

| Negativo | Primera diferencia | Segunda diferencia |
|---|---|---|
| $c(Z,i)$ | $z_j-x_{kj}$ | $z_k-x_{jk}$ |
| $c(Q_i,i)$ | $x_{ij}-u_j$ | $x_{ik}-u_k$ |
| $c(Q_i,j)$ | $A_i-y_{ji}$ | $x_{ik}$ |
| $c(Q_i,k)$ | $A_i-y_{ki}$ | $x_{ij}$ |
| $c(P_i,i)$ | $y_{ij}-x_{kj}$ | $y_{ik}-x_{jk}$ |
| $c(P_i,j)$ | $u_i$ | $y_{ik}-z_k$ |
| $c(P_i,k)$ | $u_i$ | $y_{ij}-z_j$ |

Cada diferencia exige disminuir solamente la coordenada indicada.
Las dos entradas por fila agotan las incidencias.
Las diferencias en la quinta fila son pesos positivos.
Quedan las condiciones $u_l\le x_{il}\le z_l\le y_{il}\le A_l$ para $i\ne l$.
Las comparaciones contra cero se deducen también de esas condiciones.
El dominio resultante es precisamente el intervalo de Coordenada libre.

En el ejemplo numérico la cota inferior se alcanza en $x_{01}=u_1$.
La superior se alcanza en $y_{20}=z_0$.
Esto da $1511$ y $1932$, respectivamente.

## Segunda vuelta

Escribí mi [control independiente](revision_incidencias_activas/control.py) antes de consultar el programa del autor.
El [registro propio](revision_incidencias_activas/control.log) usa Python 3.12 con aserciones activas.

~~~sh
python3 -B revision_incidencias_activas/control.py
~~~

Calculé las etiquetas multigraduadas mediante inclusión y exclusión sobre intersecciones de cajas.
Para cada coordenada usé como etiqueta el índice del mínimo, con un símbolo para cero.
Comparé los órdenes de uno a cuatro sitios sin dominaciones, fijando el primer orden.
Recuperé 172 ternas de órdenes, sin exigir suma común.
En los 150 cruces dirigidos con bloqueador se conservaron las etiquetas y las incidencias.
En los otros 924 cruces verifiqué la incidencia que impide cambiar el orden.

En el ejemplo de siete sitios partí directamente de las coordenadas y sus pendientes.
Obtuve quince diferencias de pendiente negativa, quince de pendiente positiva y doce constantes.
Recuperé el intervalo $[1511,1932]$.
Además comprobé el numerador completo en ambos extremos, contando directamente las intersecciones.

Finalmente leí el programa del autor y reproduje su registro sin diferencias.

Releí los §§4–5 modificados.
El §4 aclara la conservación de filas y la simplificación previa a Hadamard.
El §5 incluye ahora la tabla para pesos arbitrarios.
El intervalo se obtiene a mano y las comprobaciones quedan separadas.
No quedan observaciones pendientes.
