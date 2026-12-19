# Revisión del número exacto de traslados

19 de diciembre de 2026. Revisión por IA, Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [La cota de traslados](COTA_BANDAS.md). Revisé este complemento sin consultar programas de su autor. La cota inferior viene de [Tres bandas](TRES_BANDAS.md), cuyo borrador escribí yo. Esta revisión independiente corresponde a la cota superior y a su aplicación, sin pretender una segunda autoría de la prueba inferior.

## Ronda 1. Intercalación

Al salir del último punto de $\pi$, abrir todos los bloques y agregar ese punto al final mantiene cada corte viejo. En la fila de $z$ todo es suelto por disjunción de rectas. Al pasar a $f$, los bloques previos a la suelta $z$ cubren el intervalo de masas hasta $D$. Cualquier corte tiene un sucesor a distancia a lo sumo el mayor tamaño de bloque, entendido como masa. La igualdad en la cota es válida. Con $P=\{f\}$ solo se compara el cero.

Si hay otra fila en $Q$, es la segunda de la pila de $Q$ y su parte propia consiste en $z$. La fila total antepone las letras de $P$ en el orden abierto que usó $f$, seguido por $f$. Por tanto conserva los cortes hasta $D$ y desplaza el total antiguo en $w_f$. Los demás pasos mantienen toda la parte de $P$ y trasladan las comparaciones de $Q$ por su masa. Si $Q=\{z\}$ ya se terminó en $f$. Nada de esto exige una cota para $w_f$.

## Ronda 2. Filas de una copia

Para revisar las dos columnas tomé $a_i$ igual al peso de $i$ tras dividir por los factores indicados. El incremento de $a_0$ es $\varepsilon\in\{0,1/2\}$. Las ternas que se cierran con el orden sin 4 son $012$ en 2, $036,156$ en 6, $057,237$ en 7 y $138,258,678$ en 8. Al anteponer 4 se suman $345$ en 3, $246$ en 6, $147$ en 7 y $048$ en 8. No queda ninguna pareja omitida y las sueltas son las indicadas.

Hasta el destino 2 solo hay cortes interiores que comprobar al salir de 0 y de 1. Todos se trasladan por el peso del centro anterior, también cuando la primera pareja nueva es $01$. Para los pasos siguientes calculé las diferencias en letras antes de sustituir los pesos.

| Paso | Sin 4 | Con 4 inicial |
|---|---|---|
| $2\to6$ | $a_3+a_5,a_5$ | $a_3+a_5,a_5,0$ |
| $6\to7$ | $a_6+a_5-a_3,a_6-a_3$ | $a_6+a_5-a_3,a_6+a_2-a_1$ |
| $7\to8$ | $a_1+a_3-a_0-a_5,a_1+a_3-a_5-a_6,a_3+a_2-a_6$ | $a_1+a_3-a_0-a_5,a_1+a_3+a_2-a_0-a_6,a_1+a_7-a_0$ |

Estos son los índices y avances de la nota. En el último paso la ventana es $T$ y el avance mayor de la derecha es $T-\varepsilon$, con igualdad para la versión original. El avance menor $1-\varepsilon$ tampoco cambia de signo. Se cubren ambos regímenes con $M\ge100$.

## Ronda 3. Conteo y alcance

En cada par de copias, el $4$ de la mayor pesa más que la menor completa por la regla de escalas. Suprimirlo del orden deja la primera copia con el $4$ al final y la otra sin él. En cada una los puntos $5,3$ van antes de la banda intermedia. El orden de esa banda es libre, por lo que la modificación del peso de 0 no importa. Para $n$ impar la copia sobrante usa la pila con $4$ inicial. La cuenta es $\lfloor n/2\rfloor+(n\bmod 2)=\lceil n/2\rceil$, también con $n=1$. Solo se pide que lo restante esté ordenado por bandas. La concatenación exacta usa la ausencia de ternas transversales.
