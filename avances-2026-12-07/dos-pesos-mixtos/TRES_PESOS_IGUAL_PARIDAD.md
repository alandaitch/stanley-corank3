# Tres pesos con clases inferiores de igual paridad, sin cotas de tamaño

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Resultado conjunto.** Sea $N$ simple de rango tres y sean $A,B,C$ tres clases no vacías de tamaños $a,b,c$, con pesos enteros positivos $\alpha\ge\beta\ge\gamma$. Cada punto se expande en tantos elementos paralelos como indica su peso. Se admiten rectas de cualquier tamaño contenidas en $C$. Las restantes tienen a lo sumo tres puntos. Si $b$ y $c$ tienen la misma paridad, el vector $h$ del dual de la expansión es una O-sucesión pura.

Los tamaños pueden ser cualesquiera con esa paridad. El enunciado admite empates entre los pesos. No se imponen regularidad de las incidencias, divisibilidad de las frecuencias ni holgura en ningún par.

**Prueba.** Escribimos $P_i=\#AAi$ para $i=B,C$. La cantidad
$$
D=a-1-2\left(\left\lfloor P_B/a\right\rfloor+\left\lfloor P_C/a\right\rfloor\right)
$$
es entera no negativa porque $P_B+P_C\le\binom a2$. Los dos rangos se completan por los resultados siguientes.

| Rango | Prueba | Revisiones independientes del armado |
|---|---|---|
| $D\ge5$ | [Paridad inferior](PARIDAD_INFERIOR.md) | [Primera](REVISION_PARIDAD_INFERIOR.md) y [segunda](REVISION_PARIDAD_INFERIOR_B.md) |
| $D\le4$ | [Cuatro capacidades](CUATRO_CAPACIDADES.md), con [Tres ceros](TRES_CEROS.md) | [Primera](REVISION_CUATRO_CAPACIDADES.md), [segunda](REVISION_CUATRO_CAPACIDADES_B.md) y [apéndice](REVISION_TRES_CEROS.md) |

Ambas construcciones usan las filas virtuales y la misma regla de ventanas. Cada una realiza exactamente las seis frecuencias de ternas con al menos una letra de $A$. El empalme con $B,C$ realiza las restantes y recibe la pieza monocroma de $C$. Esto da el resultado. $\square$

Las pruebas son a mano. Algunos lemas incluyen además controles numéricos. Las revisiones son de otras instancias de IA. Este resultado deja fuera los tamaños inferiores de paridad distinta en general, los pesos arbitrariamente numerosos y las rectas largas que salen de $C$.
