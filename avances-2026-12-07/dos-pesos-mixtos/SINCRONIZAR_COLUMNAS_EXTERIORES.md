# Sincronizar columnas con peso exterior común

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos.
Los puntos de su simplificación tienen pesos enteros positivos dados por las multiplicidades.
Fijemos una recta $A$.
Sus puntos se llaman centros.
Los $e\ge1$ puntos exteriores tienen un peso común $b\ge1$.
No limitamos los pesos de los centros.
Las rectas incluyen las parejas no contenidas en rectas mayores.

Llamemos simple a un centro si todas sus rectas distintas de $A$ tienen dos puntos.
Elijamos cualquier centro $p$.
Los rayos exteriores son las rectas por $p$ distintas de $A$, sin el punto $p$.
Ordenémoslos de cualquier manera.
Sea $g$ la cantidad de exteriores del primer rayo y pongamos $T=e-g$.

Llamemos transversales a las rectas que evitan $p$.
Definimos $H$ sumando los siguientes enteros.

1. Por cada centro no simple $x\ne p$, tomemos el máximo de $h-1$ sobre sus transversales.
   Aquí $h$ cuenta los exteriores de cada transversal.
2. Por cada transversal sin centro, tomemos $h-1$.

**Teorema candidato SCE1 a mano.**
Elijamos un entero $1\le u\le b+1$ y una lista finita $W$ de enteros positivos.
Se permite la lista vacía.
Sea $V$ su suma y $n_v$ la cantidad de apariciones de $v$.
Supongamos que
$$
                              b+V=mu
$$
con $m$ entero positivo.
Supongamos que, fuera de $p$, disponemos de los siguientes centros simples distintos.

* $mH$ centros de peso $u$.
* Para cada valor $v$ de $W$, otros $n_vT$ centros de peso $v$.

Entonces el vector $h$ de independientes de $N^*$ es una O-sucesión pura.

Las listas de pesos de las transversales pueden tener longitud arbitraria.
No se impone la restricción sobre caídas de [Peso común en el exterior](PESO_COMUN_EN_EL_EXTERIOR.md).
Aquí se necesita, en cambio, una reserva de centros simples.
Los incrementos por transversal se relacionan con [Columnas de rayos](COLUMNAS_RAYOS.md).
Las reservas permiten ordenar cada lista de incrementos por separado.

**Corolario candidato.**
Fijemos $e,b$ y un conjunto finito no vacío de pesos $S$.
Si $\min S\le b+1$ y $\gcd(S)$ divide a $b$, basta tener suficientes centros de cada peso de $S$.
Los demás centros pueden tener pesos arbitrarios.
En particular basta un solo peso repetido que divida a $b$.
También sirven, por ejemplo, $b=5$ y $S=\{2,7\}$, tomando $u=2$ y $W=(7)$.

En efecto, para $u=\min S$ la identidad de Bézout da
$$
                   \sum_{v\in S\setminus\{u\}} n_v v\equiv-b\pmod u .
$$
Podemos elegir los coeficientes no negativos reduciéndolos módulo $u$.
Esta es la lista requerida.
Para cada centro no simple hay una pareja exterior que determina su incidencia.
Parejas elegidas para centros distintos son distintas, por la intersección con $A$.
Luego hay a lo sumo $\binom e2$ centros no simples.
Además $T\le e-1$ y $H\le\binom e2$.
La última cota sale sumando $h-1\le\binom h2$ sobre todas las transversales.
Por tanto para cada peso basta sumar $\binom e2+1$ centros a las reservas indicadas.
El sumando adicional tolera incluso la elección de $p$ entre ellos.

## 2. Listas de alturas

Usamos [Transversales acotadas](TRANSVERSALES_ACOTADAS.md), §2, sin imponer cota de masa.
Pongamos $D$ igual a la masa de los centros distintos de $p$.
En el tablero de ese punto ponemos último el rayo $A\setminus\{p\}$.
Cada exterior da una columna de ancho $b$ dentro de la franja de su rayo.
Numeremos esas columnas de izquierda a derecha de $1$ a $e$.
Sea $E_i$ la cantidad de exteriores en rayos posteriores al de la columna $i$.
Las alturas son
$$
           D+bE_i,\qquad T=E_1\ge E_2\ge\cdots\ge E_e=0 .
$$

Se marcan celdas y se calcula la edad por pasos arriba o a la derecha.
Buscamos el histograma de edades hasta una marca alcanzable más cercana.
Escribamos $[r]=1+t+\cdots+t^{r-1}$ para $r>0$, con $[0]=0$.
Por la reducción citada basta realizar la suma siguiente sobre las transversales.
Una transversal con $h$ exteriores y un centro de peso $d$ aporta
$$
                       [b]\sum_{j=0}^{h-1}[d+bj].
$$
Basta poner el centro último en la descomposición por rectángulos.
Sin centro se usa la misma fórmula con $d=0$.

Para un centro $x\ne p$ sus transversales particionan los puntos exteriores.
Reunimos por ello los incrementos $0,\ldots,h-1$ de sus transversales en una lista de longitud $e$.
La base $d$ de la lista es el peso de $x$.
En cada transversal sin centro usamos una lista propia de base cero.
Contiene $0,\ldots,h-1$ y se completa con ceros hasta longitud $e$.

