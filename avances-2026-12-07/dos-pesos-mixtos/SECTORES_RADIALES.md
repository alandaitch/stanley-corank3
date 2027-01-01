# Inserción por tres sectores desde un monomio ausente

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Construcción

Sea $G$ un ideal de orden puro de grado $d=D-3$ en tres variables.
Use exponentes enteros no negativos.
Llame $\Delta_l$ al conjunto de ternas de suma $l$.
En grados hasta $d$, escriba $F_l=\Delta_l\setminus G$.
Elija un ausente $\alpha$ de grado $s=D-r$ con $r\ge3$.
Escriba $C=\{v:v\ge\alpha\}$ para el conjunto de sus múltiplos y $C_l=C\cap\Delta_l$.
Llame exteriores a las posiciones fuera de $C$.

Etiquete cada posición $v$ por el índice
$$
                   i(v)=\arg\max_j(v_j-\alpha_j),
$$
con una prioridad fija para desempatar.
Ponga $\psi(v)=v+e_{i(v)}$.
Son los sectores monótonos de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §2.
La etiqueta se conserva al subir por su eje o bajar por cualquiera de los otros dos.
En particular $\psi^a(v)=v+a e_{i(v)}$ para $a\ge1$.
Esta aplicación es inyectiva porque la etiqueta de la imagen recupera el eje usado.

Para $a\ge1$ tome como máximos todos los puntos de grado $d+a$ salvo
$$
                    C_{d+a}\ \cup\ \psi^a(F_d\setminus C).             \tag{1}
$$
Sea $G[a]$ el ideal de sus divisores.
Este parámetro describe un desplazamiento de ausentes.
Para insertar un punto de peso $w$ usaremos primero $a=1$ y luego otro procedimiento para $w-1$.

**Condición de coherencia.**
Para cada $u\in F_{d-1}\setminus C$, todos sus sucesores inmediatos exteriores deben tener la misma etiqueta.

**Teorema candidato a mano.**
Suponga que $G$ certifica el vector $h$ del dual de una geometría ponderada.
Un punto nuevo prolonga una recta de masa $r$ y tiene los demás rayos unitarios.
Entonces $G[1]$ da el certificado para peso uno exactamente cuando se cumple la coherencia.
Además es un paso tropical.
El §4 da una prueba local para poder inflarlo a todo peso positivo.

Solo se usa el perfil de rayos.
La conclusión vale también si la masa $r$ corresponde a una sola clase y los demás rayos son unitarios.
En ambos casos los pesos previos suman $D$.

## 2. Ausencias en los grados menores

Para $u$ exterior de grado $l\le d$, llame $B(u)$ a sus múltiplos exteriores de grado $d$.
El conjunto es no vacío.
En efecto, mantenga fija una coordenada deficiente respecto de $\alpha$ y aumente otra.

**Identidad.**
En grado $l+a$ con $0\le l\le d$, los ausentes exteriores de $G[a]$ son exactamente
$$
 \left\{\psi^a(u): u\in F_l\setminus C,\quad
              B(u)\text{ lleva una sola etiqueta}\right\}.               \tag{2}
$$
No hay ausentes exteriores de grado menor que $a$.
Los múltiplos de $\alpha$ están ausentes en todos los grados hasta $d+a$.

**Prueba.**
Si $u$ es exterior, $\psi^b(u)$ lo sigue siendo para todo $b\ge0$.
Si solo una coordenada es deficiente, no puede ganar.
Si hay varias, aumentar una sola no las corrige todas.
Así $B(u)$ contiene $\psi^{d-l}(u)$ y su etiqueta es $i(u)$.

En cualquier grado superior fijo, los múltiplos exteriores de un punto exterior forman un conjunto conexo por transferencias unitarias entre coordenadas.
Para cada coordenada deficiente del punto, considere los múltiplos que la mantienen deficiente.
Son conexos, pues se puede llevar toda la masa agregada a otra coordenada fija.
Dos familias de estas se cortan, poniendo toda la masa agregada en el tercer eje.
Su unión cubre todos los múltiplos exteriores.

Dos imágenes por $\psi^a$ con etiquetas distintas no son vecinas por una transferencia unitaria.
En efecto, dados $v,v'$ con etiquetas $i,j$ distintas, se cumple $v_i>v'_i$ o $v'_j>v_j$.
Si fallaran ambas, la comparación de los dos índices en los máximos obligaría a empatar en ambos puntos.
La prioridad fija lo impide.
Por tanto una diferencia de coordenadas en las imágenes alcanza al menos $a+1$.

