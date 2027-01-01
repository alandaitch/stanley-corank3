# Un certificado que bloquea todos los caminos y admite tres sectores

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado candidato a mano

Fije $r\ge5$ entero.
En rango tres tome una geometría simple de $D=r+24$ puntos.
Las únicas rectas con tres puntos o más son siete rectas disjuntas, de tamaños
$$
                              r,4,4,4,4,4,4.
$$
Complete las parejas restantes con rectas de dos puntos.
Esto define una geometría porque cada pareja está en una sola recta.
Agregue un punto sobre la recta de tamaño $r$.
Las otras 24 rectas por el punto nuevo son parejas.
El nuevo punto admite cualquier peso entero $w\ge1$.

Damos un certificado previo $G$ con estas dos propiedades.

- Ningún camino de [Inserción tropical con un camino](INSERCION_CAMINO_TROPICAL.md) sirve desde $G$, ni siquiera para peso uno.
  Se permiten todos los órdenes de los ejes y todo ideal plano de relleno.
- [Inserción por tres sectores](SECTORES_RADIALES.md) funciona desde el mismo $G$ para todo peso.

La obstrucción depende del certificado y del procedimiento de camino.
No excluye otras firmas con dos etiquetas.

## 2. El certificado previo

Use $d=D-3$, $\alpha=(8,8,8)$ y el cono $C$ de sus múltiplos.
Considere las seis permutaciones $\beta$ de $(6,7,r+7)$, de grado $d-1$.
En grado $d$ omita lo siguiente.

- Todos los múltiplos de $\alpha$.
- Los sucesores inmediatos de las seis $\beta$, sin repetir.
- Las tres potencias puras.

Tome como $G$ los divisores de las posiciones restantes.
Comprobemos las ausencias en los grados menores.

Para cada elección del eje grande, por ejemplo $z$, los sucesores de las dos $\beta$ correspondientes tienen proyecciones
$$
                (6,7),\ (7,6),\ (7,7),\ (6,8),\ (8,6).
$$
La altura se recupera por el grado.
Los cinco tienen $z\ge r+7$ y suma transversal a lo sumo 14.
Ninguno es vecino de $C$ por una transferencia unitaria.
En efecto, faltan al menos dos unidades para alcanzar 8 en ambos ejes transversales.
Tampoco son vecinos de las otras dos familias, por la diferencia de al menos cuatro en el eje grande.
Las potencias puras están separadas de todas estas familias y de $C$.

Una posición de grado $d-1$ está ausente exactamente cuando faltan sus tres sucesores.
Estos son vecinos dos a dos.
Si están en $C$, la posición misma está en $C$, por mínimo coordenada a coordenada.
En el grupo con eje grande $z$, la proyección de la posición debe figurar en la lista, junto con sus dos incrementos planos.
Solo sirven $(6,7)$ y $(7,6)$.
Las potencias puras aisladas no aportan ausencias inferiores.
Por tanto en grado $d-1$ faltan el cono y las seis $\beta$.
Estas forman tres parejas separadas entre sí y del cono.
Ya no pueden contener tres sucesores de una posición.
En grados menores falta solo el cono, pues la operación de tomar los puntos con todos sus sucesores en el cono lo reproduce un grado más abajo.

Hasta grado $d$, cada recta de tamaño $b$ de una geometría simple requiere
$\binom{l-D+b+2}{2}$ ausencias en grado $l\ge D-b$ y cero antes.
Se suman los aportes, por la fórmula del numerador de $(1-t)^3H$.
Los términos de los puntos empiezan en $D-1$.
El cono da el aporte de $b=r$.
Las seis rectas de cuatro requieren seis ausencias en grado $d-1$ y 18 en grado $d$.
Son las seis $\beta$ y las $3\cdot5+3$ ausencias adicionales descritas.
Así $G$ certifica el perfil previo.

## 3. Imposibilidad del camino

Por simetría tome el camino en $x,y$ y las alturas en $z$.
Escriba $P_l$ para el punto del camino con suma $l$ y $h_l$ para la altura del relleno en esa columna.
Según [Perfiles del camino](PERFILES_DEL_CAMINO.md), §2, la serie del relleno fuerza los defectos
$$
           a_l=D-1-l-h_l,\qquad 0\le l\le D-1,
$$
a tener una copia de cada entero de 1 a $r-1$ y ceros en las demás posiciones.
Esta parte solo usa la serie, válida desde el primer paso.
El último defecto es cero y los defectos bajan a lo sumo una unidad por paso, pues las alturas no crecen.
Desde el único $r-1$ deben pasar por cada entero menor positivo antes del cero final.
No pueden repetir ninguno.
Así forman un solo tramo $r-1,r-2,\ldots,1,0$ a partir de un índice $e$, con ceros fuera.

En la columna $e$ la primera altura excluida es $D-e-r$.
Por la condición 1 de la referencia de inserción, $(P_e,D-e-r)$ debe faltar en $G$.
Su grado es 24.
La única ausencia de ese grado es $\alpha$, pues $d-1=r+20>24$.
Luego $e=16$ y $P_e=(8,8)$.

La columna anterior tiene defecto cero.
Su posición superior $v=(P_{15},D-2-15)$ es maximal del relleno y ambas coordenadas planas son positivas.
Pero $P_{15}$ es $(7,8)$ u $(8,7)$.
Entonces $v-e_x-e_y$ es una de las $\beta$ y falta en $G$.
Esto contradice la condición 2 de la inserción por camino.

## 4. Existencia por tres sectores

Use $\alpha$ y una prioridad cualquiera.
En cada grupo de cinco y en cada potencia pura gana el eje grande por al menos cuatro unidades.
Así se cumple la coherencia sobre las seis $\beta$.
Todos los ausentes exteriores de grado $d$ conservan además su etiqueta en cada sucesor inmediato.
Los §§3 y 4 de la inserción por tres sectores dan la conclusión para todo $w$. $\square$

## 5. Control del autor

[Programa](control_ejemplo_radial.py) y [registro](ejemplo_radial.log).
Para $5\le r\le12$ se enumeraron los divisores del certificado previo y de las inserciones para $1\le w\le6$.
Se cotejaron todos los coeficientes con los del numerador de la geometría.
Se comprobaron también las dos llegadas posibles al primer defecto positivo.
Estos datos ilustran la prueba a mano.

**Control cruzado de la revisión.**
Verifiqué el argumento del §3 de la [revisión](REVISION_EJEMPLO_RADIAL.md).
El [programa independiente](control_dos_colores.py) verifica para $5\le r\le18$ la monotonía en las caras, la regla de la recta y el perfil del paso corregido.
Al repetir la misma partición se pierde exactamente una posición en el grado anterior al nuevo tope en esos 14 ejemplos.
Véase el [registro](dos_colores.log).
