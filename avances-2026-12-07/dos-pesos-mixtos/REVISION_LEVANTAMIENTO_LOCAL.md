# Revisión independiente de Levantamiento local

26 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Levantamiento local](LEVANTAMIENTO_LOCAL.md) en dos vueltas.
El control propio se escribió antes de consultar el programa y el registro del autor.

## Primera vuelta. Argumento a mano

No encontré objeciones a los §§1–5.

- Para dos centros $t,u$ y colores distintos $i,j$, un punto de la intersección de los conos tiene coordenada $i$ entre $t_i$ y $u_i$, y coordenada $j$ entre $u_j$ y $t_j$.
  Una comparación en el tercer eje basta para poner un centro en el otro cono.
  Así, después de colorear los conos forzados de $z$, un centro exterior con color admisible $x$ o $y$ no puede alcanzar ninguno de esos conos con ese color.
- En la parte restante se usa el orden $t\le u$ si $t_x\le u_x$ y $t_y\ge u_y$.
  Cuando $t$ no admite $y$, todo $u$ por encima debe admitir $x$.
  Si $u_z\le t_z$, sigue del cierre de los admisibles de color $x$.
  Si $u_z>t_z$, admitir $y$ en $u$ obligaría a admitirlo en $t$.
  El cierre superior de esos $t$ y su complemento dan los dos sectores requeridos.
- La comparación (2) equivale a comprobar que en todo el cono el conjunto inferior coincide con la preimagen por traslación del superior.
  La inclusión directa es forzosa.
  Una imagen por otro eje en la zona exigiría un predecesor en el cono con el color equivocado.
  La regla de la recta excluye los agregados en la zona.
  La igualdad se hereda al reducir el cono, así que al filtrar las listas aún vale la construcción simultánea.
- En el algoritmo general, una imagen impuesta fija un color y una cara indicada como agregado queda fuera de todas las imágenes.
  Por inyectividad no hay otra imagen en una posición reservada.
  De ahí que la capacidad remanente de $U_0$ sea exactamente $|U_0|-|T|+b$.
  Cualquier posición libre de $U_0$ se puede agregar por tener todos sus predecesores en $T$.
  La suma de opciones por candidato de $W$ es como máximo cuatro ya que hay al menos un predecesor ajeno a $T$.
- En el algoritmo reducido es crucial la hipótesis $k\le r$.
  Después de obtener una firma, (4) excluye toda infracción de la regla de la recta por una cara libre de $W'$.
  En efecto, si el predecesor correspondiente perteneciese a $T$, la cara sería imagen por monotonía.
  En caso contrario ese predecesor está en $L$, justo el caso que prohíbe (4).
  Basta usar a lo sumo $k$ agregados para cubrir $L$ porque las imágenes ya usadas también sirven.
  La condición de capacidad permite completar el resto.
- Los límites de tiempo cuentan una capa prescrita y comprueban solo la compatibilidad por caras.
  Las verificaciones de las series y la enumeración de posibles capas se distinguen correctamente.

## Segunda vuelta. Control y reproducción

El [programa independiente](revision_levantamiento_local/control.py) generó este [registro](revision_levantamiento_local/control.log).
Usé máscaras para los conjuntos de caras en dos grados consecutivos.
Enumeré las firmas por las desigualdades de la definición y todos sus agregados permitidos.
Comparé la tabla resultante con el §3 para cada par de conjuntos.
Agrupé las salidas directas según su sombra y su cardinalidad.
Luego confronté los dos algoritmos del §4 con esos datos para todo $T\subseteq B'$ en $0\le d\le2$, sin limitar $k$.
Verifiqué además el coloreo construido en cada prueba positiva de listas.

| $d$ | Listas | Pares compatibles | Capas ensayadas | Ternas aceptadas | Ternas aceptadas con $k\le r$ |
|---:|---|---:|---:|---:|---:|
| 0 | Libres | 15 | 3 | 7 | 7 |
| 0 | Restringidas | 14 | 3 | 7 | 7 |
| 1 | Libres | 348 | 27 | 79 | 63 |
| 1 | Restringidas | 288 | 27 | 76 | 63 |
| 2 | Libres | 20496 | 729 | 2140 | 1264 |
| 2 | Restringidas | 8752 | 729 | 1359 | 741 |

Las listas restringidas son las del §6.
El desglose hasta $k=2$ coincide con la tabla original.
Releí las pruebas, revisé el programa del autor y reproduje ambos registros sin discrepancias.
No hay objeciones pendientes.
