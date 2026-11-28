# Franjas con parte impar hasta quince, sin simetrías

**Teorema.** Sea d un divisor común de todos los tamaños de rayo.
Supongamos que la parte impar de d pertenece a {1,3,5,7,9,11,13,15}.
Si toda exterior tiene hasta d+1 puntos, el dual ponderado admite un ideal puro.
El peso central y el multiplicador exterior común son enteros positivos independientes.
No pedimos divisibilidad de ninguna multiplicidad de longitudes exteriores.

Por las [franjas por mitades](../geometry/FRANJAS_POR_MITADES.md) alcanza resolver rectángulos.
Sean b₁≥⋯≥bᵣ₋₁≥0, con bᵣ arbitraria.
Suponemos Σjbⱼ divisible por r.
Para r par, el corte central reduce al ancho r/2 sin dividir las cantidades.
Hasta r=15 resolvemos los anchos impares según lo siguiente.

Quitamos primero bᵣ filas completas y luego bᵣ₋ᵢ filas (i,r−i) por i creciente.
Para r=2m+1 se usan todos los i desde uno hasta m.
Los dos derechos menores siguientes tendrán anchos m,m+1 y altura común h.
Las demandas residuales son ρᵢ=bᵢ−bᵣ₋ᵢ, decrecientes, con área rh.
La costura en m recibe el último corte del prefijo.
En ancho par ese corte estaba en m−1, también alcanzado por m.

## Repartos para tres, cinco y siete

Con ancho tres sólo quedan unidades. La división 1+2 es inmediata.
Con cinco, demos a la izquierda de ancho dos min(ρ₂,h) doses.
Llenemos el resto de esa izquierda con unidades.
Si sobran doses, no se movió ninguna unidad y la derecha mantiene su monotonía.
Si se agotan, la derecha sólo recibe unidades.
La suficiencia de unidades cuando se agotan sigue del área total 5h.

Con siete, la izquierda mide tres y la derecha cuatro.
Demos a la izquierda min(ρ₃,h) treses.
Si sobran treses, la derecha tiene suficientes unidades para emparejarlos.
En efecto, un ancho cuatro requiere únicamente que la cantidad de unos supere o iguale la de treses.
Tras consumirlos, admite cualquier número de doses.
Cuando se agotan los treses, llenemos la izquierda con filas (1,2) y luego unidades.
La monotonía ρ₁≥ρ₂ garantiza las unidades para los pares.
Si no alcanzan los doses, sí alcanzan unidades para completar el área izquierda.
La derecha sin treses acepta libremente lo que reciba.

## Conos usados por la verificación finita

Un cono de demandas es cerrado por suma. En todos exigimos demandas enteras no negativas.
Aquí sólo consignamos condiciones suficientes para construir el rectángulo.
El área debe ser múltiplo de su ancho. El último coeficiente siempre es libre.

| Ancho | Condiciones suficientes |
|---|---|
| 1,2 | cualquiera |
| 3 | b₁≥b₂ |
| 4 | b₁≥b₃ |
| 5 | u=b₁−b₄≥0, v=b₂−b₃≥0, 2u≥v |
| 6 | b₄≥b₅, b₁−b₅≥b₂−b₄≥0 |
| 7 | b₄≥b₅≥b₆; u=b₁−b₆, v=b₂−b₅, z=b₃−b₄ son no negativos; 3u+2z≥v, 4u+v≥2z |
| 8 | b₅≥b₆≥b₇; u=b₁−b₇, v=b₂−b₆, z=b₃−b₅ son no negativos; u≥z |

Para cinco, tras los pares complementarios quedan u unidades y v doses.
Con h=(u+2v)/5, el reparto anterior funciona si u≥v−h cuando v≥h.
Esto equivale a 2u≥v. Si v<h se cubre toda la derecha con unidades.

Para siete quedan u,v,z y h=(u+2v+3z)/7.
Si z≥h, la derecha necesita u≥z−h.
Si z<h, a la izquierda bastan u≥h−z y el área total disponible.
Son exactamente 4u+v≥2z y 3u+2z≥v.
Para seis y ocho basta plegar una vez y aplicar los conos de tres o cuatro.
Las desigualdades entre los términos altos consecutivos impiden saltar una costura inicial.
Con cinco, el único salto potencial, de uno a la costura dos, está permitido.

## Reducción finita en 9,11,13,15

Tomemos r=2m+1. Escribamos nⱼ=ρⱼ−ρⱼ₊₁ para j<m, y nₘ=ρₘ.
Así el residual suma nⱼ copias del perfil (1,…,1) de longitud j.
Quitamos múltiplos de r de cada nⱼ.
Cada lote de r copias admite m a la izquierda y m+1 a la derecha.
Esto produce áreas en la proporción exacta.
Los dos perfiles añadidos son decrecientes y satisfacen los conos correspondientes.

Para 0≤nⱼ<r enumeramos todas las posibilidades con área divisible por r.
Buscamos vectores x,y en ambos conos, tales que x+y=ρ y Σjxⱼ=mh.
El [enumerador](reparto_impar.cpp) prueba valores enteros exhaustivamente.
Comienza cerca de la proporción ideal y ensancha hasta incluir todas las asignaciones.
La coordenada x₁ queda fijada por el área.
Con r=9,11,13 pasan respectivamente 729, 14.641 y 371.293 residuos.
Para quince pasaron 11.390.615 de 11.390.625.

En cada uno de los diez residuos pendientes ensayamos sumar quince copias de cualquier capa.
Las 70 ampliaciones admitieron reparto dentro de los conos.
Si la demanda original contiene tal lote, aplicamos esa reparación y distribuimos proporcionalmente los demás.
En caso contrario, el residual original coincide con una de las diez excepciones.
Las [diez listas de filas](parches_quince_franjas.json) dan diagramas directos.
La primera fila contiene el corte siete u ocho. La costura previa queda cubierta.
El [verificador de los diagramas](parches_quince_franjas.py) comprueba multiplicidades y todas las filas vecinas.
Este uso de tablas finitas completa la inducción. □

**Reproducción.** Compilar y ejecutar desde esta carpeta.

~~~sh
g++ -std=c++17 -O3 reparto_impar.cpp -o /tmp/reparto_impar
for d in 9 11 13 15; do /tmp/reparto_impar "$d"; done
python3 parches_quince_franjas.py revisar
python3 franjas_impares.py
~~~

La lectura de los diez parches utiliza sólo enteros. El buscador opcional usa Z3.
Los [controles de geometrías](franjas_impares.py) verificaron 63 espacios y 375.122 casillas.
La [auditoría independiente](../geometry/rev_impares_atomos.cpp) usó átomos de suma cero.
Reconstruyó los cuatro anchos sin recorrer las mismas cajas de residuos.
El [control de parches](../geometry/rev_impares_atomos.py) verificó además las diez costuras.
[Registro de la revisión](../geometry/rev_impares_atomos.log).
