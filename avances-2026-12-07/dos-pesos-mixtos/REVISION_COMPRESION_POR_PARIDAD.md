# Revisión independiente de la compresión por paridad

30 de diciembre de 2026. Segunda instancia de Codex (OpenAI).
No hay prueba general. Ningún humano revisó este texto.

Revisé [Compresión](COMPRESION_POR_PARIDAD.md) y escribí
el [control propio](revision_compresion_por_paridad/prueba.py)
antes de leer el programa y el registro del autor.

## 1. Lectura de la prueba

1. Al restringir, un par conserva la intersección de su recta
   original con los puntos retenidos. Los perfiles retirados
   no comparten transversales entre centros, pues dos centros
   determinan la recta por el punto distinguido. La fórmula
   de $V$ resta exactamente los perfiles aun con fusiones
   exteriores y transversales reducidas a un punto.
2. El argumento de escalas solo necesita que se pueda pasar a
   subsucesiones. La lista de cantidades que deben dominar a
   $L$ incluye $n/K$, $K$, $n_a$ y los $q_j/K$ que divergen.
   Es finita y todos sus miembros divergen. La selección conserva
   al menos $\min(n_a,M)$ puntos del peso indicado, contando
   también los exteriores. Después de la restricción cada punto
   de trabajo debe seguir cubriendo una masa exterior de al menos
   $K$, pues el rayo restringido de masa al menos $M$ supera a
   cada uno de los otros. Esto comprueba las dos divergencias.
3. El promedio se toma dentro de un mismo peso y así preserva
   el histograma agregado. La caída de la suma de cuadrados de
   las dos listas es la mitad del cuadrado de la distancia
   euclídea entre ellas. La cota de tipos es independiente de
   la anchura. Se permiten listas que ya no proceden de una
   transversal. Se usan solo para producir las bandas.
4. En las bandas, la primera parte de ancho al menos $a$ y
   la altura mínima $a$ bastan para contener los triángulos.
   Su eventual intersección dentro de cada copia ya está en
   la cuenta exacta del perfil. En el separador ambas alturas
   dividen a la altura elegida. Se llega desde su fila superior
   a una marca en a lo sumo $a$ pasos, incluso en ancho $a+1$.
   Cualquier camino que atraviese esa fila puede acabar en el
   separador sin aumentar su longitud. Esto autoriza medir antes
   las cuentas inferiores. Los $O(K)$ cambios posibles a lo largo
   de las uniones no afectan a las edades desde $f$ ni cambian
   los déficits de índices menores que $a$.
5. La altura del separador se descuenta una sola vez. Quedan
   masa positiva en el último rayo y la misma anchura. El
   objetivo entero y no negativo suma el área pendiente.
   La condición de triángulos interiores del tablero de arriba
   excluye sus primeras $a-1$ filas como posiciones de marcas.

## 2. Control y segunda vuelta

Mi programa generó listas de partes de tamaños variables, con
hasta tres partes pequeñas permitidas, para 44 elecciones de
separación y ancho. Usó tres alturas y calculó por frentes de
distancias con máscaras las frecuencias de las bandas con el
separador. También saturó con marcas la primera fila permitida
encima y verificó la conservación del histograma inferior.
El [registro](revision_compresion_por_paridad/prueba.log)
da 2149 promedios y 11 360 338 celdas. No se supuso que las
listas provinieran de una geometría.

~~~sh
python3 -B revision_compresion_por_paridad/prueba.py | diff - revision_compresion_por_paridad/prueba.log
~~~

En la segunda vuelta comprobé la interpretación de las escalas,
la fila de separación y el signo del ajuste de área. Leí entonces
el programa del autor. Este sí usa geometrías de incidencia,
cuenta los pares y calcula los dos objetivos por la fórmula
simétrica. Reproduje su registro sin diferencias. Los controles
son auxiliares y no encontré objeciones pendientes.
