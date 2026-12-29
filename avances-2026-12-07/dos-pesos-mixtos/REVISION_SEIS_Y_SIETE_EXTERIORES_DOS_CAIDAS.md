# Revisión de las dos caídas con seis y siete exteriores

29 de diciembre de 2026. Revisión independiente de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Seis y siete exteriores](SEIS_Y_SIETE_EXTERIORES_DOS_CAIDAS.md).
Consulté [Tres pesos](TRES_PESOS_DOS_CAIDAS.md) y [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md).
Preparé mi control antes de consultar el programa del autor.
No encontré objeciones a los §§1–4.

En el caso de triples de rango tres, las estimaciones usadas son previas al empaquetado.
No necesitan ocho exteriores.
La cota $D\ge(\sqrt u-4)\tau$ da $D\ge66\tau$ desde $u=5000$.
Por otra parte, $u-v>v+1$ identifica la recta de máximo número de unitarios.
Con triples colineales basta $\tau=0$.

La regla modular de la pieza da exactamente la tabla.
Resultan 93 marcas, 49 celdas de edad uno y 50 de edad dos.
Cada celda de edad dos tiene ambas sucesoras dentro de la pieza.
Ninguna sucesora está marcada.
Esto impide que marcas externas reduzcan su edad.

Con $p=(D-J)_+$ se tiene $D\ge50p$.
El coste del rectángulo reservado se acota mediante
$$
 24kp+3(D-50p)+3k+2(J-D+p)+2k
 =D+2J+(24k-148)p+5k.
$$
Queda justificado el criterio (3).
La última franja parcial debe llegar al borde derecho.

## 2. Casos con un triple exterior

Hay $8\le k\le21$.
Cada punto no unitario de $A$ consume una unidad fuera de $A$.
El presupuesto es $k$ y las rectas correspondientes son distintas.
Las estimaciones de $F_1$ y $T$ dan (4), pues $ks+s^2\le196$.

Para $v\ge1$, $356(v+4)+546<v(5000-8)-196$.
Si $v=0$ con doble exterior, quedan al menos $u-s$ parejas ordinarias por punto fijado.
Las del doble cuentan para $R$.
Con otro triple disponible, las del triple exterior cuentan para $D$.
Se cumple
$$
         -196+(5000-7-4)/2>21^2+7\cdot21.
$$
Se satisfacen las hipótesis del criterio (5) de Triples colineales.
El empaquetado de ese criterio no usa la colinealidad.
Si solo hay un triple, $F_3\le W$ y $W\le u+60$.
Las dos alternativas según el signo de $g$ cumplen los criterios invocados.

Cuando todos los exteriores son triples, una configuración no colineal exigiría $3s\ge4s-6$.
Con $s=7$ es imposible.
Con $s=6$ se necesitaría igualdad en cada término $3j-4\ge2(j-1)$.
Esto da exclusivamente parejas, que ya cuestan más que el presupuesto.
La recta exterior consume al menos $3s-4$.
Las cuatro unidades restantes impiden un punto no unitario de $A$ fuera de esa recta.
El patrón del §4.4 de Triples colineales se aplica con ambos valores de $s$.

## 3. Casos sin triple exterior

Cada pareja exterior puede impedir una retirada para un solo punto de $A$.
Por tanto quedan a lo sumo 21 dobles en $A$.
Con doble exterior, el presupuesto también limita el número de triples.
Sin doble exterior, la retirada de triples ordinarios fuera de $A$ usa la misma cuenta.
Se conserva al menos un triple y sigue valiendo $D\ge0$.

Partiendo del caso reducido, las franjas de restitución usan el ancho completo.
Los cuadrados y dominós de dos filas cubren los dobles restituidos.
La franja de tres filas con marcas arriba cubre los triples restituidos.
No se reducen las edades dos que se deben conservar.
Las cotas del caso reducido usan $W\le u+115$ y $F_3\le147$.
Con $g<0$ hacen falta a lo sumo $3\lceil147/6\rceil=75$ filas de franjas.
El criterio (4) de Triples colineales permite estos anchos pequeños.

## 4. Corolario y antecedentes

Verifiqué las hipótesis usadas en [Diferencias](DIFERENCIAS.md),
[Caída final](CAIDA_FINAL.md), [Cuadrados por rayos](CUADRADOS_RAYOS.md),
[Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores)
y [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md).
En particular un peso de al menos cuatro permite aplicar el recorte con $z=4$.
Toda recta que lo evita tiene masa a lo sumo cuatro.
Los casos con hasta cinco exteriores usan el antecedente citado para pesos arbitrarios.

Tras quitar los colazos del original, su dual tiene rango tres sin lazos.
Deben verificarse el número de unitarios y la desigualdad sobre esa reducción.
La demostración del corolario conserva las dependencias computacionales de los antecedentes.
No repetí sus búsquedas finitas históricas.
La cota inferior sobre los unitarios sigue siendo una hipótesis del corolario.

## 5. Control y segunda vuelta

Ejecute `python3 revision_seis_y_siete_exteriores_dos_caidas/prueba.py`.
Consulte [el registro](revision_seis_y_siete_exteriores_dos_caidas/prueba.log).

El control calcula la tabla modular mediante distancias en la pieza.
Examina 2165 casos admisibles de una recta con las demás parejas ordinarias.
Estos casos tienen 5000 unitarios.
También construye 18 tableros con anchos ocho o nueve.
Se utilizan 500, 750 o 5000 unitarios.

Para cada par de exponentes horizontales se obtiene la mayor altura entre divisores.
Se agregan los intervalos de grados resultantes y se recompone el numerador.
Se contrastaron 37680 coeficientes y 243660 maximales.
Estos controles no intervienen en la prueba.

En la segunda vuelta contrasté la tabla con el texto y revisé el programa del autor.
Repetí su ejecución y obtuve el mismo registro.
No encontré objeciones adicionales.
La revisión es de IA.
