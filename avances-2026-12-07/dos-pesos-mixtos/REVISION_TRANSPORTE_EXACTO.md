# Revisión independiente del transporte exacto

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Leí el enunciado antes de consultar los archivos del autor.
Partí del [criterio de tres diagramas](../../continuacion-ponderada/raiz/ANCLA.md).
Revisé su extensión a cualquier corrango $c\ge2$.
Llamo $D=T-c+1$, $r=f+D-1$ y supongo $f\ge D+2$.

**Meseta a mano.**
La serie objetivo es $[f]R+t^fQ$, con $[f]=1+t+\cdots+t^{f-1}$.
Como $R$ tiene grado $D$, los coeficientes en $D,D+1$ coinciden.
En cada caja, escriba $\alpha$ para el maximal en exponentes.
Su grado es $r\ge2D+1$.

Sobre el espacio real de monomios de esa caja use
$$
 B=\sum_i\partial_i,\qquad
 A x^\beta=\sum_i(\alpha_i-\beta_i)x^{\beta+e_i}.
$$
Son adjuntos para monomios ortogonales de norma cuadrada $\prod_i\binom{\alpha_i}{\beta_i}^{-1}$.
En grado $D$ vale $BA-AB=(r-2D)I$.
Por ello
$$
 \|Av\|^2=\|Bv\|^2+(r-2D)\|v\|^2.
$$
Así $A$ es inyectivo y $B$ es sobreyectivo desde el grado $D+1$.
El operador $B$ es el mismo para todas las cajas.
Luego también es sobreyectivo en la unión.
La meseta le da biyectividad.
Su restricción a cada caja sigue siendo biyectiva.
También lo es en cada intersección, porque una biyección conserva intersecciones de subespacios.

**Crecimiento estricto.**
En una caja de grado superior $k$, llame $a$ al exponente mayor.
El último inicio de cadena simétrica es $\min(\lfloor k/2\rfloor,k-a)$.
Aparecen todos los inicios desde cero hasta ese valor.

Compruébelo por inducción, agregando al final la cadena con exponente $a$.
Una sola cadena empieza en cero.
Ponga $v=k-a$.
Cada cadena anterior iniciada en $j$ aporta el intervalo de inicios
$$
 [j,j+\min(v-2j,a)].
$$
Esto sale del producto de las dos series geométricas.
No hay huecos, pues los inicios anteriores son consecutivos.
Ningún intervalo supera $v$ ni $\lfloor k/2\rfloor$.
Si $v\le a$, basta $j=0$ para alcanzar $v$.
Si $v>a$, tome $j=\lfloor(v-a)/2\rfloor$.
Ese inicio es admisible porque el exponente anterior mayor no supera $a$.
Su intervalo alcanza $\lfloor k/2\rfloor$.

Hasta ese último inicio, los tamaños de los grados crecen estrictamente.
Para $r\ge2D+2$, la meseta exige $r-a\le D$.
Así $a\ge f-1>D$, luego hay una única dirección larga.
Para $r=2D+1$, toda caja larga cumple también $r-a\le D$.

**Intersecciones mixtas.**
Al cruzar dos direcciones distintas, cada exponente queda acotado por $D$.
Su suma $k$ no supera $2D$.
En efecto, los dos grupos de exponentes cortos cubren todas las coordenadas.
Si $k\ge D$, el exponente mayor $a$ del cruce cumple
$$
 0\le k-D\le\min(\lfloor k/2\rfloor,k-a).
$$
Por simetría, el grado $D$ tiene más monomios que el grado $D+1$.
Esto incluye $k=D$, tomando vacío el grado $-1$.
Contradice la biyectividad en la intersección.
Por tanto $k<D$.
Al prolongar los lados largos, los cruces mixtos no cambian.

**Borde $f=D+2$.**
Si una caja tiene máximo $M\le D$, intersecta a cualquier otra por debajo de $D$.
En efecto, el cruce de dos cajas distintas tiene grado superior hasta $2D$.
Se aplica la contradicción anterior.

Separe la coordenada de exponente $M$.
En las anteriores queda grado total $v=2D+1-M$, con máximo hasta $M$.
Hay inicios de cadena en $D-M$ y $D+1-M$.
En efecto, $2(D+1-M)\le v$ por $M\ge1$.
También $D+1-M\le v-M$ por $D\ge M$.
Al incorporar $M$, ambas cadenas aportan un inicio en $D$.
Por simetría la caja pierde al menos dos monomios entre $D+1$ y $D+2$.
Las cajas largas de una misma dirección ya llenan su sección en $D+1$.
Por tanto su unión no aumenta en $D+2$.
Las direcciones distintas y las cajas cortas están separadas en ambos grados.
El total perdería al menos dos monomios.
Eso contradice la identidad por hiperplanos.
En efecto, solo un hiperplano puede contener todo el exterior.
Así la caída vale a lo sumo uno.
Queda excluida cualquier caja corta.

