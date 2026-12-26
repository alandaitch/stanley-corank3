# Revisión de Cuadrados por rayos

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

El enunciado queda como candidato asistido por cómputo.
No encontré errores matemáticos ni de programación en el alcance declarado.

Preparé [un control independiente](revision_cuadrados_rayos/control.py) antes de leer el programa del autor.
También generé [su registro](revision_cuadrados_rayos/control.log) antes de consultar el registro del autor.
Usá Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B revision_cuadrados_rayos/control.py
~~~

### Argumentos a mano

- Verifiqué los siete histogramas mediante la serie de rango dos de cada recta.
  El criterio de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md) exige precisamente las series invertidas.
- En cada cuadrado, la edad dos tiene ambas sucesoras inmediatas de edad uno.
  Las demás celdas positivas tienen una sucesora marcada.
  Ningún vecino externo acorta estas distancias.
- Para la paridad, agrupé simultáneamente las dos coordenadas en parejas desde el origen.
  Un grupo parcial con una o tres celdas deja una suelta.
  Estos grupos corresponden a diferencias impares entre alturas de columnas emparejadas.
  Hay exactamente $\lfloor k/2\rfloor$.
  Cuando $G$ es impar, las paridades de las filas y las columnas coinciden por inversión.
  La suma de los signos vale $-1$.
  La suma de sus productos por pares vale $-\lfloor k/2\rfloor$.
  Esto da la segunda fórmula de (2).
- Si el primer rayo impar está prescrito, reservá esa masa en posición negativa.
  Emparejá cada masa positiva con una negativa entre las restantes.
  Esto da la cota del §4.
- La diferencia entre ambos lados de la primera desigualdad de (4) vale $2(U-R-6Q)$.
  Es no negativa por (1).
  Las dos partes positivas de (5) cuentan pares mixtos distintos sin utilizar.
  Los límites de las pendientes validan el descarte exterior mediante los dos bordes.
- Con triples, toda columna del rayo inicial cubre la misma altura exterior.
  Esto protege el patrón $210$ de otras marcas superiores.
  Los pares de unitarios de las rectas $112$ siguen contando en $U$.
  Cada uno aporta una suelta en el balance después de reservar su cuadrado.
- Confirmé la consecuencia por [Diferencias](DIFERENCIAS.md), fórmula (2), con $z=4$.
  Una masa superior a cuatro sigue superando cuatro después del recorte.
  En efecto, cada recta contiene al menos dos puntos.

### Control independiente

Recorrí los bordes $d=20$ e $y=40$ del §6.
El margen resulta no negativo.
Quedan 2.631 cuaternas de margen negativo.
Enumeré particiones de $z$ en partes de tamaño hasta $m$.
Repartí los dobles exteriores mediante composiciones débiles.
Incluí una última entrada para los rayos sin unitarios.
Permití empates sin ordenar sus dobles.
También permití un rayo empatado con más dobles que el principal.
Esto agranda el recorrido y repite perfiles.

Calculé $U,V$ sumando sobre parejas de rayos.
Para cada rayo conté directamente las parejas de unitarios exteriores a ese rayo.
Recorrí $R$ desde su máximo mientras fallaba (3) con el mayor $Q$ permitido.
Bajar $R$ nunca aumenta la cota de $R+Q$.
En los dos fallos, el mayor $Q$ es cero.

| Valor de $z$ | Cuaternas pendientes |
|---|---:|
| 2 | 474 |
| 3 | 429 |
| 4 | 452 |
| 5 | 479 |
| 6 | 486 |
| 7 | 311 |

Los 9.118.918 desgloses dejaron solo las dos excepciones del manuscrito.
Recalculé las distancias por recurrencia desde las sucesoras y por mínimos entre marcas.
Los histogramas resultaron $(9,12,6)$ y $(30,40,20)$.

Revisé además 730 perfiles de solo unitarios, sin filtrar por (5).
Para sus 2.990 elecciones del primer rayo armé dos tableros por elección.
Uno maximiza los cuadrados con la cota del §6.
El otro usa $\lfloor U/3\rfloor$ dominós.

### Control de ideales

Construí 45 geometrías para pesos centrales 1, 2 y 8.
Las dos excepciones se realizan numerando los rayos módulo tres o cinco.
Asigná el par unitario $i,j$ al doble del rayo $(i+j)/2$.
Las otras geometrías incluyen 42 con triples y una mezcla sin triples.
Completé cada geometría con las rectas ordinarias restantes.

Reconstruí las columnas del ideal mediante las edades.
Verifiqué cierre, pureza y conteo por grados.
Calculé el vector objetivo contando conjuntos generadores por tamaño.
Para eso resté los subconjuntos de cada recta.
Corregí las intersecciones sobre cada clase paralela.
Coincidieron los 135 ideales, con 49.414 monomios en total.

### Lectura posterior del programa del autor

El orden lexicográfico conserva un representante de cada perfil.
La agrupación de dobles sin unitarios conserva la cota requerida.
El cálculo distingue correctamente el primer rayo prescrito.
La prueba del máximo de $R+Q$ permite omitir los pares menores cuando alcanza.
Las dos tablas coinciden celda por celda con el cálculo independiente.
El alcance de la revisión termina en masa cuatro para rectas que evitan el centro.

## Segunda vuelta

Releí las aclaraciones sobre $k$, los saltos de altura y $z=0$.
El conteo usa saltos internos a las parejas de columnas.
La construcción con $z=0$ admite cualquier primer rayo.
Verifiqué la referencia al control de los ideales de ambas excepciones.
Los tres pesos centrales usados fueron 1, 2 y 8.
Las aclaraciones conservan las cotas y el cálculo de la primera vuelta.
No encontré objeciones pendientes. El teorema sigue como candidato asistido por cómputo.
