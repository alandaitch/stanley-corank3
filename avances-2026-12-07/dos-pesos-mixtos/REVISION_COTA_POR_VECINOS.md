# Revisión independiente de la cota por vecinos

25 de diciembre de 2026. Codex (OpenAI), como revisor independiente de IA.

Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [la nota](COTA_POR_VECINOS.md) y [el Teorema 7 original](../../RESULTADO.md).
No leí el programa ni los registros del autor.
No encontré errores matemáticos en la prueba a mano.

La conclusión es candidata para todo $r\ge1$ y $c\ge3$, bajo ambas hipótesis.
Subsisten las restricciones sobre circuitos y cocircuitos.
En corrango tres se exige dual simple con rectas de hasta cuatro puntos.
Esto deja abiertos los pesos arbitrarios y las rectas largas.

## Primera vuelta

### La construcción original

Revisé el Lema 8 y el Teorema 7 en la sección 10 del texto original.

- En el dual, cada conjunto de $c-1$ elementos genera un único hiperplano.
  Dos hiperplanos diferentes comparten a lo sumo $c-2$ elementos.
  Aplicar esta desigualdad a sus complementos da las cotas duales de (1).
- Dos circuitos de tamaño $r-1$ no caben juntos en un conjunto de tamaño $r$.
  Por tanto hay $(c+1)\rho+\lambda$ conjuntos dependientes de tamaño $r$.
  La transformación del vector de caras resta $\rho$ y $c\rho+\lambda$ en los últimos grados.
- Los $\rho$ monomios retirados tienen disjuntos sus conjuntos de múltiplos del grado siguiente.
  Una coincidencia exigiría dos índices distintos congruentes módulo $c+1$.
  Cada conjunto de múltiplos evita $t-1$ y contiene exactamente un monomio de color $t$.
  Quedan $Q-K_t(r)-K_{t-1}(r)-(c-1)\rho$ candidatos para las $\lambda$ eliminaciones adicionales.
- Cada monomio conservado de grado $r-1$ y color distinto de $t$ alcanza el color $t-1$.
  Si tiene color $t$, multiplicarlo por la variable de índice cero conserva el color.
  Ningún otro divisor inmediato del producto tiene ese color.
  Cada monomio de grado $r-2$ conserva al menos $c-1$ múltiplos inmediatos.
  Con $r=1$ basta comprobar el monomio unidad.

### Las cotas numéricas de la nota

- **Primera condición.** Dividí ambas cotas de $\rho$ por $P/q$.
  Los denominadores variables son $r(r+1)$ y $(c+2)(c+3)$, con factor común $c$.
  Coinciden en $r=c+2$.
  En la rama derecha decrecen los factores $1+c/r$ y $1+(c-2)/(r+1)$.
  Para $c\ge5$, la diferencia indicada es positiva desde $c=5$ y crece.
  Para $c=3$, los cocientes frontera son $84/90$ y $264/270$.
  Para $c=4$, son $144/168$ y $220/224$.
  Recalculé los cinco renglones excepcionales con enteros. Todos coinciden.
- **Pérdida de monomios.** Para $r=2$ confirmé los redondeos, incluidos $c=3,4$.
  Para $r\ge3$, dividir la primera cota por $Q$ usa $A/Q=n/(r+1)$.
  La tercera da $\rho/Q\le 2rn/[c(c+1)(c+2)(c+3)]$.
  La suma da la función convexa de la nota.
  Ambos extremos satisfacen la cota. En la otra rama basta $c^2-5c+8>0$.
- **Vecinos.** Fijados el receptor y una variable presente, el color determina el posible emisor.
  El soporte puede perder como máximo una variable.
  El receptor recibe a lo sumo dos unidades, incluso con soporte unitario.
  La comparación de flujos da $K_s(r)\le2Q/q$.