**Separación y umbral.**
En la unión de cilindros, los solapes terminan antes del grado $D$.
Cada sección transversal tiene grado hasta $D$.
Por eso la serie de la unión, multiplicada por $1-t$, tiene grado hasta $D$.
La cola de cada fibra empieza en $f+D-d_i$, donde $d_i$ es su distancia.
Como $d_i\le D$, el primer grado perdido es al menos $f$.
La separación identifica la parte inicial con $R$.
La suma de pérdidas, sin el factor $t^f$, es $R-(1-t)Q$.

La identidad por hiperplanos se obtiene restando conjuntos generadores.
Quedan los que generan tras agregar el centro, pero no antes.
Tienen rango $c-1$ y clausura única que evita el centro.
Si la eliminación baja el rango, se toma $Q=0$.
Cada hiperplano de masa $w$ aporta su serie trasladada por $T-w$.
Su término inicial tiene coeficiente uno.
Así la distancia máxima es $w_*-c+1$.

Con peso nuevo $f'$, un cruce $v$ debe sobrevivir en cada cilindro incidente.
La condición exacta es
$$
 f'\ge |v|+1+d_i-D.
$$
Si falla, se eliminan varias copias de un mismo monomio inicialmente compartido.
También podría eliminarse una sola copia, dejando otra en la unión.
En ambos casos, restar las colas individualmente descuenta demasiado.
Ningún otro monomio compensa el exceso.
Esto prueba necesidad y suficiencia tomando también $f'\ge1$.
Como $|v|\le D-1$, se recupera la cota $\max(1,w_*-c+1)$.

**Ejemplo uniforme.**
Para la simplificación $U_{3,4}$ use pesos $(f,a,1,1)$, con $a\ge3$.
Las cajas tienen lados
$$
 (f+1,1,a),\qquad(a,f+1,1),\qquad(f,1,a+1).
$$
Para $f\ge a-1$ la unión de las primeras dos tiene serie
$$
 [f+1][a]+[a][f+1]-[a]=[f][a][2]+t^f[a].
$$
La tercera agrega $t^a[f]$ para todo $f\ge1$.
La serie total corresponde a $R=[a][2]+t^a$ y $Q=[a]$.
Si $f<a-1$, la intersección de las primeras dos tiene serie $[f+1]$.
El exceso es $[a]-[f+1]\ne0$.
Como $w_*=a+1$, el umbral alcanza la cota.

## Control independiente

Ejecuté [recorrido.py](revision_transporte_exacto/recorrido.py) antes de leer el programa del autor.
El [registro](revision_transporte_exacto/registro.txt) da los conteos por corrango.
Se requiere Python 3.10 o posterior, con las aserciones activas.

- Recorrí $2\le c\le5$, $0\le D\le3$, $f=D+3$.
  Usé todas las uniones de una o dos cajas de grado superior $r$.
  Para $D\le1$ incluí todas las de tres cajas.
  Las coordenadas están etiquetadas.
  Calculé las series por convolución e inclusión y exclusión.
- Entre 229492 uniones, 18524 tenían meseta.
  Para cada una enumeré los cruces y calculé las distancias por proyección.
  Probé cada peso desde uno hasta $f+1$.
  Los 125032 transportes coincidieron con el criterio del umbral.
  En 3616 uniones el umbral superó uno.
  Este control permite series ajenas a matroides.
- Repetí el mismo recorrido con $f=D+2$.
  Hubo 81189 uniones.
  Entre ellas, 15512 tenían meseta y caída siguiente de hasta uno.
  Las 16145 mesetas adicionales tuvieron caídas mayores y quedaron fuera.
  Verifiqué 89360 transportes en las admitidas.
  En 2104 uniones el umbral superó uno.
- Verifiqué la identidad por hiperplanos en 1360 simplificaciones uniformes $U_{c,c+1}$ ponderadas.
  Tomé $2\le c\le5$ y todos los pesos exteriores entre uno y cuatro.
- Probé el ejemplo uniforme con $3\le a\le15$ y $1\le f'\le a+5$.
  Los 182 casos dieron el umbral $a-1$.

La primera vuelta no detectó errores en el argumento.

## Segunda vuelta

Leí [la nota](TRANSPORTE_EXACTO.md) y el [control del autor](control_transporte_exacto.py) después del control independiente.
Verifiqué la normalización de los operadores y sus adjuntos.
La bajada del autor usa coeficientes uno.
Mi bajada usa las derivadas y da la misma conclusión.

Revisé el borde $f=D+2$, incluido el caso $D=0$.
Mi [registro](revision_transporte_exacto/registro.txt) distingue ambas cotas por el valor de $f-D$.
Repetí ambos programas.
Cada salida coincidió línea por línea con su registro.
El [registro del autor](transporte_exacto.log) agrupa los dos grados superiores de las parejas.

También verifiqué el ejemplo del peso inicial.
En $U_{2,3}$ con pesos $(2,1,1)$ se tiene $R=[2]$ y $S=1$.
Así $H_2=1+2t+2t^2$.
Los divisores de $X^2,XY$ dan exactamente esa serie.
El segundo maximal carece de exponente mayor que $D=1$.
Agregar colazos unitarios al dual de la matroide certificada conserva el ejemplo y $D$.

La segunda vuelta no detectó errores.