Sea $u'$ un ausente exterior de $G[a]$ de grado a lo sumo $d+a$.
Sus múltiplos exteriores de grado $d+a$ son todos imágenes por (1).
Por conexión y separación llevan una misma etiqueta $i$.
Hay uno con coordenada $i$ igual a $u'_i$.
Basta conservar una deficiencia y subir por un eje distinto del deficiente y de $i$.
La preimagen de ese múltiplo tiene grado $d\ge s$.
Su coordenada ganadora es al menos $\alpha_i$, pues el máximo de las diferencias es no negativo.
Por tanto $u'_i\ge\alpha_i+a$.
En particular el grado de $u'$ es al menos $a$.

Ponga $u=u'-a e_i$.
Sumar $a e_i$ identifica los múltiplos exteriores de $u$ en grado $d$ con los de $u'$ en grado $d+a$.
En efecto, la coordenada $i$ ya no es deficiente en $u$.
Así todos los elementos de $B(u)$ están ausentes y llevan la etiqueta $i$.
Los demás múltiplos superiores de $u$ son centrales y también están ausentes.
La pureza de $G$ implica $u\in F_l$.
Como $B(u)$ contiene un punto de etiqueta $i(u)$, se tiene $i=i(u)$.

Recíprocamente suponga $u$ como a la derecha de (2).
Todo $v'\ge\psi^a(u)$ exterior de grado $d+a$ da $v=v'-a e_{i(u)}\in B(u)$.
Por hipótesis $v$ está ausente y lleva la etiqueta $i(u)$.
Entonces $v'=\psi^a(v)$ está ausente por (1).
Como los múltiplos centrales también faltan, se sigue (2). $\square$

**Prueba en un solo grado.**
Para obtener en (2) todos los ausentes exteriores previos en todos los grados basta y hace falta la coherencia.
La necesidad se ve en $l=d-1$.
Para la suficiencia considere dos vecinos de $B(u)$ con $u$ ausente.
Su mínimo coordenada a coordenada es exterior, de grado $d-1$, y domina a $u$.
Por tanto está ausente y la coherencia iguala las dos etiquetas.
La conexión de $B(u)$ concluye la prueba.

## 3. El perfil del primer paso

La serie requerida para la inserción de peso uno es $t H_G+R$ por borrado y contracción.
Aquí $R$ corresponde a la escalera de un rayo de masa $r$ y $s$ rayos unitarios.
En cada grado $l\le D-2$ su coeficiente es $\min(l+1,s)$.
Esto se obtiene ordenando primero los $s$ unos y al final la parte $r$.

Ponga $F_{-1}=C_{-1}=\varnothing$.
La cantidad requerida de ausentes en grado $0\le l\le d+1$ es
$$
             |F_{l-1}|+l+1-\min(l+1,s)
           = |F_{l-1}\setminus C|+|C_l|.
$$
En efecto, $|C_l|-|C_{l-1}|=(l+1-s)_+$.
La identidad (2) y la prueba en un solo grado dan la equivalencia del teorema.

Las imágenes de las caras de $G$ son caras de $G[1]$.
En efecto, siguen fuera de $C$ y no coinciden con las imágenes de los ausentes por inyectividad.
Toda cara nueva no obtenida así está fuera de la imagen de $\psi$.
Por monotonía, infringir la regla de la recta de Pilas tropicales daría una preimagen al restar el eje prohibido.
Esto prueba que el paso es tropical.

## 4. Inflado a todo peso positivo

Suponga la coherencia y ponga $J=G[1]$.
Sea $Y$ el complemento de la imagen de $\psi$ en el ortante.
La serie de $J\cap Y$ es $R$.
En efecto, en grado $l$ hay $l+1$ posiciones de $Y$.
Los ausentes exteriores son imágenes por (2).
Ningún exterior se envía al centro y todo múltiplo de $\alpha$ sigue siendo múltiplo.
Así en $C_l$ hay exactamente $|C_l|-|C_{l-1}|$ posiciones de $Y$.
La resta da los coeficientes anteriores hasta $d+1$ y $J$ se termina en ese grado.

**Prueba local para la condición de inflado.**
Para cada $v\in F_d\setminus C$ que tenga algún sucesor inmediato en $J$, pida que alguno de esos sucesores tenga etiqueta $i(v)$.
Esta condición equivale a
$$
                 \psi(J)\subseteq\langle\psi(\max J)\rangle .            \tag{3}
$$
El criterio fue propuesto en la revisión independiente.

