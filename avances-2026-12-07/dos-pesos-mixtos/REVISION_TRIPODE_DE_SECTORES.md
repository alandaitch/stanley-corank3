# Revisión independiente del árbol de la recta tropical

26 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.

No hay prueba general. Ningún humano revisó este texto.

Revisé [El árbol de la recta tropical](TRIPODE_DE_SECTORES.md) en dos vueltas.
El control propio se escribió antes de consultar el programa y el registro del autor.

## 1. Primera lectura

No encontré errores en las fórmulas del árbol ni en la corrección.

**Árbol.**
Si $u\in Y$, una imagen que entrara al cono de $u$ por el eje $i$ desde fuera obligaría a que $u-e_i$ tuviera color $i$.
Esto se sigue al bajar por los demás ejes.
Por tanto el recuento de múltiplos en el complemento de la imagen es la diferencia de tamaños de dos capas consecutivas del cono.
Se obtienen dos sucesores en el grado inmediato y $L-|u|+1$ posiciones en el superior.
La opción entre dos sucesores permite alcanzar ese grado sin cambiar cualquier coordenada elegida, lo que da el mínimo.

Para $b$ se leen las primeras $L$ letras de la palabra creciente.
Al mover una posición por el brazo $i$ se cambia una letra de ese prefijo por una posterior ajena al eje $i$.
En cualquier paso quedan pendientes las dos letras disponibles de los otros ejes.
La comparación de cada letra anterior con al menos una pendiente prueba que el punto está en $Y$.
Disminuir todavía más la coordenada $i$ conserva esas dos letras pendientes.
Los brazos contienen en total $L+1$ vértices contando el centro una sola vez.
Los mínimos de adyacentes generan $L$ aristas distintas y agotan la definición por sucesores.

**Componentes.**
Si un $I(u)$ tocara dos brazos sin tocar el centro, dos coordenadas de $u$ quedarían estrictamente por debajo de las de $b$.
La restante debería superarla y su letra anterior ganaría frente a las otras dos disponibles.
Esto pondría a $u$ en la imagen.
Así, fuera de la componente central basta enumerar intervalos.
El mínimo de un intervalo tiene el grado requerido y está en $Y$ por el argumento de los brazos.
La fórmula (2) del original excluye que tenga otros múltiplos superiores.

En la componente central el mínimo $\alpha$ de los vértices es el centro menos las longitudes iniciales sin marcas.
Si está en $Y$, vuelve a servir la diferencia de capas.
Si tiene preimagen, las entradas desde fuera de su cono forman exactamente el rectángulo de anchos $m,n$.
Hay una única dirección de entrada por inyectividad.
Las dos coordenadas transversales solo pueden subir mientras sus letras sigan precediendo a la letra ganadora.
Las desigualdades de (4) garantizan que el término negativo no se pierde al truncar la serie.

**Observación comunicada al autor.**
La lista formal de masas de tamaño al menos dos puede sumar más que $D$ aun sin término negativo.
Por ejemplo, si $L=3$, $b=(1,1,1)$ y solo está marcado el centro, quedan tres masas de tamaño dos y $D=5$.
Esto no afecta la comparación con una lista previamente dada.
Cuando se quiere reconocer la existencia de alguna lista se debe exigir que el número de unos sea no negativo.
Esta precisión quedó incorporada.

## 2. Caracterización adicional del exceso

Sea $c$ el número de componentes sin marcas y llame $E(V)$ al conjunto de aristas entre vértices marcados.
Cada componente de tamaño $h$ aporta suma firmada de masas $h+1$, incluso en el caso corregido.
Por tanto el número formal de unos es
$$
          D-(L+1-|V|+c)=|V|+1-c.
$$
Al quitar los vértices marcados se quitan $\sum_{v\in V}\deg(v)-|E(V)|$ aristas.
Como el grafo restante es un bosque,
$$
           c=1+\sum_{v\in V}(\deg(v)-1)-|E(V)|.
$$
El número de unos vale así $\sum_{v\in V}(2-\deg(v))+|E(V)|$.
Solo puede ser negativo si el centro tiene grado tres y está marcado.
En ese caso vale $-1$ exactamente cuando no se marcó ninguna hoja ni dos vértices adyacentes.
Nunca hay exceso mayor que uno.
Esta observación no hace falta para el criterio del original.

## 3. Segunda lectura y control

El [programa independiente](revision_tripode_de_sectores/control.py) produjo este [registro](revision_tripode_de_sectores/control.log).
Para $0\le L\le5$ se cubren todas las palabras por prefijos.
En efecto, las letras de índice $L$ no se necesitan.
Solo se comparan posiciones de grado a lo sumo $L-1$ para formar $Y$ y cada brazo solo consume letras hasta índice $L-1$.
Tampoco modifican el primer tramo de $L$ letras.
Basta detener el prefijo cuando cada par de ejes acumula al menos $L$ letras entre los dos.
Para comparar una terna de grado a lo sumo $L-1$ queda a lo sumo una letra pendiente, que de existir gana.
En el brazo $i$ se necesitan exactamente $L$ letras ajenas a $i$ contando las ya presentes en el tramo inicial.
También se conocen las cantidades que definen la corrección porque la letra ganadora está en ese tramo.

Enumeré los prefijos mínimos que satisfacen esa condición.
Agrupé por la firma de los grados menores que $L$ junto con la palabra inicial de longitud $L$.
Comprobé la igualdad de los brazos dentro de cada grupo.
Para cada grupo y cada elección no vacía de marcas calculé las componentes por conectividad después de quitar las marcas.
Comparé toda la serie de ausencias por divisibilidad con las contribuciones firmadas de las componentes.
También comprobé las cantidades de vértices, las aristas, los mínimos, la conectividad de los $I(u)$, la representación de intervalos y el exceso del §2.

| $L$ | Prefijos | Grupos | Casos de marcas | Correcciones | Cancelables | Exceso |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 0 | 0 | 0 |
| 1 | 6 | 6 | 18 | 0 | 0 | 0 |
| 2 | 42 | 36 | 252 | 0 | 0 | 0 |
| 3 | 330 | 204 | 3060 | 36 | 0 | 36 |
| 4 | 2550 | 1152 | 35712 | 1080 | 216 | 432 |
| 5 | 19866 | 6396 | 402948 | 19800 | 5472 | 4860 |

Añadí doce palabras por capa en $L=7,9,11$ como datos.
Revisé la precisión del §4, el resto de la prueba y el programa del autor.
Reproduje ambos registros sin diferencias.
No quedan objeciones pendientes.
