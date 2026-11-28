# Propuesta: pilas virtuales con espesores reales

Fecha: 28 de noviembre de 2026.
`CP` abrevia `../../continuacion-ponderada`. `C27` abrevia `../../continuacion-2026-11-27`.

## 1. Objeto

Sea $N$ ponderada de rango tres, sin lazos, con masa total $n$ y $d=n-3$.
Una **pila virtual con espesores** (PVE) es una lista de pisos $(\tau_s,\pi_s)$, $s=1,\ldots,k$.

- $\tau_s\ge1$ es el espesor. Escribimos $c_s=\tau_1+\cdots+\tau_s$ y $W_s=n-c_s$.
- $\pi_s$ es una composición de $W_s$ con al menos dos partes.
- Ventanas: cada corte $l'$ de $\pi_{s+1}$ tiene un corte $l$ de $\pi_s$ con $l'\le l\le l'+\tau_{s+1}$.

Su ideal es $\Gamma=\bigcup_s E(\pi_s)\times[c_{s-1},c_s)$.
Una pila real es una PVE cuyas composiciones son contracciones.
El certificado D′ es una PVE con todos los espesores iguales a uno.

**Lema 1 (suficiencia).** $\Gamma$ es un ideal puro de grado $d$.
Su función de Hilbert es $h(M)$ si y sólo si, para $3\le\mu\le n$,
$$
\#\{(s,w):w\in\pi_s,\ \tau_s+w=\mu\}-\#\{(s,w):w\in\pi_s,\ w=\mu\}
-\sum_s(|\pi_s|-1)[\tau_s=\mu]+[W_k=\mu]=\lambda_\mu-\pi_\mu .\tag{N}
$$
Aquí $\lambda_\mu$ cuenta rectas de masa $\mu$ y $\pi_\mu=\sum_{a_p=\mu}(d_p-1)$.

*Prueba.* El cierre y la pureza son las del Teorema 1 de `../../RESULTADO.md`.
Sólo usan las ventanas (Lema 4) y $W_s=n-c_s$.
Por la suma por franjas,
$$(1-y)^3P_\Gamma=1-y^{c_k}+\sum_{s}\sum_{w\in\pi_s}\big(y^{n-w}-y^{n-\tau_s-w}\big)
+\sum_s(|\pi_s|-1)(y^{n-\tau_s}-y^n).$$
El numerador de $H_N$ es $1-\sum_Ly^{n-w(L)}+\sum_p(d_p-1)(y^{n-a_p}-y^n)+Dy^n$.
Ver `CP/hall/PANALES_GENERICOS.md`, fórmula (1).
Ambos polinomios tienen grado a lo sumo $d$.
Su diferencia por $(1-y)^3$ vive en grados $\ge n-2$ si coinciden los coeficientes de grado $\le d$.
Entonces se anula, como en la sección 4 de `C27/informe.md`.
Los grados $\le d$ son exactamente las masas $\mu\ge3$. $\square$

La condición (N) no menciona la geometría. Sólo usa $\lambda,\pi$ y los espesores.
Cada parte $w$ de un piso de espesor $\tau$ es una **flecha** de $w$ a $w+\tau$.
(N) pide que el balance de flechas reproduzca la lista firmada $\lambda-\pi$.

## 2. Conjetura propuesta

**Conjetura P.** Sea $L_0$ una recta de masa máxima $K$.
Ordenemos los puntos fuera de $L_0$ por peso no creciente: $a_{p_1}\ge\cdots\ge a_{p_k}$.
Entonces existe una PVE con $\tau_s=a_{p_s}$ y $W_k=K$.

Por el Lema 1, P implica Stanley en corrango tres para toda $N$.
P fija todo salvo las composiciones: espesores, orden y recta final.
Su espacio de búsqueda es puramente numérico.

**Casos ya probados de P.**

- Pesos uno: es el teorema A de `C27/informe.md`. D′ es una PVE con $\tau_s=1$.
- Peso común $b$: dilatar D′ en dos coordenadas da composiciones $b\pi_s$ y espesor $b$.
- Toda pila real con recta final de masa máxima y borrado decreciente es una PVE de P.
  Así P contiene C1 (`C27/informe.md` §6.3), que borra por peso decreciente.

## 3. Evidencia

PENDIENTE_EVIDENCIA

## 4. Intentos de refutación

PENDIENTE_REFUTACION

## 5. Por qué P esquiva las obstrucciones de `CP/INTENTOS.md`

P cambia tres cosas respecto de los métodos anteriores.
Las escaleras son libres; los espesores son los pesos reales; el orden está fijado por el peso.
Cada fila de `CP/INTENTOS.md` cae en uno de cinco tipos.

| Tipo de obstrucción | Filas de `CP/INTENTOS.md` | Por qué no afecta a P |
|---|---|---|
| Rigidez de cortes reales: los pesos $2^i$ obligan a conservar subconjuntos de anclas. | Tres direcciones con orden prescrito; dominancia; bandas; quitar ápices de un orden uniforme; fijar la última recta en Fano; tres grupos grandes en una fila fijada; dos grillas; fijar guardas; proyectar rejillas. | En P los cortes no son sumas de grupos reales. La aritmética de anclas desaparece. Ver la sección 3: P vale donde la pila real falla en todo orden. |
| Signo con espesor uno. | Cobrar todo núcleo después de agregar genéricos; tablero firmado con dos o tres dobles; partes distinguidas en una recta; la fracción del mayor rayo. | Un punto pesado recibe un piso de su propio espesor. Su término $-(d_p-1)$ se paga con $(|\pi_s|-1)[\tau_s=\mu]$ o con colas de flechas en $\mu=a_p$. |
| Holgura prestada por puntos agregados. | Placas rectangulares; panales; masas intermedias; histogramas; cotas de empaquetado. | P no agrega puntos. La holgura viene de elegir composiciones. |
| Reducción a otro objeto. | Levantar a un espacio simple; redondear dilatados; estirar coordenadas; truncar; molde único; recortar cajas; generadores por recta. | P trabaja con el vector $h$ original. No necesita un espacio simple ni un certificado previo. |
| Órdenes o semillas fijados por la búsqueda. | Fijar la recta de cuatro como semilla; primer cobro en masas intermedias; ronda posterior al fallo; orden común para símbolos dobles; cinco pesos excepcionales. | Son límites de búsquedas, no de existencia. P fija sólo el orden por peso. |

Una advertencia. P fija una recta final de masa máxima.
`CP/local/RESTO_FANO.md` prueba que la pila real con esa recta falla en Fano.
La sección 3 informa qué hace la PVE en ese ejemplo.

## 6. Plan de demostración

PENDIENTE_PLAN