Cada centro simple da una lista de ceros.
Apartemos esas listas por ahora.
Ordenemos por separado las restantes en forma creciente en sentido amplio.
Para la lista $\ell$ escribamos
$$
            d_\ell,\qquad 0\le p_{\ell 1}\le\cdots\le p_{\ell e}=h_\ell
$$
para su base, sus entradas y su máximo.
Tenemos
$$
             \sum_\ell h_\ell=H,\qquad
             \sum_{\ell,i}p_{\ell i}=\sum_i E_i .                  \tag{1}
$$
En efecto cada transversal aporta $\binom h2$ a la suma de incrementos.
Sus pares de exteriores tienen extremos en rayos distintos.
Recíprocamente cada pareja de exteriores de rayos distintos pertenece a una sola transversal.
Son exactamente las parejas contadas en la suma de los $E_i$.

## 3. Construcción

Una lista de alturas positivas en una columna indica rectángulos apilados desde abajo.
Tienen todos ancho $b$ y llevan una marca en su esquina superior derecha.
Omitimos las alturas nulas.
Las copias de $W$ indican bloques de rectángulos con esas alturas, siempre en el mismo orden.

Empecemos por los centros simples fuera de las reservas, excluido $p$.
Para cada uno pongamos una capa de su altura en todas las columnas.

**Una banda por lista restante.**
Para cada $\ell$ tomemos en la columna $i$ la siguiente pila, en ese orden desde abajo.

1. Un rectángulo de altura $d_\ell+bp_{\ell i}$ si es positiva.
2. $m(h_\ell-p_{\ell i})$ rectángulos de altura $u$.
3. $p_{\ell i}$ copias de $W$.

La altura total de la pila es
$$
     d_\ell+bp_{\ell i}+mu(h_\ell-p_{\ell i})+Vp_{\ell i}
                     =d_\ell+mu h_\ell .
$$
No depende de $i$.
Por tanto empezamos cada banda desde una base común.

**Completar arriba.**
Finalmente pongamos en la columna $i$, siempre desde abajo, primero $T-E_i$ copias de $W$.
Agreguemos $mE_i$ rectángulos de altura $u$.
La altura agregada es
$$
                     V(T-E_i)+muE_i=VT+bE_i .
$$

### Contabilidad

Sumando por todas las bandas y el tramo de arriba se usaron exactamente
$$
 \begin{aligned}
    m\sum_{\ell,i}(h_\ell-p_{\ell i})+m\sum_i E_i&=meH
                         &&\text{rectángulos de altura }u,\\
    \sum_{\ell,i}p_{\ell i}+\sum_i(T-E_i)&=eT
                         &&\text{copias de }W .
 \end{aligned}
$$
Aquí se cuentan por separado los de altura $u$ que no pertenecen a las copias.
Se usó (1).
Son precisamente las contribuciones de los centros simples reservados, pues cada uno pide $e$ rectángulos.
También ocupan la altura correcta.
Sus masas suman $muH+VT$.
Agregando los demás centros y el término $bE_i$ se obtiene $D+bE_i$ en cada columna.

## 4. Contactos

Verifiquemos que cada celda usa una marca más próxima en su propio rectángulo.
Asignemos a cada celda la suma de coordenadas de su esquina superior derecha.
Basta que esa suma no disminuya al subir ni al avanzar a la derecha.
En efecto toda marca alcanzable tendrá suma al menos igual a la asignada.
La distancia es la diferencia de sumas.

Al subir, la monotonía es inmediata.
Al pasar entre columnas, la abscisa de la esquina crece en $b$.
En la fila considerada su ordenada en la columna siguiente nunca es inferior a la fila.
Así los rectángulos de altura $u$ están protegidos por $u-1\le b$.

Las capas de los centros simples no reservados tienen los mismos cortes en todas las columnas.
En cada banda la primera altura es no decreciente hacia la derecha.
Luego una fila de ese primer rectángulo tiene a la derecha una esquina de ordenada no menor.
En cada columna, la pila de copias de $W$ termina en la cima de la banda.
Su cantidad no decrece hacia la derecha.
Por tanto la pila de esas copias en una columna es un sufijo de la siguiente.
Cada corte en esa pila se repite a la misma altura a la derecha.

Finalmente las copias de $W$ en el tramo de arriba parten de la misma base.
Su cantidad $T-E_i$ no decrece hacia la derecha.
Ahora la pila correspondiente es un prefijo de la siguiente y de nuevo coinciden los cortes.
No se requiere ninguna condición sobre las alturas individuales dentro de $W$.

Esto cubre todos los contactos existentes.
Cada rectángulo de altura $v$ aporta $[b][v]$.
Por los §§2 y 3 se realiza exactamente el objetivo.
La reducción del tablero da SCE1. $\square$


## 5. Control auxiliar

El [programa](control_sincronizar_columnas_exteriores.py) genera 162 geometrías con hasta trece exteriores.
Se incluyen la lista vacía, pesos repetidos y casos con $u=b+1$.
En 87 geometrías aparece $H>0$.
En las demás todos los exteriores pertenecen a un solo rayo de $p$.
Se comprobaron 75 973 transversales y 1 613 183 celdas.
Se calculó cada edad mediante sus vecinas y las marcas.
Los histogramas coincidieron con la fórmula simétrica de las transversales.
Esta comprobación acompaña la prueba a mano.

El [registro](sincronizar_columnas_exteriores.log) se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_sincronizar_columnas_exteriores.py | diff - sincronizar_columnas_exteriores.log
~~~