- **Módulos pequeños.** La variable ausente tiene índice $q-1$.
  Suprimirla explica el numerador $1-z\omega^{-1}$ de (5).
  Para $q=4$ las dos contribuciones conjugadas suman a lo sumo dos.
  Para $q=5,7$ cada coeficiente no trivial tiene módulo a lo sumo uno.
  Para $q=6$ el orden tres da denominador $(1-z^3)^2$.
  Su coeficiente queda acotado por $1+r/3$.
  El factor $1+\omega$ elimina el orden dos.
  Verifiqué las estimaciones desde $r=3$ y el cálculo separado para $r=2$.
- **Cierre.** La suma de las dos mitades redondeadas da $Q$.
  Para $r=1$ vale $L\le1$ y dos colores contienen a lo sumo dos monomios.

## Programa independiente

Usé [este programa](revision_cota_por_vecinos/validador.py) y guardé [su salida](revision_cota_por_vecinos/registro.txt).
Reproducción desde la carpeta del programa con Python 3.10 o posterior.

```sh
python3 -B validador.py
```

**Conteos.** Añadí temporalmente una variable de índice $q-1$.
Sea $F_s(d)$ el conteo con las $q$ variables.
Para raíces de orden $m$, el producto completo da $(1-z^m)^{-q/m}$.
Sumé las raíces primitivas mediante inversión de Möbius.

$$
 qF_s(d)=\sum_{m\mid\gcd(q,d)}
 \binom{q/m+d/m-1}{d/m}
 \sum_{b\mid\gcd(m,s)} b\,\mu(m/b).
$$

Aquí $\mu$ es la función de Möbius.
Dividir por la variable adicional incrementa el color en uno.
Por tanto $K_s(d)=F_s(d)-F_{s+1}(d-1)$, con $F_s(-1)=0$.

Probé el mayor $\rho$ admisible y el mayor $\lambda$ correspondiente.
Las cotas enteras de $L$ crecen o permanecen constantes al aumentar $\rho$.
Así se cubren todos los pares permitidos por (1).

- **32 256 pares** con $3\le c\le128$ y $1\le r\le256$.
  En todos sirve cualquier máximo de $K_t(r-1)$.
  En 32 123 sirven todos los residuos.
  Verifiqué también la cota del techo para $\rho$.
  Para $r\ge2$ comprobé las cotas de $L$, de vecinos y de colores consecutivos.
- **631 comprobaciones de ideales** con $3\le c\le7$ y $1\le r\le6$.
  Elegí 108 cuádruplas distintas $(c,r,\rho,\lambda)$.
  Probé los extremos de $\lambda$ con $\rho$ nulo o máximo.
  Incluí todos los residuos admisibles para cada cuádrupla.
  Enumeré los monomios y comparé sus colores con la fórmula.
  Reconstruí cada ideal desde el grado máximo, tomando todos los divisores inmediatos.
  Verifiqué cada nivel como conjunto.
  Las cuádruplas numéricamente admisibles podrían carecer de matroide.
- **15 122 familias etiquetadas** con $4\le n\le7$ y $3\le c<n$.
  Enumeré familias de subconjuntos propios de tamaños $c,c+1$.
  Exigí intersecciones de tamaño a lo sumo $c-2$.
  Tomé como bases duales los conjuntos de tamaño $c$ sin contención en esos subconjuntos.
  Por complementos obtuve las bases originales.
  Enumeré sus subconjuntos y calculé el vector $h$ por definición.
  Todas las comparaciones con el Lema 8 coincidieron.

Estas verificaciones finitas no intervienen en la prueba a mano.

## Segunda vuelta

Pedí precisar la elección del residuo y el alcance del control.
El autor incorporó ambas precisiones al §6.
Revisé las dos nuevas expresiones con partes enteras.
Los coeficientes de $\rho$ son $(c-3)/2$ y $c-1-1/r$, ambos no negativos.
Se justifica el uso simultáneo de los dos máximos.
Basta cualquier residuo que maximice el conteo del grado anterior.
Repetí el programa propio sin discrepancias.