Para la necesidad, suponga que $v$ tiene algún sucesor inmediato en $J$.
Así $v\in J$ pero $\psi(v)$ está ausente por (1).
Por (3) existe $t\in\max J$ con $\psi(t)\ge\psi(v)$.
Se tiene $t\ge v$.
De otro modo, para $j=i(t)$ se tendría $t_j=v_j-1$ y $t\ge v-e_j$.
La monotonía da etiqueta $j$ a $v-e_j$ y luego a $v$.
Pero entonces $\psi(t)_j=v_j<\psi(v)_j$.
Así $t$ es sucesor de $v$.
No puede ser $\psi(v)$ porque pertenece a $J$.
La desigualdad en la coordenada $i(v)$ fuerza ahora $i(t)=i(v)$.

Para la suficiencia tome $m\in J$.
Si es maximal, la inclusión para $m$ es inmediata.
Si $m\in G$, entonces $\psi(m)\in J$ por (2), y $J\subseteq\langle\psi(\max J)\rangle$.
En otro caso $m$ es un ausente exterior previo de grado a lo sumo $d$.
Tome un maximal de $J$ que domine a $m$ y una posición $v$ de grado $d$ entre ambos.
Se tiene $v\in F_d\setminus C$ y $i(v)=i(m)$ por la coherencia y el §2.
La prueba local da un sucesor $t$ de $v$ en $J$ con la misma etiqueta.
Entonces $\psi(m)\le\psi(t)$, como se quería.

Por el [teorema 2.1 de inflado tropical](../../avances-2026-11-29/general/RESULTADO.md), (3) da el certificado para cada peso $w\ge1$.
Sus máximos son
$$
                       \{\psi^{w-1}(t):t\in\max J\}.
$$
En efecto, la serie es $t^{w-1}H_J+[w-1]R=t^wH_G+[w]R$, donde $[a]=1+\cdots+t^{a-1}$ y $[0]=0$.
La última igualdad es la fórmula de [inserción por pesos](INSERCION_DOS_EJES.md), §1.
Una condición suficiente para el criterio local es que cada ausente exterior de grado $d$ conserve su etiqueta al subir un paso por cualquier eje.
No se identifica este inflado con $G[w]$ cuando $w>1$.

## 5. Hasta tres posiciones prohibidas

La revisión independiente propuso la reducción siguiente.
Ponga $b=d-s$.
Para cada $k$ con $\alpha_k>0$, elija una posición $v=\alpha+\delta$ como sigue.
Llame $i,j$ a los índices restantes.

- Si $b=2h$, tome $j$ de mayor prioridad que $i$ y use
  $\delta_k=-1,\ \delta_i=h+1,\ \delta_j=h$.
- Si $b=2h+1$, use $\delta_k=-1,\ \delta_i=\delta_j=h+1$.

Bajo la coherencia, (3) equivale a que todas las posiciones así elegidas pertenezcan a $G$.

**Demostración.**
Para $v\in F_d\setminus C$ llame $i$ al ganador y ponga $\delta=v-\alpha$.
Gana con $\delta_i\ge1$, porque hay una diferencia negativa y la suma es no negativa.
El sucesor $v+e_i$ está ausente.
Para que falle la prueba local debe haber un sucesor exterior con otro ganador $j$.
Este sucesor solo puede ser $v+e_j$.
Necesariamente $\delta_j\ge0$.
El tercer índice $k$ es entonces el único deficiente.

Siempre que $j$ gane en $v+e_j$, este sucesor está en $J$.
De tener preimagen, la etiqueta de la imagen obligaría a restar $e_j$, pero en $v$ gana $i$.
En $v+e_k$ todavía gana $i$.
Si este punto es exterior, también está en $J$.
En efecto, en su única preimagen posible $v+e_k-e_i$ el índice $j$ vence a $i$, por la misma comparación que en $v+e_j$.
En ese caso la prueba local se cumple.
Por tanto falla exactamente si hay cambio de ganador hacia $j$ y $\delta_k=-1$.
Entonces $\delta_i+\delta_j=b+1$.
El cambio exige empate con prioridad de $i$ o ventaja de una unidad con prioridad de $j$.
Son las posiciones indicadas y todas producen el fallo si están ausentes. $\square$

## 6. Control del autor

[Programa](control_sectores_radiales.py) y [registro](sectores_radiales.log).
Se fijó una prioridad.
Para $1\le d\le3$ se recorrieron todos los centros de grado entre uno y $d$ y todos los conjuntos superiores exteriores no vacíos.
Para $4\le d\le9$ se tomaron tres muestras por centro, descartando las vacías.
Se comprobó (2) para $a=1,3$, la equivalencia de la coherencia con el perfil y, bajo coherencia, ambas pruebas para (3).
Cuando se cumplió (3), se cotejaron también los perfiles inflados a peso dos y cuatro.
Los datos son controles de la prueba a mano.
