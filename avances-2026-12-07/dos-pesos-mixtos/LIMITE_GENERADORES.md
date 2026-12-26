# El límite local de reconocimiento es exacto en todo rango

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general de Stanley. Ningún humano revisó este texto.

## 1. Resultado

Use los registros de [Generadores locales](GENERADORES_LOCALES.md).
Cada registro consta de $r$ partes disjuntas no vacías.
Reconoce un conjunto si está contenido en su unión y toca todas las partes.

**Teorema candidato a mano.**
Para listas arbitrarias de registros, el límite $2r-1$ de la nota citada es exacto en todo rango $r\ge2$.
Esto vale incluso si se fija la cantidad correcta de registros.

Más precisamente, ponga $m=2r-1$.
Tome $E=\{0,\ldots,m-1\}$ y cualquier conjunto adicional $Q$ disjunto, posiblemente vacío.
Use el uniforme de rango $r$ sobre $E\cup Q$.
Construiremos una lista con estas propiedades.

- Todo conjunto de al menos $r$ elementos que no contiene a $E$ se reconoce una vez.
- Ningún conjunto de menos de $r$ elementos se reconoce.
- Ningún conjunto que contiene a $E$ se reconoce.

Así el único fallo minimal es $E$.
Con $|Q|=1$ hay solo dos fallos, $E$ y el conjunto completo.
Para cualquier $|Q|\ge1$, la cantidad de registros es
$$
                         \binom{m+|Q|-1}{r-1}.
$$
Es la misma que exigiría el reconocimiento correcto de todos los generadores.
Lo deducimos en el §4 sin suponer una interpretación geométrica.

La construcción no afirma que la lista proceda de un árbol.
En realidad, todo registro de la lista omite algún elemento de $E$.
Ninguno puede ser raíz sobre el conjunto completo.
Para ejemplos en árboles de rango tres véase [Incrustación](INCRUSTACION_GENERADORES.md).

## 2. Una partición de los subconjuntos no vacíos

Para un conjunto no vacío $K\subseteq E$, ordene sus elementos de menor a mayor.
Separe la lista en rachas máximas de la misma paridad.
Ponga en $D$ el último de cada racha.
Si el número de rachas es par, omita el último de la racha final.
Así
$$
 D=\{d_1<\cdots<d_l\},\qquad l\text{ impar},
$$
y las paridades de los $d_i$ alternan.
Cualquier conjunto así ocurre, tomando $K=D$.

Fije $D$ y ponga $d_0=-1$.
Defina $L$ con estas dos reglas.

- En cada hueco $d_{i-1}<x<d_i$, incluya los $x$ de la misma paridad que $d_i$.
- Para $x>d_l$ incluya los de paridad opuesta a $d_l$.

Entonces $K$ produce exactamente este $D$ si y solo si
$$
                           D\subseteq K\subseteq D\cup L.             \tag{1}
$$
En efecto, cada racha conservada termina en su $d_i$.
Los elementos anteriores de esa racha solo pueden añadirse dentro del hueco indicado.
La racha omitida, si existe, tiene paridad opuesta a la del último $d_l$.
Recíprocamente toda selección de los elementos opcionales mantiene las rachas conservadas.
Solo puede agregar una racha final, que se omite por la regla de paridad.
Esto prueba (1) y la disjunción entre los intervalos para distintos $D$.

Escriba $F=E\setminus(D\cup L)$.
Vale
$$
                 |L|=|F|=\frac{m-l}{2}.                             \tag{2}
$$
El primer hueco aporta $\lfloor d_1/2\rfloor$ elementos a $L$.
Los huecos intermedios tienen longitudes pares por la alternancia.
Aportan en total $(d_l-d_1-l+1)/2$.
El tramo final aporta $\lceil(m-1-d_l)/2\rceil=r-1-\lfloor d_l/2\rfloor$.
Como $d_1,d_l$ tienen la misma paridad, se obtiene (2).
La cuenta sirve también con $l=1$.

