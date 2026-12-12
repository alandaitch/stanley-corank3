# Revisión del reparto de ternas arcoíris

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Los dos criterios de reparto aplican a [los escalones entre tres pesos](REVISION_ESCALONES.md). En particular, la caída desde la última columna a cero queda incluida.

Sean d los centros de peso A, m y n los tamaños de los colores de pesos a<b<A, y r_i los conteos originales de ternas arcoíris. Escribimos k=min(m,n), D=1+piso(b/a)≥2, S=∑r_i y K_i para el mayor entero a lo sumo k de la paridad de r_i. Si se conserva esa paridad y la suma S, se conservan los dos cupos totales. En efecto, piso((m−r_i)/2)=(m−r_i−ε_i)/2, donde ε_i es el resto de m−r_i módulo 2. La suma y el resto por centro permanecen fijos. Para n vale lo mismo. Las asignaciones nuevas quedan entre cero y K_i, y los cupos se pueden repartir por separado entre las columnas para cada color.

## Reparto equilibrado

Mientras el máximo y el mínimo difieran en al menos tres, transferimos dos unidades del máximo al mínimo. El nuevo receptor queda a lo sumo en k−1≤K_i y el donante sigue no negativo. Se conserva la paridad de cada posición y disminuye estrictamente la suma de cuadrados. Al terminar, el rango es a lo sumo dos. Si S<d(D+1), el mínimo entero es a lo sumo D. Así, ordenados en forma decreciente, todos los saltos hasta cero están acotados por D.

## Reparto por capacidades

En cualquier orden de los centros, ponemos u₀=0 y hacemos u_i el mayor entero de la paridad requerida a lo sumo min(K_i,u_{i−1}+D). Siempre existe, porque D≥2 y K_i ya tiene la paridad pedida. El recorrido desde cero nunca sube más de D en un paso. Cualquier hueco entre valores consecutivos del conjunto ordenado tendría que ser atravesado en una de esas subidas. Por tanto ordenar los u_i junto con cero da saltos a lo sumo D.

Si ∑u_i≥S, reducimos un máximo en dos unidades hasta llegar a S. La paridad global garantiza un exceso par. Si el exceso es positivo, algún valor admite bajar en dos, ya que S es al menos la suma de los mínimos de las paridades. Entonces el máximo admite la reducción. Si estaba repetido queda otra copia y el nuevo valor dista dos de ella. Si era único, quitamos el último extremo del conjunto ordenado y agregamos una entrada dos unidades más abajo. Si entra entre valores que quedaban solo divide un hueco. Si pasa a ser el nuevo extremo, su distancia al anterior se redujo. Cero permanece incluido en ambas situaciones. Así cada reducción conserva los saltos hasta cero.

Para certificar ∑u_i≥S, se tiene u_i≥min(K_i,u_{i−1}+D−1), porque corregir la paridad cuesta a lo sumo uno y K_i ya tiene la paridad correcta. Por inducción, u_i≥min(K_i,i(D−1)). El paso usa K_i−K_{i−1}≤1≤D−1. Por tanto basta
$$
\sum_i(K_i-r_i)\ \ge\ \sum_{i=1}^{d}\max(0,k-i(D-1)).
$$
También basta sustituir k por K_i en cada sumando de la derecha para el orden escogido. La prueba efectiva más directa sigue siendo calcular la suma de los u_i.
