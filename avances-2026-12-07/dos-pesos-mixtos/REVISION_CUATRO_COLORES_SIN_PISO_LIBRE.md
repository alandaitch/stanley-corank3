# Revisión independiente de CUATRO_COLORES_SIN_PISO_LIBRE

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [CUATRO_COLORES_SIN_PISO_LIBRE](CUATRO_COLORES_SIN_PISO_LIBRE.md). Las parejas prescritas del lema se entienden disjuntas, como las que produce CT.

- El cero siempre es un corte nuevo. Es destino admisible de los cortes 0 y 1 anteriores, incluso cuando $k=1$. Las demás elecciones de $g$ conservan el orden porque $p\le p'-1$ para $p<p'$. Dos letras que quedan consecutivas al quitar la primera distinguida comparten su corte de origen o estaban en cortes 0 y 1. En ambos casos llegan juntas y el orden en los empates mantiene su adyacencia.
- En el transporte de CS, el testigo anterior en la palabra abierta deja delante exactamente la misma masa de letras intercaladas. La masa distinguida anterior difiere en cero o en $w$. Esto da $l$ o $l+w$, también si al corte nuevo no llega ninguna letra intercalada. Si el testigo dividía una pareja, desde $l$ se puede avanzar hasta su final y desde $l+w$ retroceder hasta su principio. Cada movimiento mide a lo sumo $w$. Las fusiones nuevas solo eliminan cortes.
- En CT la componente excepcional $C,B,D$ puede ir primera. Ambas letras pendientes de esa componente se marcan entre sí al retirar el centro. No hay otra adyacencia entre componentes que preservar allí. En el resto de los caminos y en el triángulo se permitía elegir cualquier primer pivote de $B$. Por tanto siempre se retienen las $\min(c,d)$ parejas disponibles al quitar la primera letra de esa clase.
- Cada terna interna de $B,C$ se cuenta en el primer borrado de sus puntos. Las parejas en un mismo paso son disjuntas. La capacidad de todos los pisos incluye ahora el primero. La entrada en $B$ admite simultáneamente su composición interna y las fusiones mixtas. Las pendientes viajan en un solo corte. Para entrar en $C$ se aplica el mismo argumento sin parejas prescritas. Se incluyen $b=1$, $c=1$ y la terna colineal interna.
- La primera ventana da la inclusión en la escalera final de $A$. Los nuevos órdenes conservan los multiconjuntos de partes requeridos por la cuenta de CI. De este modo se pagan las correcciones internas y las mixtas sin confundir sus frecuencias.

El dictamen mantiene las hipótesis sobre los tipos de rectas. No se usó cómputo.
