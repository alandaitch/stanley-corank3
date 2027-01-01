# Revisión independiente de los perfiles del camino y la elección de los cortes

26 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.
No hay prueba general. Ningún humano revisó este texto.

Nota revisada [Perfiles del camino y elección de los cortes](PERFILES_DEL_CAMINO.md).
Preparé el [programa propio](revision_perfiles_del_camino/control.py) y su
[registro](revision_perfiles_del_camino/control.log) antes de leer el programa del autor.

## 1. Primera lectura

**Alturas.**
La intersección de $G$ con $Y$ es un ideal en las coordenadas de $Y$.
Los maximales inferiores de $A$ que exige la condición 3 de [Inserción tropical con un camino](INSERCION_CAMINO_TROPICAL.md) están ya en esa intersección.
Los superiores quedan determinados por su posición plana.
La altura de su unión en $l$ es el mayor de $g_l$ y las alturas aportadas por los cortes de índice al menos $l$.
Estas alturas decrecen con el índice.
Esto prueba la fórmula (2) con el extremo auxiliar de altura cero.

Cada columna de altura $h_l$ aporta $t^l-t^{l+h_l}$ al producto por $1-t$.
Con $l+h_l=D-1-a_l$, los coeficientes recuperan todas las multiplicidades.
Las columnas vacías también deben entrar en las dos sumas.
En la escalera de partes $d_r$, el bloque de la parte $d_r$ contribuye una vez cada defecto entre cero y $d_r-1$.
Los ceros provienen exactamente de los cortes y del extremo auxiliar.

**Pruebas locales.**
Un maximal inferior en el camino está en $G$ y cumple la condición 2 por divisibilidad.
Para uno superior, de coordenada vertical $T_l-1$, se obtiene (3).
En (4) la primera prueba equivale a la pertenencia de $v-e_j$.
Si el camino acaba de dar un paso en $j$, la necesidad de altura $T_l+1$ en $l-1$ implica corte allí y recíprocamente.

Si el paso de entrada fue por $i$, se tiene
$$
                    W=P-e_i-e_j=P_{l-1}-e_j.
$$
Esta resta existe pues $P_j>0$ y el último paso no usó $j$.
La coordenada $i$ de $W$ alcanza la del punto siguiente del camino, que es $P_{l-1}$.
Por tanto el sector de $W$ es $i$.
En toda altura, su imagen plana es $P-e_j$.
En particular la preimagen de $(P-e_j,T_l)$ es $(W,T_l)$, lo que exige $g(W)\ge T_l+1$.
No hay otra preimagen por inyectividad.

En la condición 4 de la inserción basta probar la altura $g_l-1$ cuando existe.
La segunda y tercera alternativas dan los umbrales $g(P-e_j+e_i)$ y $g(P-e_j)-1$ para $g_l$.
La primera aporta $h_{l+1}$.
Si se requiere un corte, el final del intervalo es $D-1-g_l$.
Por (5) se tiene $g_l>0$, de modo que no puede servir el extremo auxiliar.
Esto confirma los extremos inclusivos indicados.

**Unión y decisión.**
Cada dependencia de un corte en las pruebas locales es positiva y solo puede exigir su predecesor inmediato.
La construcción creciente acepta todos los que alguna solución local podría usar.
Los intervalos son condiciones conservadas al agregar cortes.
De este modo se obtiene el mayor conjunto cuando se omite (1).

En sentido inverso, al conocer el defecto actual se conoce también la altura.
Si no se agrega un corte al avanzar hacia la izquierda, la nueva altura es el mayor de esa altura y la de $G$ en la posición nueva.
Así basta el defecto y no hace falta conocer el primer corte futuro.
El paso que se conserva como dato del estado permite resolver la dependencia del corte actual respecto del anterior.
Al llegar a la posición cero ya no quedan predecesores que comprobar.
El conteo de estados es el de la nota y da tiempo polinómico en $D$ para masa máxima de los rayos acotada.

## 2. Control propio

Para $D=3,4,5$ enumeré todos los ideales puros de grado $D-3$ a partir de su nivel superior.
Para cada camino de $D-1$ pasos probé todos los ideales planos de grado máximo $D-2$, incluidas las elecciones impuras.
Comparé las cinco condiciones de inserción con el cierre directo por divisores del nivel superior en las dos primeras iteraciones.
Luego generé los perfiles por cortes e intervalos.
Los conjuntos de soluciones coincidieron antes de exigir la serie.
También comprobé el perfil máximo por unión y las 644 apariciones del caso de preimagen de (4).

Para cada partición de $D$ en al menos dos partes comparé la igualdad de series con la igualdad de multiconjuntos de defectos.
Finalmente programé una búsqueda hacia atrás con memoria de los estados ya visitados.
Contrasté su respuesta con la enumeración de todos los caminos e ideales planos.

| Masa | Perfiles probados | Válidos sin fijar la serie | Decisiones | Afirmativas |
|---|---:|---:|---:|---:|
| 3 | 12 | 12 | 2 | 2 |
| 4 | 504 | 330 | 28 | 27 |
| 5 | 28224 | 10540 | 378 | 331 |

## 3. Segunda lectura

Revisé el [programa del autor](control_perfiles_del_camino.py) y su
[registro](perfiles_del_camino.log).
La búsqueda por capas utiliza la dirección de salida del estado ya alcanzado.
Cuando se necesita el corte de índice anterior, la única transición considerada consume un cero.
El control directo reconstruye el ideal plano desde los cortes y prueba los dos primeros pasos.
La comparación alcanza las 408 decisiones de la tabla anterior.
También verifiqué con mi búsqueda los tres ejemplos adicionales de masas 6, 7 y 9.
Los dos primeros admiten perfil y el tercero no.

Reproduje ambos registros sin diferencias.
Conforme como resultado candidato a mano, sin observaciones pendientes.

## 4. Comprobación final de los §§5 y 6

Para una parte de masa $t$ que empieza en $e$, el primer punto prohibido tiene grado $D-t$.
En las partes de masa uno o dos este grado supera el máximo anterior.
En el rayo largo se obtiene la ausencia elegida.
El camino sigue por $x$ hasta la primera coordenada de esa ausencia y continúa por $y$.
En el primer tramo no hay predecesor por el eje transversal.
En el segundo, al restar esa coordenada se entra en la franja completa.
Esto cubre las condiciones 2, 4 y 5 en los grados que se necesitan.
La tercera condición viene de la pureza de la escalera de los rayos.

Para una terna hay algún ausente superior por la comparación entre el número de parejas y la suma de las longitudes de recta menos uno.
Con pesos no unitarios ya se gana por la diferencia entre masa y cantidad de puntos.
Elegir un ausente de abscisa mínima da la franja.
La presencia de un uno permite todas las sumas parciales entre cero y el total de las masas uno y dos.
Para una sola recta larga en una geometría de pesos unitarios, los múltiplos de la primera ausencia agotan el déficit, como indiqué en la primera revisión.
La regla de la recta se cumple porque las caras nuevas están en el complemento de la imagen.

Amplié el control a la construcción del §5.
Para cada $D=4,5,6$ probé todos los ideales puros de grado $D-3$, todas las ausencias de grado $D-r$ para $3\le r<D$ que cumplen la franja completa y todas las particiones en unos y doses de las masas antes y después del rayo largo, ordenadas dentro de cada tramo.
Las cinco pruebas y los dos pasos directos coincidieron en aceptar los 7, 184 y 4990 casos respectivamente.
Revisé la tabla y el alcance del §6.
Ambos registros finales se reprodujeron sin diferencias.