## 3. Registros

Considere un conjunto $W\subseteq E\cup Q$ que no contiene a $E$.
Aplique el §2 a $K=E\setminus W$, dejando fuera de ese cálculo los elementos de $Q$.
Fijado $D$, la condición (1) equivale a
$$
              F\subseteq W\subseteq F\cup L\cup Q.
$$
Además $|W|\ge r$ equivale a que $W$ tome de $L\cup Q$ al menos
$$
                    h=r-|F|=\frac{l+1}{2}
$$
elementos.
Si $|L\cup Q|<h$, no agregue registros para este $D$.

En caso contrario, fije un orden de $L\cup Q$.
Elija $h-1$ elementos dejando al menos uno después de todos los elegidos.
Use las siguientes partes.

- Un singleton por cada elemento de $F$.
- Un singleton por cada elemento elegido.
- Una sola parte con todos los elementos de $L\cup Q$ posteriores a los elegidos.

Con $h=1$ se elige el conjunto vacío y la parte final es todo $L\cup Q$.
Siempre hay $|F|+h=r$ partes no vacías.
Haga esto para cada elección y cada $D$.

El registro reconoce precisamente los $W$ del intervalo indicado cuyos primeros $h-1$ elementos opcionales son los elegidos,
siempre que quede al menos otro elemento opcional en $W$.
En efecto, los elementos no elegidos anteriores a la parte final quedan fuera del soporte.
Por tanto cada $W$ del intervalo con tamaño al menos $r$ se reconoce una vez.
El intervalo mismo es único por (1).
Los conjuntos menores no pueden tocar $r$ partes disjuntas.
Ningún soporte contiene $E$ porque omite $D$.
Esto prueba las propiedades del §1.

## 4. Cantidad de registros

Ponga $s=m+|Q|$.
Sume $(-1)^{|W|}$ sobre los conjuntos reconocidos por un registro.
Cada una de sus $r$ partes exige elegir un subconjunto no vacío.
La suma alternada en cada parte es $-1$, luego el registro aporta $(-1)^r$.

Para el uniforme, la suma sobre todos los generadores es
$$
 \sum_{j=r}^s(-1)^j\binom{s}{j}=(-1)^r\binom{s-1}{r-1}.
$$
Se obtiene separando los dos términos de la identidad de Pascal.
Los conjuntos omitidos son $E\cup H$, con $H\subseteq Q$.
Su suma alternada es cero si $Q$ no es vacío y $-1$ en caso contrario.
Por tanto el número de registros construidos es
$$
 \binom{s-1}{r-1}+\begin{cases}(-1)^r& Q=\varnothing,\\0&Q\ne\varnothing.\end{cases}
$$
Esto da la cantidad anunciada.
Con un elemento adicional ya se respeta la cuenta exacta y fallan los tamaños $2r-1,2r$.
No se puede disminuir el límite a $2r-2$. $\square$

## 5. Control finito

El [programa](control_limite_generadores.py) produjo el [registro](limite_generadores.log).
Use Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_limite_generadores.py
~~~

Generamos todos los conjuntos $D$ de cardinalidad impar y paridades alternadas.
Comprobamos los intervalos mediante las rachas de cada $K$ no vacío.
También verificamos los reconocimientos en todos los subconjuntos, para cada tamaño adicional de la tabla.

| Rango | Intervalos | Registros con cero puntos extra | Con uno | Con dos |
|---|---:|---:|---:|---:|
| 2 | 4 | 3 | 3 | 4 |
| 3 | 11 | 5 | 10 | 15 |
| 4 | 29 | 21 | 35 | 56 |
| 5 | 76 | 69 | 126 | 210 |
| 6 | 199 | 253 | 462 | 792 |
| 7 | 521 | 923 | 1716 | 3003 |
| 8 | 1364 | 3433 | 6435 | 11440 |

Los cálculos no intervienen en la prueba.
