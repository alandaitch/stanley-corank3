# Revisión independiente de las paridades y del punto de peso al menos tres

25 de diciembre de 2026. Codex (OpenAI), como revisor independiente de IA.

Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé los §§4.1 y 4.2 de [Diferencias](DIFERENCIAS.md).
No leí programas ni registros ajenos.
Ambos argumentos quedan como candidatos a mano.
No encontré errores matemáticos.

## Primera vuelta

Sea $H$ el polinomio del vector $h$.
Completé el numerador $(1-y)^3H(y)$ por inclusión y exclusión.
Solo el conjunto vacío necesita la corrección final del grado $n$.
Su coeficiente es $f-1-\sum_p(d_p-1)$.

Al evaluar en $-1$, usé $(-1)^r=-(-1)^n$.
Con $\varepsilon(u)=u\bmod 2$ obtuve
$$
 8A=2\left(\varepsilon(o)-\sum_L\varepsilon(o_L)+\sum_L o_L-o\right).
$$
Esto coincide con la fórmula del §4.1.
Los pares disjuntos de puntos impares usan una única recta cada uno.
Su cantidad no supera la suma de las capacidades de las rectas.
Así $A\ge0$.

Para una única caída final, la suma alternada de diferencias aporta $2A-h_r$.
Aquí se incluye el signo exterior $(-1)^r$.
Reemplazar la diferencia final por cero resta $h_r-h_{r-1}$.
El resultado es $2A-J$.
Por tanto (6) exige simultáneamente $J\ge A$ y $A\ge0$.
La segunda desigualdad siempre vale.

## Segunda vuelta

Revisé la redacción del §4.1 y el nuevo corolario del §4.2.
Para $a_p\ge3$, la fórmula (2) con $z=3$ da la equivalencia declarada.
Todo otro punto pertenece a alguna recta que evita $p$.
De lo contrario, todos los puntos estarían en la misma recta.
Quedan solo pesos uno y dos fuera de $p$.

Descontar las rectas por $p$ y las restantes con doble da exactamente $J$ rectas puras.
Ninguna recta restante puede contener dos dobles.
Cada pura aporta uno a la suma de partes enteras.

Sea $v$ la cantidad de grupos con número impar de unitarios.
Los grupos vacíos no contribuyen.
Sumando los pisos de las rectas por $p$ resulta
$$
 2A=J+(-1)^{a_p+1}\lfloor v/2\rfloor.
$$
En efecto, para peso par cada grupo impar pierde media unidad.
Para peso impar cada grupo impar gana media unidad.
Restar $\lfloor o/2\rfloor$ completa el redondeo en ambos casos.

Dos representantes de distintos grupos determinan una recta que evita $p$.
Esa recta es pura por la cota de masa.
Dos pares disjuntos exigirían cuatro unitarios en una misma recta si coincidieran.
Por tanto $\lfloor v/2\rfloor\le J$ y $A\le J$.
Esto permite aplicar el criterio de dominós cuando hay caída final.

## Control propio

Usé [el programa](revision_paridad/control.py) y guardé [su salida](revision_paridad/registro.txt).
Ejecutalo desde su carpeta con Python 3.10 o posterior.

```sh
python3 -B control.py
```

Enumeré todas las geometrías etiquetadas de tres a seis puntos.
Exigí $4\le n\le12$.
Hasta cinco puntos usé pesos de uno a cuatro.
Con seis puntos usé esos pesos con máximo un punto de peso superior a dos.

Cada terna no colineal de elementos da una base dual.
Tomé los complementos y cerré por subconjuntos para contar los independientes originales.
Calculé $h$ por la transformación binomial.
Comprobé el numerador completo, la paridad y la no negatividad.
En las caídas finales únicas contrasté el desequilibrio y la equivalencia con (6).

Para cada caso del corolario verifiqué también la identidad con $v$.
Construí el emparejamiento por caminos aumentantes entre celdas de distinta paridad.
Elegí los dominós necesarios y calculé todos los divisores desde el último grado.
Cada nivel reprodujo la entrada correspondiente de $h$.

| Puntos | Casos | Única caída final | Cumplen (6) con esa caída | Corolario | Corolario con caída |
|---|---:|---:|---:|---:|---:|
| 3 | 63 | 16 | 15 | 18 | 12 |
| 4 | 1 105 | 182 | 166 | 160 | 128 |
| 5 | 15 872 | 1 895 | 1 750 | 1 300 | 1 160 |
| 6 | 142 912 | 28 022 | 25 007 | 13 722 | 13 110 |
| Total | 159 952 | 30 115 | 26 938 | 15 200 | 14 410 |

Las pruebas a mano no dependen de estos controles.
