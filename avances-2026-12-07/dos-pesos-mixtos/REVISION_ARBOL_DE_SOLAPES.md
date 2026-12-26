# Revisión del Árbol de solapes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos lecturas

Conforme en ambas vueltas con [Árbol de solapes](ARBOL_DE_SOLAPES.md), §§1–7.
Revisé el criterio para una lista fija de orígenes que funciona en todo peso positivo.

- La suma de las pérdidas coordenadas es nula al evaluar el perfil.
  Esto hace conexos los subniveles del árbol y también fuerza la misma lista de etiquetas de aristas en cualquier árbol de solape total máximo.
  En la construcción inversa de los cilindros un ciclo nuevo requeriría que los tres aumentos de un monomio queden fuera de la unión.
  La cota de grados es válida aun cuando haya cancelaciones, pues la mayor etiqueta de arista en grado excede el grado de cada vértice.
- Contrasté los bloques con las componentes de los aumentos.
  En la primera fila el aumento en el eje ausente no puede coexistir con otro en el mismo sitio.
  En la segunda ningún sitio puede aumentar en el índice del bloque unitario.
  En la tercera no puede subir en dos a la vez.
  Si hay una coordenada nula, el lado opuesto entero está en el borde y el vértice que aumenta la coordenada nula debe ser sitio.
  Esta última condición coincide con la del borde de [Inserción por sicigias](INSERCION_POR_SICIGIAS.md).
- En el §5 las dos coberturas a través del plano de corte bastan para la divisibilidad.
  Cada franja trasladada ocupa toda su altura antes de la escalera.
  La expansión de la serie da una recta por cada lista y una por cada pareja mixta, aun si hay masas iguales.
  Para el último eje la ausencia del monomio de exponente $(a,r)$ obliga a cubrir ambas potencias de grado $B-1$, imposible mediante una sola caja adicional.
  La exclusión $u_1\ne r$ en la separación importa.
  Con $u_1=r$ las etiquetas $(a,r,0)$ y $(0,0,B)$ dan la solución ordinaria al tocarse en $(a,r,B)$.
- Verifiqué la [clasificación de los maximales defectuosos](REVISION_INSERCION_POR_SICIGIAS.md), §2.
  Si un sucesor está fuera de la base y en un único cilindro, cualquier aumento suyo en la unión permanece en ese cilindro.
  Por tanto cada componente sin sucesor inicial tiene eje único, que pertenece a la componente.
  El primer sucesor inicial alcanzable en una componente mixta estaría en el mismo cilindro y se uniría directamente al eje.
  Esto equivale a igualdad de alturas de las dos fibras contiguas.
  Cuando la fibra inicial es vacía, basta comprobar sus aumentos transversales en el origen.
  En particular la supresión de un solo ápice del §6 produce exactamente el defecto declarado.

## 2. Control independiente

Escribí y ejecuté el [programa propio](revision_arbol_de_solapes/prueba.py) antes de mirar el del autor.
Reproduje el [registro propio](revision_arbol_de_solapes/prueba.log) y el del autor sin diferencias.

En masas tres a cinco probé 1285 elecciones de cilindros no todos vacíos y sin cruces en grado $n-2$.
Contrasté dos desempates del árbol de peso máximo, la conexidad de cada subnivel y las multiplicidades por bloques.
De los 930 perfiles de rayos y todas las elecciones no vacías de sitios compatibles resultan 42 852 pruebas, de las cuales 12 153 son positivas.
El criterio concuerda con la serie y la pureza de los monomios añadidos directamente en peso uno.
En los 15 498 ensayos donde solo se pide la serie, incluyendo los puros, comparé además todos los maximales con la clasificación indicada.

También verifiqué en pesos uno y tres los dos casos del §6 y 27 instancias de cuatro puntos, 90 instancias con una lista de dos puntos y 64 con ambas listas de tamaño al menos tres.
En las últimas comprobé el numerador original por el perfil de las rectas y 16 casos de recuperación del árbol ordinario con $u_1=r$.

## 3. Ampliación por tres brazos

Conforme también en dos vueltas con el §8 agregado.
Los caminos entre los tres mínimos contienen todas las hojas y por tanto el árbol.
La mediana puede ser uno de esos mínimos, incluso con elecciones repetidas.
La condición de testigo por paso positivo es correcta porque el eje decreciente mantiene la coordenada del padre en el ápice y los otros dos ejes la superan.
Si la etiqueta se repite, cada aparición debe estar al comienzo de su brazo respectivo.
El emparejamiento por masa tiene cadenas y no ciclos debido al descenso estricto por cada flecha.

Amplié el programa propio antes de consultar el del §8.
Retuve un árbol por familia de cilindros, elegí tres mínimos y calculé su mediana por intersección de caminos.
Contrasté la prueba por brazos con los bloques en los mismos 42 852 ensayos, incluidas las 930 verificaciones de descomposición por cadenas y los 12 153 casos positivos con sitios justificativos distintos.
Reproduje el registro ampliado propio y el adicional del autor sin diferencias.
